"""
StoreStash — Locations API
CRUD endpoints for storage locations.
"""

import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.auth import get_current_auth
from app.schemas.inventory import (
    LocationCreate,
    LocationResponse,
    LocationUpdate,
)
from app.services import inventory_service as svc

router = APIRouter(prefix="/locations", tags=["Locations"], dependencies=[Depends(get_current_auth)])


@router.get("", response_model=list[LocationResponse])
async def list_locations(db: AsyncSession = Depends(get_db)):
    """List all storage locations."""
    return await svc.get_locations(db)


@router.get("/{location_id}", response_model=LocationResponse)
async def get_location(location_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """Get a single location by ID."""
    location = await svc.get_location(db, location_id)
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    return location


@router.post("", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
async def create_location(data: LocationCreate, db: AsyncSession = Depends(get_db)):
    """Create a new storage location."""
    return await svc.create_location(db, **data.model_dump())


@router.patch("/{location_id}", response_model=LocationResponse)
async def update_location(
    location_id: uuid.UUID,
    data: LocationUpdate,
    db: AsyncSession = Depends(get_db),
):
    """Update a location (partial update)."""
    location = await svc.update_location(
        db, location_id, **data.model_dump(exclude_unset=True)
    )
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    return location


@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_location(location_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """Delete a storage location."""
    deleted = await svc.delete_location(db, location_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Location not found")
