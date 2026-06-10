from datetime import datetime, timezone
from typing import Any


def new_scan_document(
    user_id: str,
    image_path: str,
    disease_name: str,
    confidence: float,
    recommendations: list[str],
) -> dict[str, Any]:
    return {
        "user_id": user_id,
        "image_path": image_path,
        "disease_name": disease_name,
        "confidence": confidence,
        "recommendations": recommendations,
        "created_at": datetime.now(timezone.utc),
    }
