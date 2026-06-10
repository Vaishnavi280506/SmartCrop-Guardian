import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.database import get_database
from app.dependencies.auth import get_current_user
from app.models.alert import new_alert_document
from app.schemas.alert import AlertCreate, AlertResponse, AlertUpdate

router = APIRouter()


@router.post("/", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
async def create_alert(
    payload: AlertCreate,
    user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> AlertResponse:
    alert_doc = new_alert_document(
        user_id=user["_id"], title=payload.title, message=payload.message
    )
    alert_doc["_id"] = str(uuid.uuid4())
    await db.alerts.insert_one(alert_doc)

    return AlertResponse(
        id=alert_doc["_id"],
        title=alert_doc["title"],
        message=alert_doc["message"],
        is_read=alert_doc["is_read"],
        created_at=alert_doc["created_at"],
        updated_at=alert_doc["updated_at"],
    )


@router.get("/", response_model=list[AlertResponse])
async def list_alerts(
    user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> list[AlertResponse]:
    alerts: list[AlertResponse] = []
    cursor = db.alerts.find({"user_id": user["_id"]}).sort("created_at", -1)
    async for item in cursor:
        alerts.append(
            AlertResponse(
                id=item["_id"],
                title=item["title"],
                message=item["message"],
                is_read=item["is_read"],
                created_at=item["created_at"],
                updated_at=item["updated_at"],
            )
        )
    return alerts


@router.patch("/{alert_id}", response_model=AlertResponse)
async def update_alert(
    alert_id: str,
    payload: AlertUpdate,
    user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> AlertResponse:
    existing = await db.alerts.find_one({"_id": alert_id, "user_id": user["_id"]})
    if not existing:
        raise HTTPException(status_code=404, detail="Alert not found.")

    await db.alerts.update_one(
        {"_id": alert_id, "user_id": user["_id"]},
        {
            "$set": {
                "is_read": payload.is_read,
                "updated_at": datetime.now(timezone.utc),
            }
        },
    )
    updated = await db.alerts.find_one({"_id": alert_id, "user_id": user["_id"]})
    if not updated:
        raise HTTPException(status_code=404, detail="Alert not found after update.")

    return AlertResponse(
        id=updated["_id"],
        title=updated["title"],
        message=updated["message"],
        is_read=updated["is_read"],
        created_at=updated["created_at"],
        updated_at=updated["updated_at"],
    )
