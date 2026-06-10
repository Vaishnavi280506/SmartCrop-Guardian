from fastapi import APIRouter, Depends, HTTPException
from httpx import HTTPError

from app.schemas.weather import WeatherRequest, WeatherResponse
from app.utils.weather_service import get_weather_forecast

router = APIRouter()


@router.post("/forecast", response_model=WeatherResponse)
async def weather_forecast(
    payload: WeatherRequest
) -> WeatherResponse:

    print("WEATHER ROUTE CALLED")
    try:
        return await get_weather_forecast(
            latitude=payload.latitude, longitude=payload.longitude
        )
    except HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail="Failed to fetch weather forecast from provider.",
        ) from exc
