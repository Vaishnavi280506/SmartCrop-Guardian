import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.core.database import get_database
from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import new_user_document
from app.schemas.auth import AuthResponse, TokenResponse, UserLogin, UserRegister

router = APIRouter()


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register_user(
    payload: UserRegister, db: AsyncIOMotorDatabase = Depends(get_database)
) -> AuthResponse:
    existing_user = await db.users.find_one({"email": payload.email.lower()})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email is already registered.")

    user_doc = new_user_document(
        name=payload.name,
        email=payload.email,
        hashed_password=hash_password(payload.password),
    )
    user_doc["_id"] = str(uuid.uuid4())
    await db.users.insert_one(user_doc)

    token = create_access_token(subject=user_doc["_id"])
    return AuthResponse(
        message="User registered successfully.",
        token=TokenResponse(access_token=token),
    )


@router.post("/login", response_model=AuthResponse)
async def login_user(
    payload: UserLogin, db: AsyncIOMotorDatabase = Depends(get_database)
) -> AuthResponse:
    user = await db.users.find_one({"email": payload.email.lower()})
    if not user or not verify_password(payload.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    token = create_access_token(subject=user["_id"])
    return AuthResponse(
        message="Login successful.",
        token=TokenResponse(access_token=token),
    )
