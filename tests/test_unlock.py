import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

from fastapi.testclient import TestClient
from msoffcrypto.format.ooxml import OOXMLFile

from file_unlocker.core import UnlockError, prepare_archive, unlock_file
from file_unlocker.web import app

PASSWORD = "Sample password!"
MANIFEST = b'''<?xml version="1.0"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Override PartName="/word/document.xml"
    ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>'''


def example_document():
    clear = io.BytesIO()
    with ZipFile(clear, "w") as office:
        office.comment = b"x" * 5000
        office.writestr("[Content_Types].xml", MANIFEST)
        office.writestr("word/document.xml", "<document>Test content</document>")
    encrypted = io.BytesIO()
    OOXMLFile(clear).encrypt(PASSWORD, encrypted)
    return clear.getvalue(), encrypted.getvalue()


class UnlockTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clear, cls.encrypted = example_document()

    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_office_content_and_original_are_preserved(self):
        source = self.root / "input.docx"
        source.write_bytes(self.encrypted)
        target = self.root / "result.docx"
        unlock_file(source, target, PASSWORD)
        self.assertEqual(target.read_bytes(), self.clear)
        self.assertEqual(source.read_bytes(), self.encrypted)

    def test_wrong_password_leaves_no_partial_file(self):
        source = self.root / "input.docx"
        source.write_bytes(self.encrypted)
        with self.assertRaisesRegex(UnlockError, "bad_password"):
            unlock_file(source, self.root / "result.docx", "incorrect")
        self.assertEqual(list(self.root.iterdir()), [source])

    def test_existing_path_is_never_replaced(self):
        source = self.root / "input.docx"
        source.write_bytes(self.encrypted)
        with self.assertRaisesRegex(UnlockError, "output_exists"):
            unlock_file(source, source, PASSWORD)
        self.assertEqual(source.read_bytes(), self.encrypted)

    def test_archive_rejects_parent_traversal_and_conflicting_names(self):
        def entry(name):
            return SimpleNamespace(filename=name, file_size=10, host_os=0,
                                   is_dir=lambda: False, is_symlink=lambda: False)

        for members in (["../unsafe"], ["report", "report/summary"], ["File", "file"]):
            with self.subTest(members=members), self.assertRaisesRegex(UnlockError, "unsafe_archive"):
                prepare_archive([entry(name) for name in members])

    def test_web_download_cleans_temporary_files_after_success_and_failure(self):
        with TestClient(app, base_url="http://localhost") as client:
            with patch("file_unlocker.web.mkdtemp", return_value=str(self.root / "request")):
                for password, expected in [(PASSWORD, 200), ("incorrect", 422)]:
                    with self.subTest(password=password):
                        request_dir = self.root / "request"
                        request_dir.mkdir()
                        result = client.post(
                            "/api/unlock",
                            files={"file": ("ملف.docx", self.encrypted)},
                            data={"password": password},
                            headers={"X-File-Unlock": "1"},
                        )
                        self.assertEqual(result.status_code, expected)
                        if expected == 200:
                            self.assertEqual(result.content, self.clear)
                            self.assertEqual(result.headers["Cache-Control"], "no-store")
                        self.assertFalse(request_dir.exists())


if __name__ == "__main__":
    unittest.main()
