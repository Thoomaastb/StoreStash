"""
StoreStash — Pydantic Schemas
Request/response models for the REST API.
"""

import uuid
from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

# Max lengths for text fields (M5 security hardening)
_MAX_DESC = 5000
_MAX_NOTE = 2000
_MAX_UNIT = 50


# ─── Category ───────────────────────────────────────────────

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=_MAX_DESC)
    icon: Optional[str] = Field(None, max_length=50)
    color: Optional[str] = Field(None, pattern=r"^#[0-9a-fA-F]{6}$")
    sort_order: int = 0


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=_MAX_DESC)
    icon: Optional[str] = Field(None, max_length=50)
    color: Optional[str] = Field(None, pattern=r"^#[0-9a-fA-F]{6}$")
    sort_order: Optional[int] = None


class CategoryResponse(CategoryBase):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime


# ─── Location ───────────────────────────────────────────────

class LocationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=_MAX_DESC)
    icon: Optional[str] = Field(None, max_length=50)
    is_freezer: bool = False
    sort_order: int = 0


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=_MAX_DESC)
    icon: Optional[str] = Field(None, max_length=50)
    is_freezer: Optional[bool] = None
    sort_order: Optional[int] = None


class LocationResponse(LocationBase):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime


# ─── Product ────────────────────────────────────────────────

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=300)
    description: Optional[str] = Field(None, max_length=_MAX_DESC)
    barcode: Optional[str] = Field(None, max_length=100)
    category_id: Optional[uuid.UUID] = None
    default_location_id: Optional[uuid.UUID] = None
    min_stock_amount: float = Field(0, ge=0)
    default_quantity_unit: str = Field("Stück", max_length=_MAX_UNIT)
    default_best_before_days: Optional[int] = Field(None, ge=0, le=36500)
    is_favorite: bool = False


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=300)
    description: Optional[str] = Field(None, max_length=_MAX_DESC)
    barcode: Optional[str] = Field(None, max_length=100)
    category_id: Optional[uuid.UUID] = None
    default_location_id: Optional[uuid.UUID] = None
    min_stock_amount: Optional[float] = Field(None, ge=0)
    default_quantity_unit: Optional[str] = Field(None, max_length=_MAX_UNIT)
    default_best_before_days: Optional[int] = Field(None, ge=0, le=36500)
    is_favorite: Optional[bool] = None


class ProductResponse(ProductBase):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    category: Optional[CategoryResponse] = None


class ProductListResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    name: str
    barcode: Optional[str] = None
    category: Optional[CategoryResponse] = None
    default_quantity_unit: str
    min_stock_amount: float
    is_favorite: bool = False
    total_stock: float = 0


# ─── Stock Entry ────────────────────────────────────────────

class StockEntryBase(BaseModel):
    product_id: uuid.UUID
    location_id: uuid.UUID
    amount: float = Field(..., gt=0, le=1_000_000)
    best_before_date: Optional[date] = None
    purchased_date: Optional[date] = None
    price: Optional[float] = Field(None, ge=0, le=1_000_000)
    note: Optional[str] = Field(None, max_length=_MAX_NOTE)


class StockEntryCreate(StockEntryBase):
    pass


class StockEntryUpdate(BaseModel):
    location_id: Optional[uuid.UUID] = None
    amount: Optional[float] = Field(None, gt=0, le=1_000_000)
    best_before_date: Optional[date] = None
    price: Optional[float] = Field(None, ge=0, le=1_000_000)
    note: Optional[str] = Field(None, max_length=_MAX_NOTE)
    opened: Optional[bool] = None


class StockEntryResponse(StockEntryBase):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    opened: bool
    created_at: datetime
    updated_at: datetime
    product: Optional[ProductResponse] = None
    location: Optional[LocationResponse] = None


# ─── Stock Actions ──────────────────────────────────────────

class StockConsumeRequest(BaseModel):
    """Consume stock (reduce amount or remove entry)."""
    stock_entry_id: uuid.UUID
    amount: float = Field(..., gt=0, le=1_000_000)
    spoiled: bool = False
    note: Optional[str] = Field(None, max_length=_MAX_NOTE)


class StockTransferRequest(BaseModel):
    """Transfer stock to a different location."""
    stock_entry_id: uuid.UUID
    target_location_id: uuid.UUID
    amount: Optional[float] = Field(None, gt=0, le=1_000_000)
    note: Optional[str] = Field(None, max_length=_MAX_NOTE)


# ─── Stock Log ──────────────────────────────────────────────

class StockLogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    product_id: uuid.UUID
    stock_entry_id: Optional[uuid.UUID]
    action: str
    amount: float
    location_id: Optional[uuid.UUID]
    note: Optional[str]
    created_at: datetime


# ─── Pagination ─────────────────────────────────────────────

class PaginatedResponse(BaseModel):
    items: list
    total: int
    page: int
    page_size: int
    pages: int
