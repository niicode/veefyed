from fastapi import APIRouter, Depends, File, UploadFile

from app.services.storage import save_image
from app.utils.validators import validate_image
from app.utils.security import validate_api_key

router = APIRouter(dependencies=[Depends(validate_api_key)])

@router.post("/upload")
async def upload_image(image: UploadFile = File(...)) -> dict:
    """Store the uploaded image and return a generated image_id."""
    validate_image(image)
    image_id = save_image(image)
    return {"image_id": image_id}
