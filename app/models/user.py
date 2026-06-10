from datetime import datetime, timezone
from typing import Any


def new_user_document(name: str, email: str, hashed_password: str) -> dict[str, Any]:
    now = datetime.now(timezone.utc)
    return {
        "name": name,
        "email": email.lower(),
        "hashed_password": hashed_password,
        "created_at": now,
        "updated_at": now,
    }
