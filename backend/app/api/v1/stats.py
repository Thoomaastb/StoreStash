"""
StoreStash — Stats API
Aggregated statistics for the Nerd Stats dashboard.
"""

from datetime import date, datetime, timedelta, timezone
from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy import select, func, desc, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.auth import get_current_auth
from app.models.inventory import Product, StockEntry, Category, Location, StockLog

router = APIRouter(prefix="/stats", tags=["Stats"], dependencies=[Depends(get_current_auth)])


@router.get("/overview")
async def stats_overview(db: AsyncSession = Depends(get_db)):
    """High-level stats: total value, product count, stock count, etc."""

    # Total inventory value (sum of price * amount)
    value_query = select(func.coalesce(func.sum(StockEntry.price * StockEntry.amount), 0))
    total_value = (await db.execute(value_query)).scalar() or 0

    # Counts
    product_count = (await db.execute(select(func.count()).select_from(Product))).scalar() or 0
    stock_count = (await db.execute(select(func.count()).select_from(StockEntry))).scalar() or 0
    location_count = (await db.execute(select(func.count()).select_from(Location))).scalar() or 0
    category_count = (await db.execute(select(func.count()).select_from(Category))).scalar() or 0

    # Total quantity in stock
    total_qty = (await db.execute(
        select(func.coalesce(func.sum(StockEntry.amount), 0))
    )).scalar() or 0

    # Expiring soon (7 days)
    soon = date.today() + timedelta(days=7)
    expiring_count = (await db.execute(
        select(func.count()).select_from(StockEntry).where(
            StockEntry.best_before_date <= soon,
            StockEntry.best_before_date >= date.today(),
        )
    )).scalar() or 0

    # Already expired
    expired_count = (await db.execute(
        select(func.count()).select_from(StockEntry).where(
            StockEntry.best_before_date < date.today(),
        )
    )).scalar() or 0

    return {
        "total_value": float(total_value),
        "total_quantity": float(total_qty),
        "product_count": product_count,
        "stock_count": stock_count,
        "location_count": location_count,
        "category_count": category_count,
        "expiring_count": expiring_count,
        "expired_count": expired_count,
    }


@router.get("/by-category")
async def stats_by_category(db: AsyncSession = Depends(get_db)):
    """Products grouped by category."""
    query = (
        select(
            Category.id,
            Category.name,
            Category.icon,
            Category.color,
            func.count(Product.id).label("product_count"),
            func.coalesce(func.sum(StockEntry.amount), 0).label("total_amount"),
            func.coalesce(func.sum(StockEntry.price * StockEntry.amount), 0).label("total_value"),
        )
        .select_from(Category)
        .outerjoin(Product, Product.category_id == Category.id)
        .outerjoin(StockEntry, StockEntry.product_id == Product.id)
        .group_by(Category.id, Category.name, Category.icon, Category.color)
        .order_by(desc("product_count"))
    )
    result = await db.execute(query)
    rows = result.all()

    return [
        {
            "id": str(row.id),
            "name": row.name,
            "icon": row.icon,
            "color": row.color,
            "product_count": row.product_count,
            "total_amount": float(row.total_amount),
            "total_value": float(row.total_value),
        }
        for row in rows
    ]


@router.get("/by-location")
async def stats_by_location(db: AsyncSession = Depends(get_db)):
    """Stock grouped by location (utilization)."""
    query = (
        select(
            Location.id,
            Location.name,
            Location.icon,
            Location.is_freezer,
            func.count(StockEntry.id).label("entry_count"),
            func.coalesce(func.sum(StockEntry.amount), 0).label("total_amount"),
            func.coalesce(func.sum(StockEntry.price * StockEntry.amount), 0).label("total_value"),
        )
        .select_from(Location)
        .outerjoin(StockEntry, StockEntry.location_id == Location.id)
        .group_by(Location.id, Location.name, Location.icon, Location.is_freezer)
        .order_by(desc("entry_count"))
    )
    result = await db.execute(query)
    rows = result.all()

    return [
        {
            "id": str(row.id),
            "name": row.name,
            "icon": row.icon,
            "is_freezer": row.is_freezer,
            "entry_count": row.entry_count,
            "total_amount": float(row.total_amount),
            "total_value": float(row.total_value),
        }
        for row in rows
    ]


@router.get("/top-consumed")
async def top_consumed(limit: int = 10, db: AsyncSession = Depends(get_db)):
    """Top N most consumed products based on stock log."""
    query = (
        select(
            Product.id,
            Product.name,
            func.count(StockLog.id).label("consume_count"),
            func.coalesce(func.sum(StockLog.amount), 0).label("total_consumed"),
        )
        .select_from(StockLog)
        .join(Product, Product.id == StockLog.product_id)
        .where(StockLog.action == "consume")
        .group_by(Product.id, Product.name)
        .order_by(desc("total_consumed"))
        .limit(limit)
    )
    result = await db.execute(query)
    rows = result.all()

    return [
        {
            "id": str(row.id),
            "name": row.name,
            "consume_count": row.consume_count,
            "total_consumed": float(row.total_consumed),
        }
        for row in rows
    ]


@router.get("/waste-ratio")
async def waste_ratio(db: AsyncSession = Depends(get_db)):
    """Consumed vs. spoiled (waste) ratio."""
    consumed = (await db.execute(
        select(func.coalesce(func.sum(StockLog.amount), 0))
        .where(StockLog.action == "consume")
    )).scalar() or 0

    spoiled = (await db.execute(
        select(func.coalesce(func.sum(StockLog.amount), 0))
        .where(StockLog.action == "spoiled")
    )).scalar() or 0

    total = float(consumed) + float(spoiled)
    waste_pct = (float(spoiled) / total * 100) if total > 0 else 0

    return {
        "consumed": float(consumed),
        "spoiled": float(spoiled),
        "waste_percentage": round(waste_pct, 1),
    }


@router.get("/activity")
async def activity_stats(days: int = 30, db: AsyncSession = Depends(get_db)):
    """Daily activity over the last N days."""
    since = datetime.now(timezone.utc) - timedelta(days=days)

    query = (
        select(
            func.date(StockLog.created_at).label("day"),
            StockLog.action,
            func.count().label("count"),
            func.coalesce(func.sum(StockLog.amount), 0).label("total"),
        )
        .where(StockLog.created_at >= since)
        .group_by(func.date(StockLog.created_at), StockLog.action)
        .order_by(func.date(StockLog.created_at))
    )
    result = await db.execute(query)
    rows = result.all()

    # Group by day
    days_map: dict[str, dict] = {}
    for row in rows:
        day_str = row.day.isoformat() if row.day else "unknown"
        if day_str not in days_map:
            days_map[day_str] = {"date": day_str, "add": 0, "consume": 0, "spoiled": 0}
        days_map[day_str][row.action] = float(row.total)

    return list(days_map.values())
