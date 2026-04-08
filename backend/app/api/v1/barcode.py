"""
StoreStash — Barcode API
Proxy endpoint for Open Food Facts lookups.
Keeps external API calls server-side (CSP-compliant, rate-controllable).
"""

import logging
from typing import Optional

import httpx
from fastapi import APIRouter, Depends, HTTPException

from app.core.auth import get_current_auth

router = APIRouter(prefix="/barcode", tags=["Barcode"], dependencies=[Depends(get_current_auth)])

logger = logging.getLogger("storestash.barcode")

OFF_BASE = "https://world.openfoodfacts.org/api/v2/product"
OFF_TIMEOUT = 8.0  # seconds


@router.get("/{code}")
async def lookup_barcode(code: str):
    """Look up a barcode via Open Food Facts.

    Returns product name, brand, categories, image, and quantity if available.
    Returns 404 if not found in Open Food Facts database.
    """
    # Validate barcode format (EAN-8, EAN-13, UPC-A)
    clean = code.strip()
    if not clean.isdigit() or len(clean) < 8 or len(clean) > 14:
        raise HTTPException(status_code=400, detail="Invalid barcode format")

    try:
        async with httpx.AsyncClient(timeout=OFF_TIMEOUT) as client:
            resp = await client.get(
                f"{OFF_BASE}/{clean}",
                params={"fields": "product_name,brands,categories,image_url,quantity,nutriscore_grade"},
                headers={"User-Agent": "StoreStash/0.8.0 (https://github.com/Thoomaastb/StoreStash)"},
            )
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Open Food Facts timeout")
    except httpx.RequestError as e:
        logger.warning("OFF request failed: %s", e)
        raise HTTPException(status_code=502, detail="Open Food Facts unreachable")

    if resp.status_code != 200:
        raise HTTPException(status_code=502, detail="Open Food Facts error")

    data = resp.json()

    if data.get("status") != 1 or "product" not in data:
        raise HTTPException(status_code=404, detail="Product not found in Open Food Facts")

    product = data["product"]

    # Extract and clean fields
    name = product.get("product_name", "").strip()
    brand = product.get("brands", "").strip()
    categories_raw = product.get("categories", "")
    image_url = product.get("image_url", "")
    quantity = product.get("quantity", "")
    nutriscore = product.get("nutriscore_grade", "")

    # Build display name: "Brand - Product" or just "Product"
    display_name = f"{brand} — {name}" if brand and name else name or brand or f"Barcode {clean}"

    # Parse categories (OFF uses comma-separated, sometimes with language prefixes)
    category_list = []
    if categories_raw:
        for cat in categories_raw.split(","):
            cat = cat.strip()
            # Remove language prefix like "en:" or "de:"
            if ":" in cat:
                cat = cat.split(":", 1)[1].strip()
            if cat:
                category_list.append(cat)

    return {
        "barcode": clean,
        "found": True,
        "name": display_name,
        "brand": brand,
        "categories": category_list[:5],  # Max 5 categories
        "image_url": image_url,
        "quantity": quantity,
        "nutriscore": nutriscore,
    }
