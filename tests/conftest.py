from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services import storage as storage_service


@pytest.fixture(autouse=True)
def isolated_storage(tmp_path, monkeypatch):
    storage_dir = tmp_path / "storage" / "images"
    metadata_file = tmp_path / "data" / "metadata.json"

    storage_dir.mkdir(parents=True, exist_ok=True)
    metadata_file.parent.mkdir(parents=True, exist_ok=True)
    metadata_file.write_text("{}", encoding="utf-8")

    monkeypatch.setattr(storage_service, "IMAGE_DIR", storage_dir)
    monkeypatch.setattr(storage_service, "METADATA_FILE", metadata_file)
    monkeypatch.setenv("VEEF_API_KEY", "dev-secret-key")

    yield


@pytest.fixture
def client():
    return TestClient(app)
