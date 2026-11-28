
from app.core.config import settings
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def root():
    return {
        "project": settings.APP_NAME,
        "message": "Welcome to PlacePulse AI!",
        "status": "running",
    }
