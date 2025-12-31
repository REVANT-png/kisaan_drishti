from fastapi import APIRouter
from app.api import telephony, health

api_router = APIRouter()

api_router.include_router(health.router, tags=["health"])
api_router.include_router(telephony.router, prefix="/telephony", tags=["telephony"])
