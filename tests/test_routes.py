from http import HTTPStatus

from fastapi.testclient import TestClient

HEADERS = {"X-API-Key": "dev-secret-key"}


def test_upload_requires_api_key(client: TestClient):
    response = client.post(
        "/upload",
        files={"image": ("skin.jpg", b"png/binary", "image/jpeg")},
    )
    assert response.status_code == HTTPStatus.UNAUTHORIZED


def test_analyze_requires_api_key(client: TestClient):
    response = client.post("/analyze", json={"image_id": "foo"})
    assert response.status_code == HTTPStatus.UNAUTHORIZED


def test_upload_then_analyze(client: TestClient):
    upload_res = client.post(
        "/upload",
        headers=HEADERS,
        files={"image": ("skin.png", b"abcdata", "image/png")},
    )
    assert upload_res.status_code == HTTPStatus.OK
    payload = upload_res.json()
    assert "image_id" in payload

    analyze_res = client.post(
        "/analyze",
        headers=HEADERS,
        json={"image_id": payload["image_id"]},
    )
    assert analyze_res.status_code == HTTPStatus.OK
    body = analyze_res.json()
    assert body["image_id"] == payload["image_id"]
    assert "confidence" in body
    assert isinstance(body["issues"], list)


def test_analyze_unknown_id_returns_404(client: TestClient):
    response = client.post(
        "/analyze",
        headers=HEADERS,
        json={"image_id": "does-not-exist"},
    )
    assert response.status_code == HTTPStatus.NOT_FOUND
