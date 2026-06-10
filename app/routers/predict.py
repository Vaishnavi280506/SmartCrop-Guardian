import uuid

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.database import get_database
from app.dependencies.auth import get_current_user
from app.models.scan import new_scan_document
from app.schemas.scan import ScanResponse
from app.utils.disease_predictor import predict_disease_from_image
from app.utils.image import save_upload_file, validate_image_file

router = APIRouter()


@router.post("/disease", response_model=ScanResponse, status_code=status.HTTP_201_CREATED)
async def predict_disease(
    image: UploadFile = File(...),
    user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> ScanResponse:
    try:
        validate_image_file(image)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    image_path = await save_upload_file(image)
    prediction = predict_disease_from_image(image_path)

    scan_doc = new_scan_document(
        user_id=user["_id"],
        image_path=image_path,
        disease_name=prediction.disease_name,
        confidence=prediction.confidence,
        recommendations=prediction.recommendations,
    )
    scan_doc["_id"] = str(uuid.uuid4())
    await db.scans.insert_one(scan_doc)

    return ScanResponse(
        id=scan_doc["_id"],
        image_path=scan_doc["image_path"],
        disease_name=scan_doc["disease_name"],
        confidence=scan_doc["confidence"],
        recommendations=scan_doc["recommendations"],
        created_at=scan_doc["created_at"],
    )
