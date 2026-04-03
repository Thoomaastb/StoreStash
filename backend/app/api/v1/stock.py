"""
StoreStash — Stock API
Endpoints for stock entries, consumption, and transfers.
"""

import uuid
from datetime import date, timedelta
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.auth import get_current_auth
from app.schemas.inventory import (
    StockConsumeRequest,
    StockEntryCreate,
    StockEntryResponse,
    StockEntryUpdate,
    StockLogResponse,
    StockTransferRequest,
)
from app.services import inventory_service as svc

router = APIRouter(prefix="/stock", tags=["Stock"], dependencies=[Depends(get_current_auth)])


@router.get("", response_model=list[StockEntryResponse])
async def list_stock(
    product_id: Optional[uuid.UUID] = Query(None),
    location_id: Optional[uuid.UUID] = Query(None),
    expiring_days: Optional[int] = Query(None, ge=0, description="Show items expiring within N days"),
    db: AsyncSession = Depends(get_db),
):
    """List stock entries with optional filters."""
    expiring_before = None
    if expiring_days is not None:
        expiring_before = date.today() + timedelta(days=expiring_days)

    return await svc.get_stock_entries(
        db,
        product_id=product_id,
        location_id=location_id,
        expiring_before=expiring_before,
    )


@router.post("", response_model=StockEntryResponse, status_code=status.HTTP_201_CREATED)
async def add_stock(data: StockEntryCreate, db: AsyncSession = Depends(get_db)):
    """Add a new stock entry (purchase / restock)."""
    try:
        return await svc.add_stock(db, **data.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/consume", response_model=Optional[StockEntryResponse])
async def consume_stock(data: StockConsumeRequest, db: AsyncSession = Depends(get_db)):
    """Consume stock (eat, use, or mark as spoiled)."""
    result = await svc.consume_stock(
        db,
        stock_entry_id=data.stock_entry_id,
        amount=data.amount,
        spoiled=data.spoiled,
        note=data.note,
    )
    # result is None if entire entry was consumed
    return result


@router.post("/transfer", response_model=StockEntryResponse)
async def transfer_stock(data: StockTransferRequest, db: AsyncSession = Depends(get_db)):
    """Transfer stock to a different location."""
    result = await svc.transfer_stock(
        db,
        stock_entry_id=data.stock_entry_id,
        target_location_id=data.target_location_id,
        amount=data.amount,
        note=data.note,
    )
    if not result:
        raise HTTPException(status_code=404, detail="Stock entry not found")
    return result


@router.get("/log", response_model=list[StockLogResponse])
async def stock_log(
    product_id: Optional[uuid.UUID] = Query(None),
    limit: int = Query(50, ge=1, le=500),
    db: AsyncSession = Depends(get_db),
):
    """Get stock change history."""
    return await svc.get_stock_log(db, product_id=product_id, limit=limit)


@router.get("/expiring", response_model=list[StockEntryResponse])
async def expiring_stock(
    days: int = Query(7, ge=0, description="Items expiring within N days"),
    db: AsyncSession = Depends(get_db),
):
    """Get stock entries expiring soon."""
    expiring_before = date.today() + timedelta(days=days)
    return await svc.get_stock_entries(db, expiring_before=expiring_before)


@router.get("/avg-price/{product_id}")
async def average_price(product_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """Get weighted average price for a product (weighted by amount)."""
    avg = await svc.get_weighted_avg_price(db, product_id)
    return {"product_id": str(product_id), "avg_price": avg}
