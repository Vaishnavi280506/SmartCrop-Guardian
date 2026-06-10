import os
import uuid
from pathlib import Path

from fastapi import UploadFile

UPLOAD_DIR = Path("uploads")
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/jpg", "image/webp"}


def ensure_upload_dir() -> None:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def validate_image_file(file: UploadFile) -> None:
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise ValueError("Only JPG, JPEG, PNG, and WEBP image files are allowed.")


async def save_upload_file(file: UploadFile) -> str:
    ensure_upload_dir()
    extension = os.path.splitext(file.filename or "")[1] or ".jpg"
    new_file_name = f"{uuid.uuid4().hex}{extension.lower()}"
    output_path = UPLOAD_DIR / new_file_name

    contents = await file.read()
    with output_path.open("wb") as buffer:
        buffer.write(contents)

    return str(output_path)
