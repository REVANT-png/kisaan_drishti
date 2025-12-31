import openmeteo_requests
import requests_cache
import pandas as pd
from retry_requests import retry
from app.core.config import settings
from typing import Dict, Any

class WeatherService:
    def __init__(self):
        # Setup OpenMeteo client with cache and retry
        cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
        retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
        self.client = openmeteo_requests.Client(session=retry_session)

    async def get_current_weather(self, lat: float, lon: float) -> Dict[str, Any]:
        """
        Get current weather conditions from OpenMeteo.
        """
        url = settings.OPENMETEO_URL
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "relative_humidity_2m", "rain", "weather_code"]
        }
        
        # Note: OpenMeteo client is synchronous so we wrap or just use it (FastAPI handles it ok usually but async is better).
        # For this example, we assume low load or accept blocking call.
        responses = self.client.weather_api(url, params=params)
        response = responses[0]
        
        current = response.Current()
        current_temperature_2m = current.Variables(0).Value()
        current_relative_humidity_2m = current.Variables(1).Value()
        current_rain = current.Variables(2).Value()
        
        return {
            "temp_c": round(current_temperature_2m, 1),
            "humidity": round(current_relative_humidity_2m, 1),
            "rain_mm": current_rain,
            "is_raining": current_rain > 0
        }

    async def get_forecast(self, district: str) -> str:
        # Geocoding district to lat/long needed here normally
        # For now return stub relying on logic
        return "Weather API operational."
