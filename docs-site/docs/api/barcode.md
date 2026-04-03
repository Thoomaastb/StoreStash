---
sidebar_position: 6
title: Barcode
---

# Barcode API

## Barcode nachschlagen

<span className="api-method get">GET</span> `/barcode/{code}`

Sucht den Barcode in der Open Food Facts Datenbank.

**Parameter:** `code` — EAN-8, EAN-13 oder UPC-A (8–14 Ziffern)

**Response 200 (gefunden):**
```json
{
  "barcode": "4014500513003",
  "found": true,
  "name": "Weihenstephan — Frische Alpenmilch 3.5%",
  "brand": "Weihenstephan",
  "categories": ["Milch", "Frischmilch", "Vollmilch"],
  "image_url": "https://images.openfoodfacts.org/...",
  "quantity": "1L",
  "nutriscore": "b"
}
```

**Response 404 (nicht gefunden):**
```json
{ "detail": "Product not found in Open Food Facts" }
```

**Response 400 (ungültiges Format):**
```json
{ "detail": "Invalid barcode format" }
```

:::info Rate-Limiting
Der Backend-Proxy hat ein Timeout von 8 Sekunden für die Open Food Facts API. Bei Timeout wird 504 zurückgegeben.
:::
