from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="An AI-powered location intelligence platform.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(api_router)