from __future__ import annotations

from fastapi import UploadFile


async def read_upload_bytes(file: UploadFile) -> bytes:
    """Read all bytes from an uploaded file."""

    return await file.read()


