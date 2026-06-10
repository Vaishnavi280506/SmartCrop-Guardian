from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.config import settings
from app.core.database import get_database

http_bearer = HTTPBearer(
    scheme_name="BearerAuth",
    bearerFormat="JWT",
    description=(
        "1) POST /api/auth/login and copy token.access_token. "
        "2) Click Authorize and paste only that JWT (do not type 'Bearer')."
    ),
)

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    db: AsyncIOMotorDatabase = Depends(get_database),
) -> dict:

    token = credentials.credentials

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm]
        )

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

    except JWTError as exc:
        raise credentials_exception from exc

    print("TOKEN USER ID:", user_id)

    user = await db.users.find_one({"_id": user_id})

    print("USER FOUND:", user)

    if user is None:
        raise credentials_exception

    return user
