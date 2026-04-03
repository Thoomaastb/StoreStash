---
sidebar_position: 5
title: Locations
---

# Locations API

## Auflisten

<span className="api-method get">GET</span> `/locations`

## Erstellen

<span className="api-method post">POST</span> `/locations`

```json
{ "name": "Kühlschrank", "icon": "🧊", "description": "Hauptkühlschrank", "is_freezer": false }
```

## Aktualisieren

<span className="api-method patch">PATCH</span> `/locations/{id}`

## Löschen

<span className="api-method delete">DELETE</span> `/locations/{id}`

Schlägt fehl wenn noch Bestandseinträge zugewiesen sind.
