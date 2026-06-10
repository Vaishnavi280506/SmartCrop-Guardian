import httpx

from app.core.config import settings
from app.schemas.weather import WeatherResponse


async def get_weather_forecast(latitude: float, longitude: float) -> WeatherResponse:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
    }
    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(settings.weather_api_base_url, params=params)
        response.raise_for_status()
        payload = response.json()

    current = payload.get("current_weather", {})
    return WeatherResponse(
        latitude=latitude,
        longitude=longitude,
        temperature_c=current.get("temperature"),
        windspeed_kmh=current.get("windspeed"),
        weather_code=current.get("weathercode"),
        message="Live weather fetched successfully.",
    )
