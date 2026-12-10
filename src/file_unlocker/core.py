import os
import shutil
import stat
import struct
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.parsers.expat import ExpatError
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile

import msoffcrypto
import rarfile
from msoffcrypto import exceptions
from msoffcrypto.format.ooxml import OOXMLFile

OFFICE_TYPES = frozenset("""
    .doc .docx .docm .dot .dotx .dotm
    .xls .xlsx .xlsm .xlsb .xlt .xltx .xltm
    .ppt .pptx .pptm .pot .potx .potm .pps .ppsx .ppsm
""".split())
INPUT_TYPES = OFFICE_TYPES | {".rar"}
MAX_RAR_BYTES = 1024 ** 3
MAX_RAR_ENTRIES = 5000
WINDOWS_DEVICES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"{prefix}{number}" for prefix in ("COM", "LPT") for number in "123456789¹²³"),
}


class UnlockError(Exception):
    """Expected failure with a user-facing error code."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def output_filename(filename: str) -> str:
    path = Path(filename)
    suffix = path.suffix.lower()
    if suffix not in INPUT_TYPES:
        raise UnlockError("unsupported")
    return f"{path.stem}-unlocked{'.zip' if suffix == '.rar' else path.suffix}"


def decrypt_office(source: Path, destination, password: str) -> None:
    try:
        with source.open("rb") as handle:
            office = msoffcrypto.OfficeFile(handle)
            if not office.is_encrypted():
                raise UnlockError("unencrypted")

            if isinstance(office, OOXMLFile):
                office.load_key(password=password, verify_password=True)
                office.decrypt(destination, verify_integrity=True)
            else:
                office.load_key(password=password)
                office.decrypt(destination)
    except exceptions.InvalidKeyError:
        raise UnlockError("bad_password") from None
    except (exceptions.FileFormatError, exceptions.ParseError, exceptions.DecryptionError,
            BadZipFile, struct.error, ExpatError, ValueError, TypeError,
            KeyError, IndexError, AttributeError, NotImplementedError):
        raise UnlockError("invalid_office") from None


def archive_member_name(entry) -> str:
    name = entry.filename.rstrip("/") if entry.is_dir() else entry.filename
    if not name or name.startswith("@") or any(
        part in {"", ".", ".."} or part.endswith((" ", "."))
        or any(ord(char) < 32 or char in '<>:"\\|?*' for char in part)
        or part.partition(".")[0].rstrip().upper() in WINDOWS_DEVICES
        for part in name.split("/")
    ):
        raise UnlockError("unsafe_archive")
    if entry.is_symlink() or getattr(entry, "file_redir", None):
        raise UnlockError("unsafe_archive")
    if entry.host_os == rarfile.RAR_OS_UNIX:
        if stat.S_IFMT(entry.mode) not in (0, stat.S_IFREG, stat.S_IFDIR):
            raise UnlockError("unsafe_archive")
    return name


def prepare_archive(entries) -> list:
    if len(entries) > MAX_RAR_ENTRIES or sum(entry.file_size for entry in entries) > MAX_RAR_BYTES:
        raise UnlockError("archive_limit")

    names = {}
    parents = set()
    members = []
    for entry in entries:
        name = archive_member_name(entry)
        key = name.casefold()
        if key in names:
            raise UnlockError("unsafe_archive")
        names[key] = entry.is_dir()
        # Remember implicit directories so a file cannot shadow one.
        components = key.split("/")
        parents.update("/".join(components[:index]) for index in range(1, len(components)))
        members.append((entry, name))
    if any(parent in names and not names[parent] for parent in parents):
        raise UnlockError("unsafe_archive")
    return members


def rar_to_zip(source: Path, destination, password: str) -> None:
    try:
        rarfile.tool_setup(unar=False, bsdtar=False, sevenzip=False, sevenzip2=False)
        with rarfile.RarFile(source, errors="strict") as archive:
            if not archive.needs_password():
                raise UnlockError("unencrypted")
            archive.setpassword(password)
            if not (entries := archive.infolist()):
                raise UnlockError("invalid_rar")
            members = prepare_archive(entries)
            with ZipFile(destination, "w", ZIP_DEFLATED) as result:
                for entry, name in members:
                    if entry.is_dir():
                        result.writestr(f"{name}/", b"")
                    else:
                        with archive.open(entry) as original, result.open(name, "w") as clear:
                            shutil.copyfileobj(original, clear, length=1024 * 1024)
    except (rarfile.RarWrongPassword, rarfile.PasswordRequired):
        raise UnlockError("bad_password") from None
    except rarfile.RarCannotExec:
        raise UnlockError("missing_unrar") from None
    except rarfile.NeedFirstVolume:
        raise UnlockError("first_volume") from None
    except (rarfile.Error, struct.error, ValueError, OverflowError):
        raise UnlockError("invalid_rar") from None


def unlock_file(source: Path, destination: Path, password: str) -> None:
    """Write a new result only after conversion succeeds."""
    output_filename(source.name)
    if not password or "\0" in password:
        raise UnlockError("password_required")
    if not source.is_file():
        raise UnlockError("missing_file")
    if destination.exists() or destination.is_symlink():
        raise UnlockError("output_exists")

    convert = rar_to_zip if source.suffix.lower() == ".rar" else decrypt_office
    with NamedTemporaryFile(dir=destination.parent, prefix=".unlock-", delete=False) as handle:
        temporary = Path(handle.name)
        try:
            with handle:
                convert(source, handle, password)
            # Publish atomically and fail if another process has created the target.
            os.link(temporary, destination)
        except FileExistsError:
            raise UnlockError("output_exists") from None
        finally:
            temporary.unlink(missing_ok=True)
