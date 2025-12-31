from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "env": settings.ENV}

def test_telephony_import():
    from app.services.telephony.exotel import ExotelProvider
    provider = ExotelProvider()
    assert provider.subdomain == "api.exotel.com"
