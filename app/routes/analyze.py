from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.services.analysis import mock_analysis
from app.services.storage import load_metadata
from app.utils.security import validate_api_key

router = APIRouter(dependencies=[Depends(validate_api_key)])

class AnalyzeRequest(BaseModel):
    image_id: str

@router.post("/analyze")
def analyze_image(payload: AnalyzeRequest) -> dict:
    """Return a mocked analysis result for a stored image."""
    metadata = load_metadata()
    image_info = metadata.get(payload.image_id)
    if not image_info:
        raise HTTPException(status_code=404, detail="Unknown image_id")

    return mock_analysis(payload.image_id, image_info)
