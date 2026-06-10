from datetime import datetime, timezone
from typing import Any


def new_alert_document(user_id: str, title: str, message: str) -> dict[str, Any]:
    now = datetime.now(timezone.utc)
    return {
        "user_id": user_id,
        "title": title,
        "message": message,
        "is_read": False,
        "created_at": now,
        "updated_at": now,
    }
