"""
StoreStash — API v1 Router
Aggregates all v1 endpoint routers.
"""

from fastapi import APIRouter

from app.api.v1.categories import router as categories_router
from app.api.v1.locations import router as locations_router
from app.api.v1.products import router as products_router
from app.api.v1.stock import router as stock_router

api_router = APIRouter()
api_router.include_router(categories_router)
api_router.include_router(locations_router)
api_router.include_router(products_router)
api_router.include_router(stock_router)
