from pathlib import Path

from fastapi import HTTPException, UploadFile

MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png"}
ALLOWED_EXTENSIONS = {".jpeg", ".jpg", ".png"}


def validate_image(upload_file: UploadFile) -> None:
    """Ensure the uploaded file is an allowed image and within size limits."""
    if upload_file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    upload_file.file.seek(0, 2)
    file_size = upload_file.file.tell()
    upload_file.file.seek(0)

    if file_size > MAX_IMAGE_SIZE:
        raise HTTPException(status_code=400, detail="File size exceeds 5 MB limit")

    extension = Path(upload_file.filename or "").suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="File extension is not supported")
