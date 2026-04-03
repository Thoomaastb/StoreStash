"""
StoreStash — Inventory Service
Business logic for stock operations, separated from API layer.
"""

import uuid
from datetime import date
from typing import Optional

from sqlalchemy import select, func, or_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.inventory import Category, Location, Product, StockEntry, StockLog


def _escape_like(value: str) -> str:
    """Escape special LIKE characters to prevent pattern injection."""
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


# ─── Categories ─────────────────────────────────────────────

async def get_categories(db: AsyncSession) -> list[Category]:
    result = await db.execute(
        select(Category).order_by(Category.sort_order, Category.name)
    )
    return list(result.scalars().all())


async def get_category(db: AsyncSession, category_id: uuid.UUID) -> Optional[Category]:
    result = await db.execute(select(Category).where(Category.id == category_id))
    return result.scalar_one_or_none()


async def create_category(db: AsyncSession, **kwargs) -> Category:
    category = Category(**kwargs)
    db.add(category)
    await db.flush()
    await db.refresh(category)
    return category


async def update_category(
    db: AsyncSession, category_id: uuid.UUID, **kwargs
) -> Optional[Category]:
    category = await get_category(db, category_id)
    if not category:
        return None
    for key, value in kwargs.items():
        if value is not None:
            setattr(category, key, value)
    await db.flush()
    await db.refresh(category)
    return category


async def delete_category(db: AsyncSession, category_id: uuid.UUID) -> bool:
    category = await get_category(db, category_id)
    if not category:
        return False
    await db.delete(category)
    await db.flush()
    return True


# ─── Locations ──────────────────────────────────────────────

async def get_locations(db: AsyncSession) -> list[Location]:
    result = await db.execute(
        select(Location).order_by(Location.sort_order, Location.name)
    )
    return list(result.scalars().all())


async def get_location(db: AsyncSession, location_id: uuid.UUID) -> Optional[Location]:
    result = await db.execute(select(Location).where(Location.id == location_id))
    return result.scalar_one_or_none()


async def create_location(db: AsyncSession, **kwargs) -> Location:
    location = Location(**kwargs)
    db.add(location)
    await db.flush()
    await db.refresh(location)
    return location


async def update_location(
    db: AsyncSession, location_id: uuid.UUID, **kwargs
) -> Optional[Location]:
    location = await get_location(db, location_id)
    if not location:
        return None
    for key, value in kwargs.items():
        if value is not None:
            setattr(location, key, value)
    await db.flush()
    await db.refresh(location)
    return location


async def delete_location(db: AsyncSession, location_id: uuid.UUID) -> bool:
    location = await get_location(db, location_id)
    if not location:
        return False
    await db.delete(location)
    await db.flush()
    return True


# ─── Products ───────────────────────────────────────────────

async def get_products(
    db: AsyncSession,
    search: Optional[str] = None,
    category_id: Optional[uuid.UUID] = None,
    page: int = 1,
    page_size: int = 50,
) -> tuple[list[Product], int]:
    query = (
        select(Product)
        .options(selectinload(Product.category), selectinload(Product.stock_entries))
        .order_by(Product.name)
    )

    if search:
        safe_search = _escape_like(search)
        query = query.where(
            or_(
                Product.name.ilike(f"%{safe_search}%"),
                Product.barcode.ilike(f"%{safe_search}%"),
            )
        )

    if category_id:
        query = query.where(Product.category_id == category_id)

    # Count total
    count_query = select(func.count()).select_from(query.subquery())
    total = (await db.execute(count_query)).scalar() or 0

    # Paginate
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    products = list(result.scalars().all())

    return products, total


async def get_product(db: AsyncSession, product_id: uuid.UUID) -> Optional[Product]:
    result = await db.execute(
        select(Product)
        .options(
            selectinload(Product.category),
            selectinload(Product.stock_entries).selectinload(StockEntry.location),
        )
        .where(Product.id == product_id)
    )
    return result.scalar_one_or_none()


async def create_product(db: AsyncSession, **kwargs) -> Product:
    product = Product(**kwargs)
    db.add(product)
    await db.flush()
    # Re-fetch with relationships loaded for proper serialization
    result = await db.execute(
        select(Product)
        .options(selectinload(Product.category), selectinload(Product.stock_entries))
        .where(Product.id == product.id)
    )
    return result.scalar_one()


async def update_product(
    db: AsyncSession, product_id: uuid.UUID, **kwargs
) -> Optional[Product]:
    product = await get_product(db, product_id)
    if not product:
        return None
    for key, value in kwargs.items():
        if value is not None:
            setattr(product, key, value)
    await db.flush()
    await db.refresh(product)
    return product


async def delete_product(db: AsyncSession, product_id: uuid.UUID) -> bool:
    product = await get_product(db, product_id)
    if not product:
        return False
    await db.delete(product)
    await db.flush()
    return True


# ─── Stock Entries ──────────────────────────────────────────

async def get_stock_entries(
    db: AsyncSession,
    product_id: Optional[uuid.UUID] = None,
    location_id: Optional[uuid.UUID] = None,
    expiring_before: Optional[date] = None,
) -> list[StockEntry]:
    query = (
        select(StockEntry)
        .options(
            selectinload(StockEntry.product).selectinload(Product.category),
            selectinload(StockEntry.location),
        )
        .order_by(StockEntry.best_before_date.asc().nullslast())
    )

    if product_id:
        query = query.where(StockEntry.product_id == product_id)
    if location_id:
        query = query.where(StockEntry.location_id == location_id)
    if expiring_before:
        query = query.where(StockEntry.best_before_date <= expiring_before)

    result = await db.execute(query)
    return list(result.scalars().all())


