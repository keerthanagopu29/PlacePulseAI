from fastapi import APIRouter

from app.api.routes import health, root
from app.api.v1.router import v1_router

api_router = APIRouter()

api_router.include_router(root.router)
api_router.include_router(health.router)
api_router.include_router(v1_router)