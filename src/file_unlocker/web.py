import os
import shutil
from pathlib import Path
from tempfile import mkdtemp
from typing import Annotated

from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.types import Receive, Scope, Send

from .core import UnlockError, output_filename, unlock_file

STATIC = Path(__file__).with_name("static")
MAX_UPLOAD = 100 * 1024 ** 2
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
allowed_hosts = ["127.0.0.1", "localhost"]
if preview_host := os.environ.get("FILE_UNLOCK_PREVIEW_HOST"):
    allowed_hosts.append(preview_host)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=allowed_hosts)
app.mount("/static", StaticFiles(directory=STATIC), name="static")


def fail(code: str, status: int = 422) -> JSONResponse:
    return JSONResponse({"error": code}, status_code=status)


@app.middleware("http")
async def protect_uploads(request: Request, call_next):
    if request.method == "POST" and request.url.path == "/api/unlock":
        if request.headers.get("x-file-unlock") != "1":
            return fail("request_blocked", 403)
        try:
            length = int(request.headers.get("content-length", "0"))
        except ValueError:
            return fail("invalid_upload", 400)
        if length <= 0:
            return fail("invalid_upload", 411)
        if length > MAX_UPLOAD + 64 * 1024:
            return fail("upload_limit", 413)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self'; style-src 'self'; "
        "img-src 'self' blob:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
    )
    response.headers["Referrer-Policy"] = "no-referrer"
    return response


class TemporaryDownload(FileResponse):
    def __init__(self, path: Path, filename: str):
        super().__init__(
            path, filename=filename, media_type="application/octet-stream",
            headers={"Cache-Control": "no-store"},
        )
        self.directory = path.parent

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        try:
            await super().__call__(scope, receive, send)
        finally:
            shutil.rmtree(self.directory, ignore_errors=True)


@app.get("/")
def home():
    return FileResponse(STATIC / "index.html")


@app.post("/api/unlock", response_model=None)
def unlock(
    file: Annotated[UploadFile, File()],
    password: Annotated[str, Form(max_length=1024)],
) -> FileResponse | JSONResponse:
    if file.size is None or not 0 < file.size <= MAX_UPLOAD:
        return fail("upload_limit", 413)
    filename = (file.filename or "").replace("\\", "/").split("/")[-1]
    if not filename or any(ord(char) < 32 for char in filename):
        return fail("invalid_upload")

    try:
        name = output_filename(filename)
    except UnlockError as error:
        return fail(error.code)

    directory = Path(mkdtemp(prefix="file-unlock-"))
    source = directory / f"input{Path(filename).suffix.lower()}"
    output = directory / f"output{Path(name).suffix.lower()}"
    download = None
    try:
        with source.open("wb") as handle:
            shutil.copyfileobj(file.file, handle)
        unlock_file(source, output, password)
        source.unlink()
        download = TemporaryDownload(output, filename=name)
        return download
    except UnlockError as error:
        return fail(error.code)
    except OSError:
        return fail("file_error", 500)
    finally:
        if download is None:
            shutil.rmtree(directory, ignore_errors=True)
