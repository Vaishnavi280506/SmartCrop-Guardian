from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.database import get_database
from app.dependencies.auth import get_current_user
from app.schemas.scan import ScanResponse

router = APIRouter()


@router.get("/scans", response_model=list[ScanResponse])
async def get_scan_history(
    user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> list[ScanResponse]:
    scans: list[ScanResponse] = []
    cursor = db.scans.find({"user_id": user["_id"]}).sort("created_at", -1)
    async for item in cursor:
        scans.append(
            ScanResponse(
                id=item["_id"],
                image_path=item["image_path"],
                disease_name=item["disease_name"],
                confidence=item["confidence"],
                recommendations=item["recommendations"],
                created_at=item["created_at"],
            )
        )
    return scans
