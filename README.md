# Veefyed Image Analyzer Backend

A FastAPI-based backend that accepts image uploads, stores them locally, and returns a mocked skin-analysis response keyed by `image_id`.

## Requirements

- Python 3.10+
- `pip` to install dependencies

## Setup & Run

```bash
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

The service listens on `http://127.0.0.1:8000` by default.
Remember to export `VEEF_API_KEY` before hitting the endpoints or rely on the default `dev-secret-key` for local work.

## Docker

- **Build:** `docker build -t veefyed-backend .`
- **Run:** `docker run --rm -p 8000:8000 -e VEEF_API_KEY=dev-secret-key -v "$(pwd)/storage:/app/storage" -v "$(pwd)/data:/app/data" veefyed-backend`
  - Mounting `storage`/`data` keeps uploads and metadata on the host.
  - Omit the mounts to keep everything inside the container (stateless).

## Available Endpoints

### `POST /upload`
- Accepts multipart form data with a single `image` field.
- Validates JPEG/PNG content type, `.jpg/.jpeg/.png` extension, and a maximum file size of 5 MB.
- Stores the file under `storage/images/` and records an `image_id` in `data/metadata.json`.

**Response**
```json
{ "image_id": "<generated-id>" }
```

### `POST /analyze`
- Accepts JSON body `{ "image_id": "<generated-id>" }`.
- Looks up metadata and returns a deterministic mock analysis result.

**Response**
```json
{
  "image_id": "abc123",
  "skin_type": "Oily",
  "issues": ["Hyperpigmentation"],
  "confidence": 0.87
}
```

## Authentication

- All endpoints require the `X-API-Key` header matched against `VEEF_API_KEY` (defaults to `dev-secret-key` when the environment variable is unset). Set it before calling:

```bash
export VEEF_API_KEY=your-secret
```

`FastAPI` will reject requests that omit or misconfigure the key.

## Assumptions

- Metadata persistence is handled via a simple JSON file (`data/metadata.json`).
- Uploaded images are saved locally and not exposed via public URLs.
- Analysis data is mocked deterministically without external services.

## What Would Improve in Production

- Replace JSON metadata storage with a lightweight database (SQLite/Postgres) for concurrency and durability.
- Add authentication and authorization (e.g., API keys or OAuth) before allowing uploads/analysis.
- Add structured logging and monitoring to capture anomalies or failed validation attempts.
- Support resumable uploads or background processing for large batches.