async def add_stock(db: AsyncSession, **kwargs) -> StockEntry:
    # H5 Fix: Validate that product and location exist before inserting
    product_id = kwargs.get("product_id")
    location_id = kwargs.get("location_id")

    if product_id:
        product = await get_product(db, product_id)
        if not product:
            raise ValueError(f"Product {product_id} not found")

    if location_id:
        location = await get_location(db, location_id)
        if not location:
            raise ValueError(f"Location {location_id} not found")

    entry = StockEntry(**kwargs)
    db.add(entry)
    await db.flush()

    # Log the action
    log = StockLog(
        product_id=entry.product_id,
        stock_entry_id=entry.id,
        action="add",
        amount=entry.amount,
        location_id=entry.location_id,
    )
    db.add(log)
    await db.flush()

    # Re-fetch with relationships for proper serialization
    result = await db.execute(
        select(StockEntry)
        .options(
            selectinload(StockEntry.product).selectinload(Product.category),
            selectinload(StockEntry.location),
        )
        .where(StockEntry.id == entry.id)
    )
    return result.scalar_one()


async def consume_stock(
    db: AsyncSession,
    stock_entry_id: uuid.UUID,
    amount: float,
    spoiled: bool = False,
    note: Optional[str] = None,
) -> Optional[StockEntry]:
    result = await db.execute(
        select(StockEntry)
        .options(
            selectinload(StockEntry.product).selectinload(Product.category),
            selectinload(StockEntry.location),
        )
        .where(StockEntry.id == stock_entry_id)
    )
    entry = result.scalar_one_or_none()
    if not entry:
        return None

    action = "spoiled" if spoiled else "consume"

    if amount >= entry.amount:
        # Remove entire entry
        log = StockLog(
            product_id=entry.product_id,
            stock_entry_id=entry.id,
            action=action,
            amount=entry.amount,
            location_id=entry.location_id,
            note=note,
        )
        db.add(log)
        await db.delete(entry)
        await db.flush()
        return None
    else:
        entry.amount -= amount
        log = StockLog(
            product_id=entry.product_id,
            stock_entry_id=entry.id,
            action=action,
            amount=amount,
            location_id=entry.location_id,
            note=note,
        )
        db.add(log)
        await db.flush()
        await db.refresh(entry)
        return entry


async def transfer_stock(
    db: AsyncSession,
    stock_entry_id: uuid.UUID,
    target_location_id: uuid.UUID,
    amount: Optional[float] = None,
    note: Optional[str] = None,
) -> Optional[StockEntry]:
    result = await db.execute(
        select(StockEntry).where(StockEntry.id == stock_entry_id)
    )
    entry = result.scalar_one_or_none()
    if not entry:
        return None

    transfer_amount = amount or entry.amount

    if transfer_amount >= entry.amount:
        # Move entire entry
        old_location = entry.location_id
        entry.location_id = target_location_id
        log = StockLog(
            product_id=entry.product_id,
            stock_entry_id=entry.id,
            action="transfer",
            amount=entry.amount,
            location_id=target_location_id,
            note=f"From location {old_location}. {note or ''}".strip(),
        )
        db.add(log)
        await db.flush()
        await db.refresh(entry)
        return entry
    else:
        # Split: reduce original, create new entry at target
        entry.amount -= transfer_amount
        new_entry = StockEntry(
            product_id=entry.product_id,
            location_id=target_location_id,
            amount=transfer_amount,
            best_before_date=entry.best_before_date,
            purchased_date=entry.purchased_date,
            price=entry.price,
            note=entry.note,
            opened=entry.opened,
        )
        db.add(new_entry)
        log = StockLog(
            product_id=entry.product_id,
            stock_entry_id=new_entry.id,
            action="transfer",
            amount=transfer_amount,
            location_id=target_location_id,
            note=f"Split from {entry.id}. {note or ''}".strip(),
        )
        db.add(log)
        await db.flush()
        await db.refresh(new_entry)
        return new_entry


async def get_stock_log(
    db: AsyncSession,
    product_id: Optional[uuid.UUID] = None,
    limit: int = 50,
) -> list[StockLog]:
    query = select(StockLog).order_by(StockLog.created_at.desc()).limit(limit)
    if product_id:
        query = query.where(StockLog.product_id == product_id)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_weighted_avg_price(
    db: AsyncSession,
    product_id: uuid.UUID,
) -> Optional[float]:
    """Calculate weighted average price for a product (weighted by amount).
    Only considers entries where price is set."""
    result = await db.execute(
        select(StockEntry.amount, StockEntry.price)
        .where(StockEntry.product_id == product_id)
        .where(StockEntry.price.isnot(None))
        .where(StockEntry.price > 0)
    )
    rows = result.all()
    if not rows:
        return None

    total_value = sum(row.amount * row.price for row in rows)
    total_amount = sum(row.amount for row in rows)

    if total_amount <= 0:
        return None

    return round(total_value / total_amount, 2)
