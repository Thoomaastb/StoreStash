"""
StoreStash — Database Seed
Populates default locations/categories on first start (SEED_DEFAULT_DATA=true).
Populates sample products, stock, and log entries in demo mode (DEMO_MODE=true).
Both are idempotent — safe to run multiple times.
"""

import logging
import uuid
from datetime import date, timedelta, datetime
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.inventory import Location, Category, Product, StockEntry, StockLog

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

# ─── Demo Products ──────────────────────────────────────────

# (name, category_name, unit, min_stock, barcode, best_before_days)
DEMO_PRODUCTS = [
    # Milchprodukte
    ("Vollmilch 3,5%", "Milchprodukte", "Stück", 2, "4014500513003", 10),
    ("Bio-Butter", "Milchprodukte", "Stück", 1, "4000400120755", 30),
    ("Naturjoghurt", "Milchprodukte", "Stück", 2, "4014500516004", 14),
    ("Gouda jung", "Milchprodukte", "Stück", 1, "4002468098205", 21),
    ("Sahne 30%", "Milchprodukte", "Stück", 1, "4014500503509", 12),

    # Obst & Gemüse
    ("Bananen", "Obst & Gemüse", "Stück", 3, None, 5),
    ("Tomaten", "Obst & Gemüse", "Stück", 4, None, 7),
    ("Karotten 1kg", "Obst & Gemüse", "Packung", 1, "4388860587968", 14),
    ("Äpfel Elstar", "Obst & Gemüse", "Stück", 3, None, 14),
    ("Paprika rot", "Obst & Gemüse", "Stück", 2, None, 7),
    ("Zwiebeln", "Obst & Gemüse", "Netz", 1, None, 30),

    # Fleisch & Fisch
    ("Hähnchenbrust", "Fleisch & Fisch", "Packung", 1, None, 5),
    ("Bio-Hackfleisch", "Fleisch & Fisch", "Packung", 0, None, 3),
    ("Räucherlachs", "Fleisch & Fisch", "Packung", 0, "4060800300812", 10),

    # Backwaren
    ("Vollkornbrot", "Backwaren", "Stück", 1, None, 5),
    ("Toastbrot", "Backwaren", "Packung", 1, "4009249002345", 10),
    ("Brötchen", "Backwaren", "Stück", 4, None, 2),

    # Getränke
    ("Mineralwasser 1,5L", "Getränke", "Flasche", 6, "4100060012345", 365),
    ("Orangensaft", "Getränke", "Packung", 1, "4009900512305", 10),
    ("Hafermilch", "Getränke", "Packung", 2, "4260188780053", 90),

    # Konserven
    ("Passierte Tomaten", "Konserven", "Dose", 3, "8001080010608", 730),
    ("Kidneybohnen", "Konserven", "Dose", 2, "4006276033206", 730),
    ("Kokosmilch", "Konserven", "Dose", 2, "8850987101038", 730),
    ("Mais", "Konserven", "Dose", 2, "4002590013107", 730),

    # Tiefkühlware
    ("TK-Pizza Margherita", "Tiefkühlware", "Stück", 2, "4009233013579", 180),
    ("TK-Erbsen", "Tiefkühlware", "Packung", 1, "4260012345678", 365),
    ("TK-Spinat", "Tiefkühlware", "Packung", 1, None, 365),
    ("Eiscreme Vanille", "Tiefkühlware", "Packung", 1, "8712566300990", 365),

    # Gewürze & Soßen
    ("Salz", "Gewürze & Soßen", "Packung", 1, None, 1825),
    ("Pfeffer", "Gewürze & Soßen", "Mühle", 1, None, 1095),
    ("Olivenöl", "Gewürze & Soßen", "Flasche", 1, "8002270014918", 365),
    ("Sojasauce", "Gewürze & Soßen", "Flasche", 1, "8710605090604", 730),
    ("Ketchup", "Gewürze & Soßen", "Flasche", 1, "87157277", 365),
    ("Senf mittelscharf", "Gewürze & Soßen", "Tube", 1, "4000400128607", 365),

    # Snacks
    ("Studentenfutter", "Snacks", "Packung", 1, None, 180),
    ("Chips Paprika", "Snacks", "Tüte", 0, "4003586008237", 120),
    ("Schokolade Vollmilch", "Snacks", "Tafel", 2, "4000539082405", 270),

    # Haushalt
    ("Spülmittel", "Haushalt", "Flasche", 1, None, 730),
    ("Küchenrolle", "Haushalt", "Packung", 2, None, None),
    ("Müllbeutel 60L", "Haushalt", "Rolle", 1, None, None),
]

