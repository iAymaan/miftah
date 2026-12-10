import argparse
import getpass
import sys
import warnings
from pathlib import Path

from .core import UnlockError, output_filename, unlock_file

ERRORS = {
    "unsupported": "This file extension is not supported.",
    "password_required": "Enter the file's existing password.",
    "missing_file": "The input file could not be found.",
    "output_exists": "The output already exists. Choose a new output path.",
    "unencrypted": "The file does not have password-to-open encryption.",
    "bad_password": "The password is incorrect or the encrypted data failed verification.",
    "invalid_office": "This Office file is damaged or uses an unsupported encryption format.",
    "invalid_rar": "The RAR could not be read. Check the password, archive, and available volumes.",
    "missing_unrar": "Install UnRAR from RARLAB and add it to PATH.",
    "unsafe_archive": "The archive contains an unsafe path, link, or conflicting file name.",
    "archive_limit": "The archive exceeds 5,000 entries or 1 GiB when expanded.",
    "first_volume": "Start from the first volume of the RAR archive.",
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Decrypt Office files and convert encrypted RAR to ZIP.")
    commands = parser.add_subparsers(dest="command", required=True)

    convert = commands.add_parser("convert", help="Unlock a file using its password.")
    convert.add_argument("file", type=Path)
    convert.add_argument("-o", "--output", type=Path)

    serve = commands.add_parser("serve", help="Start the local web interface.")
    serve.add_argument("--port", type=int, default=8765)
    args = parser.parse_args(argv)

    if args.command == "serve":
        import uvicorn

        uvicorn.run("file_unlocker.web:app", host="127.0.0.1", port=args.port)
        return 0

    try:
        output_name = output_filename(args.file.name)
        destination = args.output or args.file.with_name(output_name)
        if not args.file.is_file():
            raise UnlockError("missing_file")
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("File password: ")
        unlock_file(args.file, destination, password)
    except UnlockError as error:
        print(ERRORS[error.code], file=sys.stderr)
        return 1
    except (EOFError, getpass.GetPassWarning):
        print("Run this command from a terminal to enter the password securely.", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"File access failed: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.", file=sys.stderr)
        return 130

    print(destination)
    return 0
