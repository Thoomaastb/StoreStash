"""
StoreStash — Products API
CRUD endpoints for products with search and pagination.
"""

import math
import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.auth import get_current_auth
from app.schemas.inventory import (
    PaginatedResponse,
    ProductCreate,
    ProductListResponse,
    ProductResponse,
    ProductUpdate,
)
from app.services import inventory_service as svc

router = APIRouter(prefix="/products", tags=["Products"], dependencies=[Depends(get_current_auth)])


@router.get("", response_model=PaginatedResponse)
async def list_products(
    search: Optional[str] = Query(None, min_length=1, description="Search by name or barcode"),
    category_id: Optional[uuid.UUID] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
):
    """List products with optional search, filtering, and pagination."""
    products, total = await svc.get_products(
        db, search=search, category_id=category_id, page=page, page_size=page_size
    )

    items = []
    for p in products:
        items.append(
            ProductListResponse(
                id=p.id,
                name=p.name,
                barcode=p.barcode,
                category=p.category,
                default_quantity_unit=p.default_quantity_unit,
                min_stock_amount=p.min_stock_amount,
                total_stock=p.total_stock,
            )
        )

    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        pages=math.ceil(total / page_size) if total > 0 else 0,
    )


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """Get a single product with its category and stock entries."""
    product = await svc.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(data: ProductCreate, db: AsyncSession = Depends(get_db)):
    """Create a new product."""
    return await svc.create_product(db, **data.model_dump())


@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: uuid.UUID,
    data: ProductUpdate,
    db: AsyncSession = Depends(get_db),
):
    """Update a product (partial update)."""
    product = await svc.update_product(
        db, product_id, **data.model_dump(exclude_unset=True)
    )
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """Delete a product and all its stock entries."""
    deleted = await svc.delete_product(db, product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")


@router.patch("/{product_id}/favorite")
async def toggle_favorite(product_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """Toggle the is_favorite flag on a product."""
    product = await svc.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product.is_favorite = not product.is_favorite
    await db.flush()
    await db.commit()
    await db.refresh(product)
    return {"id": str(product.id), "is_favorite": product.is_favorite}
