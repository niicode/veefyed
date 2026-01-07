import os

from fastapi import Depends, HTTPException, Security, status
from fastapi.security import APIKeyHeader

API_KEY_NAME = "X-API-Key"
DEFAULT_API_KEY = "dev-secret-key"

api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)


def validate_api_key(api_key: str = Security(api_key_header)) -> None:
    """Ensure the request provides the expected API key header."""
    expected_key = os.getenv("VEEF_API_KEY", DEFAULT_API_KEY)
    if not api_key or api_key != expected_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
            headers={"WWW-Authenticate": "API key"},
        )


def get_default_api_key_description() -> str:
    """Helper for docs to show the header + default value."""
    return (
        f"Send {API_KEY_NAME} header with the configured key (set VEEF_API_KEY or use '{DEFAULT_API_KEY}')."
    )
