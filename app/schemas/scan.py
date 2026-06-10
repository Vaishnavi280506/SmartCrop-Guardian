from datetime import datetime

from pydantic import BaseModel


class DiseasePredictionResult(BaseModel):
    disease_name: str
    confidence: float
    recommendations: list[str]


class ScanResponse(BaseModel):
    id: str
    image_path: str
    disease_name: str
    confidence: float
    recommendations: list[str]
    created_at: datetime
