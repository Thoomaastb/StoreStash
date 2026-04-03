---
sidebar_position: 4
title: Categories
---

# Categories API

## Auflisten

<span className="api-method get">GET</span> `/categories`

## Erstellen

<span className="api-method post">POST</span> `/categories`

```json
{ "name": "Milchprodukte", "icon": "🧀", "color": "#fbbf24", "sort_order": 2 }
```

## Aktualisieren

<span className="api-method patch">PATCH</span> `/categories/{id}`

## Löschen

<span className="api-method delete">DELETE</span> `/categories/{id}`

Schlägt fehl wenn noch Produkte zugewiesen sind.
