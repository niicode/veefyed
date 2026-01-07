from io import BytesIO

import pytest
from fastapi import HTTPException
from starlette.datastructures import Headers, UploadFile

from app.utils import validators


def make_upload(filename: str, content_type: str, size: int) -> UploadFile:
    stream = BytesIO(b"\0" * size)
    headers = Headers({"content-type": content_type})
    return UploadFile(stream, filename=filename, headers=headers)


def test_validate_image_accepts_valid_jpeg():
    upload = make_upload("skin.jpg", "image/jpeg", 1024)
    validators.validate_image(upload)


def test_validate_image_rejects_unsupported_content_type():
    upload = make_upload("skin.jpg", "image/gif", 1024)
    with pytest.raises(HTTPException) as exc:
        validators.validate_image(upload)
    assert "Unsupported file type" in str(exc.value.detail)


def test_validate_image_rejects_large_file():
    upload = make_upload("skin.jpg", "image/jpeg", validators.MAX_IMAGE_SIZE + 1)
    with pytest.raises(HTTPException) as exc:
        validators.validate_image(upload)
    assert "5 MB" in str(exc.value.detail)


def test_validate_image_rejects_bad_extension():
    upload = make_upload("skin.bmp", "image/jpeg", 1024)
    with pytest.raises(HTTPException) as exc:
        validators.validate_image(upload)
    assert "extension" in str(exc.value.detail)
