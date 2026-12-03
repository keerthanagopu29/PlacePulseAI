from fastapi import APIRouter

from app.core.config import settings

v1_router = APIRouter(
    prefix="/api/v1",
    tags=["API v1"],
)


@v1_router.get("/")
def api_version():
    return {
        "application": settings.APP_NAME,
        "api_version": "v1",
        "status": "active",
        "message": "Welcome to the PlacePulse AI version 1 API!",
    }