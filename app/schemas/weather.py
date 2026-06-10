from pydantic import BaseModel


class WeatherRequest(BaseModel):
    latitude: float
    longitude: float


class WeatherResponse(BaseModel):
    latitude: float
    longitude: float
    temperature_c: float | None = None
    windspeed_kmh: float | None = None
    weather_code: int | None = None
    message: str
