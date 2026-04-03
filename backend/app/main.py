"""
StoreStash — Main Application
FastAPI application factory with startup/shutdown lifecycle.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import api_router
from app.core.config import get_settings
from app.core.database import engine, async_session, Base
from app.core.seed import seed_default_data, seed_demo_data
from app.services.auth_service import cleanup_expired_sessions

# Import all models so Base.metadata.create_all creates their tables
import app.models.inventory  # noqa: F401
import app.models.auth  # noqa: F401

settings = get_settings()
logger = logging.getLogger("storestash")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create tables on startup, optionally seed default/demo data."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Seed default locations & categories if enabled
    if settings.seed_default_data:
        async with async_session() as session:
            await seed_default_data(session)
    else:
        logger.info("SEED_DEFAULT_DATA is false, skipping seed.")

    # Seed demo data if enabled (requires default data)
    if settings.demo_mode:
        async with async_session() as session:
            await seed_demo_data(session)

    # Cleanup expired sessions on startup
    async with async_session() as session:
        cleaned = await cleanup_expired_sessions(session)
        await session.commit()
        if cleaned:
            logger.info("Cleaned up %d expired sessions.", cleaned)
    
    yield
    await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Modern self-hosted inventory management",
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None,
    openapi_url="/openapi.json" if settings.debug else None,
    lifespan=lifespan,
)

# CORS — configured via CORS_ORIGINS env var
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# Mount API v1
app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/health", tags=["System"])
async def health_check():
    """Health check endpoint for Docker and load balancers."""
    response = {"status": "ok"}
    if settings.debug:
        response["version"] = settings.app_version
    return response