# (product_name, location_name, amount, price, days_until_expiry, days_ago_purchased)
DEMO_STOCK = [
    # Kühlschrank
    ("Vollmilch 3,5%", "Kühlschrank", 3, 1.29, 6, 2),
    ("Bio-Butter", "Kühlschrank", 1, 2.49, 18, 3),
    ("Naturjoghurt", "Kühlschrank", 4, 0.59, 10, 1),
    ("Gouda jung", "Kühlschrank", 1, 2.19, 14, 4),
    ("Sahne 30%", "Kühlschrank", 2, 0.79, 8, 2),
    ("Bananen", "Kühlschrank", 5, 0.25, 3, 1),
    ("Tomaten", "Kühlschrank", 6, 0.45, 5, 2),
    ("Paprika rot", "Kühlschrank", 3, 0.89, 5, 2),
    ("Hähnchenbrust", "Kühlschrank", 2, 3.99, 3, 0),
    ("Räucherlachs", "Kühlschrank", 1, 3.49, 7, 1),
    ("Orangensaft", "Kühlschrank", 1, 1.99, 6, 3),
    ("Hafermilch", "Kühlschrank", 1, 1.89, None, 5),

    # Speisekammer
    ("Passierte Tomaten", "Speisekammer", 5, 0.69, 400, 30),
    ("Kidneybohnen", "Speisekammer", 3, 0.89, 500, 20),
    ("Kokosmilch", "Speisekammer", 4, 1.29, 600, 15),
    ("Mais", "Speisekammer", 2, 0.79, 450, 25),
    ("Zwiebeln", "Speisekammer", 1, 1.49, 20, 5),
    ("Karotten 1kg", "Speisekammer", 1, 1.29, 10, 3),
    ("Toastbrot", "Speisekammer", 1, 1.39, 7, 2),
    ("Vollkornbrot", "Speisekammer", 1, 2.89, 4, 1),
    ("Mineralwasser 1,5L", "Speisekammer", 8, 0.49, 300, 10),
    ("Studentenfutter", "Speisekammer", 2, 2.99, 90, 7),
    ("Schokolade Vollmilch", "Speisekammer", 3, 1.19, 180, 5),

    # Vorratsschrank
    ("Salz", "Vorratsschrank", 1, 0.49, 1500, 60),
    ("Pfeffer", "Vorratsschrank", 1, 2.99, 800, 45),
    ("Olivenöl", "Vorratsschrank", 1, 5.49, 200, 20),
    ("Sojasauce", "Vorratsschrank", 1, 2.29, 400, 30),
    ("Ketchup", "Vorratsschrank", 1, 1.69, 200, 15),
    ("Senf mittelscharf", "Vorratsschrank", 1, 1.29, 250, 20),

    # Gefrierschrank
    ("TK-Pizza Margherita", "Gefrierschrank", 3, 2.49, 120, 10),
    ("TK-Erbsen", "Gefrierschrank", 2, 1.49, 200, 14),
    ("TK-Spinat", "Gefrierschrank", 1, 1.29, 250, 20),
    ("Eiscreme Vanille", "Gefrierschrank", 1, 3.99, 180, 7),
    ("Bio-Hackfleisch", "Gefrierschrank", 1, 4.49, 60, 5),

    # Haushalt
    ("Spülmittel", "Vorratsschrank", 2, 1.49, None, 14),
    ("Küchenrolle", "Vorratsschrank", 4, 0.99, None, 7),
    ("Müllbeutel 60L", "Vorratsschrank", 1, 2.49, None, 10),

    # Snacks
    ("Chips Paprika", "Vorratsschrank", 1, 1.79, 80, 3),

    # Zweiter Eintrag: schon angebrochene Milch
    ("Vollmilch 3,5%", "Kühlschrank", 1, 1.29, 2, 5),

    # Brötchen vom Bäcker
    ("Brötchen", "Kühlschrank", 6, 0.35, 1, 0),

    # Äpfel
    ("Äpfel Elstar", "Kühlschrank", 4, 0.49, 10, 3),
]


async def seed_default_data(session: AsyncSession) -> None:
    """Insert default locations and categories if tables are empty."""

    loc_count = (await session.execute(select(func.count()).select_from(Location))).scalar() or 0
    if loc_count == 0:
        logger.info("Seeding %d default locations...", len(DEFAULT_LOCATIONS))
        for loc_data in DEFAULT_LOCATIONS:
            session.add(Location(**loc_data))
        await session.flush()
        logger.info("Default locations created.")
    else:
        logger.info("Locations table not empty (%d rows), skipping seed.", loc_count)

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


async def seed_demo_data(session: AsyncSession) -> None:
    """Insert demo products and stock entries. Requires locations and categories to exist."""

    # Check if products already exist (demo already seeded)
    prod_count = (await session.execute(select(func.count()).select_from(Product))).scalar() or 0
    if prod_count > 0:
        logger.info("Products table not empty (%d rows), skipping demo seed.", prod_count)
        return

    logger.info("🎭 Demo mode: seeding sample data...")

    # Load locations and categories by name for reference
    locs = {loc.name: loc for loc in (await session.execute(select(Location))).scalars().all()}
    cats = {cat.name: cat for cat in (await session.execute(select(Category))).scalars().all()}

    if not locs or not cats:
        logger.warning("Cannot seed demo data: locations or categories missing. Enable SEED_DEFAULT_DATA first.")
        return

    # Create products
    products: dict[str, Product] = {}
    for name, cat_name, unit, min_stock, barcode, best_before_days in DEMO_PRODUCTS:
        cat = cats.get(cat_name)
        product = Product(
            name=name,
            category_id=cat.id if cat else None,
            default_quantity_unit=unit,
            min_stock_amount=min_stock,
            barcode=barcode,
            default_best_before_days=best_before_days,
        )
        session.add(product)
        products[name] = product

    await session.flush()
    logger.info("Created %d demo products.", len(products))

    # Create stock entries
    today = date.today()
    entry_count = 0
    for prod_name, loc_name, amount, price, days_exp, days_ago in DEMO_STOCK:
        product = products.get(prod_name)
        location = locs.get(loc_name)
        if not product or not location:
            continue

        best_before = (today + timedelta(days=days_exp)) if days_exp is not None else None
        purchased = today - timedelta(days=days_ago)

        entry = StockEntry(
            product_id=product.id,
            location_id=location.id,
            amount=amount,
            price=price,
            best_before_date=best_before,
            purchased_date=purchased,
        )
        session.add(entry)
        await session.flush()

        # Add log entry
        log = StockLog(
            product_id=product.id,
            stock_entry_id=entry.id,
            action="add",
            amount=amount,
            location_id=location.id,
            note="Demo-Daten",
        )
        session.add(log)
        entry_count += 1

    await session.flush()
    logger.info("Created %d demo stock entries with log.", entry_count)

    await session.commit()
    logger.info("🎭 Demo data seeding complete!")
