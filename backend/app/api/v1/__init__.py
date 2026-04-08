"""
StoreStash — API v1 Router
Aggregates all v1 endpoint routers.
"""

from fastapi import APIRouter

from app.api.v1.categories import router as categories_router
from app.api.v1.locations import router as locations_router
from app.api.v1.products import router as products_router
from app.api.v1.stock import router as stock_router
from app.api.v1.barcode import router as barcode_router
from app.api.v1.auth import router as auth_router
from app.api.v1.stats import router as stats_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(categories_router)
api_router.include_router(locations_router)
api_router.include_router(products_router)
api_router.include_router(stock_router)
api_router.include_router(barcode_router)
api_router.include_router(stats_router)
