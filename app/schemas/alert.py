from datetime import datetime

from pydantic import BaseModel, Field


class AlertCreate(BaseModel):
    title: str = Field(min_length=2, max_length=120)
    message: str = Field(min_length=3, max_length=500)


class AlertUpdate(BaseModel):
    is_read: bool


class AlertResponse(BaseModel):
    id: str
    title: str
    message: str
    is_read: bool
    created_at: datetime
    updated_at: datetime
