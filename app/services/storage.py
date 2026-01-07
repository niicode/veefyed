import json
import shutil
from pathlib import Path
from typing import Dict
from uuid import uuid4

from fastapi import UploadFile

IMAGE_DIR = Path("storage/images")
METADATA_FILE = Path("data/metadata.json")
IMAGE_DIR.mkdir(parents=True, exist_ok=True)
METADATA_FILE.parent.mkdir(parents=True, exist_ok=True)


def load_metadata() -> Dict[str, Dict]:
    if not METADATA_FILE.exists():
        return {}
    try:
        with METADATA_FILE.open("r", encoding="utf-8") as fh:
            return json.load(fh)
    except json.JSONDecodeError:
        return {}


def persist_metadata(metadata: Dict[str, Dict]) -> None:
    with METADATA_FILE.open("w", encoding="utf-8") as fh:
        json.dump(metadata, fh, indent=2)


def save_image(upload_file: UploadFile) -> str:
    upload_file.file.seek(0)
    extension = Path(upload_file.filename).suffix or ".jpg"
    image_id = uuid4().hex
    destination = IMAGE_DIR / f"{image_id}{extension}"

    with destination.open("wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

    metadata = load_metadata()
    metadata[image_id] = {
        "filename": upload_file.filename,
        "path": str(destination),
        "content_type": upload_file.content_type,
        "size": destination.stat().st_size,
    }
    persist_metadata(metadata)
    upload_file.file.seek(0)
    return image_id
