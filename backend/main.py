import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.exception_handlers import global_exception_handler
from app.core.logging_config import setup_logging

setup_logging(debug=settings.debug_mode)

logger = logging.getLogger(settings.APP_NAME)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application startup")
    yield
    logger.info("Application shutdown")


app = FastAPI(
    title=settings.APP_NAME,
    description="An AI-powered location intelligence platform.",
    version=settings.APP_VERSION,
    # Keep API debug output disabled to avoid exposing tracebacks.
    debug=False,
    lifespan=lifespan,
)

app.add_exception_handler(Exception, global_exception_handler)
app.include_router(api_router)