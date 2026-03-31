"""
StoreStash — Database Seed
Populates default locations and categories on first start.
Controlled via SEED_DEFAULT_DATA env var (default: true).
Only inserts if the tables are empty — safe to run multiple times.
"""

import logging
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.inventory import Location, Category

logger = logging.getLogger("storestash.seed")

# ─── Default Locations ──────────────────────────────────────

DEFAULT_LOCATIONS = [
    {"name": "Kühlschrank", "icon": "🧊", "description": "Hauptkühlschrank", "is_freezer": False, "sort_order": 1},
    {"name": "Gefrierschrank", "icon": "❄️", "description": "Tiefkühlung", "is_freezer": True, "sort_order": 2},
    {"name": "Speisekammer", "icon": "🗄️", "description": "Trockene Vorräte", "is_freezer": False, "sort_order": 3},
    {"name": "Keller", "icon": "🏠", "description": "Kellervorräte, Getränke", "is_freezer": False, "sort_order": 4},
    {"name": "Vorratsschrank", "icon": "📦", "description": "Küchenschrank", "is_freezer": False, "sort_order": 5},
    {"name": "Gewürzregal", "icon": "🌿", "description": "Gewürze und Kräuter", "is_freezer": False, "sort_order": 6},
]

# ─── Default Categories ─────────────────────────────────────

DEFAULT_CATEGORIES = [
    {"name": "Obst & Gemüse", "icon": "🥬", "color": "#4ade80", "sort_order": 1},
    {"name": "Milchprodukte", "icon": "🧀", "color": "#fbbf24", "sort_order": 2},
    {"name": "Fleisch & Fisch", "icon": "🥩", "color": "#f87171", "sort_order": 3},
    {"name": "Backwaren", "icon": "🍞", "color": "#d4a574", "sort_order": 4},
    {"name": "Getränke", "icon": "🥤", "color": "#60a5fa", "sort_order": 5},
    {"name": "Konserven", "icon": "🥫", "color": "#fb923c", "sort_order": 6},
    {"name": "Tiefkühlware", "icon": "🧊", "color": "#93c5fd", "sort_order": 7},
    {"name": "Gewürze & Soßen", "icon": "🌶️", "color": "#a78bfa", "sort_order": 8},
    {"name": "Snacks", "icon": "🍿", "color": "#fcd34d", "sort_order": 9},
    {"name": "Haushalt", "icon": "🧹", "color": "#a8a29e", "sort_order": 10},
]


async def seed_default_data(session: AsyncSession) -> None:
    """Insert default locations and categories if tables are empty."""

    # Check if locations table is empty
    loc_count = (await session.execute(select(func.count()).select_from(Location))).scalar() or 0
    if loc_count == 0:
        logger.info("Seeding %d default locations...", len(DEFAULT_LOCATIONS))
        for loc_data in DEFAULT_LOCATIONS:
            session.add(Location(**loc_data))
        await session.flush()
        logger.info("Default locations created.")
    else:
        logger.info("Locations table not empty (%d rows), skipping seed.", loc_count)

    # Check if categories table is empty
    cat_count = (await session.execute(select(func.count()).select_from(Category))).scalar() or 0
    if cat_count == 0:
        logger.info("Seeding %d default categories...", len(DEFAULT_CATEGORIES))
        for cat_data in DEFAULT_CATEGORIES:
            session.add(Category(**cat_data))
        await session.flush()
        logger.info("Default categories created.")
    else:
        logger.info("Categories table not empty (%d rows), skipping seed.", cat_count)

    await session.commit()
