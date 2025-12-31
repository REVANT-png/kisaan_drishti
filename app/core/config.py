from typing import Literal, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_ignore_empty=True,
        extra="ignore"
    )

    # System
    PROJECT_NAME: str = "KisanDrishti"
    ENV: Literal["development", "production", "testing"] = "development"
    LOG_LEVEL: str = "INFO"

    # Database (Firebase)
    GOOGLE_APPLICATION_CREDENTIALS: str = "certs/serviceAccountKey.json"

    # Telephony (Twilio)
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_PHONE_NUMBER: Optional[str] = None

    # AI (Gemini)
    GEMINI_API_KEY: Optional[str] = None

    # Weather
    OPENMETEO_URL: str = "https://api.open-meteo.com/v1/forecast"

settings = Settings()
