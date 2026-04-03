---
sidebar_position: 1
title: Installation
---

# Installation

StoreStash läuft in Docker — eine einzige Voraussetzung, ein Befehl zum Starten.

## Voraussetzungen

- **Docker Engine 24+** (rootless mode wird unterstützt ✅)
- **Docker Compose v2**
- Ca. 500 MB Speicher für die Container

:::tip Rootless Docker
StoreStash ist vollständig kompatibel mit rootless Docker. Alle Container laufen als non-root User.
:::

## Installation

### 1. Repository klonen

```bash
git clone https://github.com/Thoomaastb/StoreStash.git
cd StoreStash
```

### 2. Konfiguration erstellen

```bash
cp .env.example .env
```

Öffne die `.env` Datei und setze mindestens:

```env
SECRET_KEY=dein-zufaelliger-geheimer-schluessel
DEBUG=true
```

:::danger SECRET_KEY generieren
Verwende einen zufälligen String. Generiere ihn mit:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```
**Niemals** den Default-Wert in Produktion verwenden!
:::

### 3. Starten

```bash
docker compose up -d
```

StoreStash ist jetzt erreichbar unter **http://localhost:3000** 🎉

### 4. Überprüfen

```bash
docker compose ps          # Alle 4 Services sollten "running" sein
docker compose logs -f     # Logs verfolgen
```

## Erster Start

Beim ersten Start passiert automatisch:
- Datenbank-Tabellen werden erstellt
- **6 Standard-Lagerorte** werden angelegt (Kühlschrank, Gefrierschrank, Speisekammer, ...)
- **10 Standard-Kategorien** werden angelegt (Obst & Gemüse, Milchprodukte, ...)

Falls du ohne Standarddaten starten möchtest:

```env
SEED_DEFAULT_DATA=false
```

## Docker-Services

| Service | Beschreibung | Interner Port |
|---|---|---|
| `nginx` | Reverse Proxy, Security Headers, Rate-Limiting | 80 → extern 3000 |
| `frontend` | SvelteKit SSR | 3000 |
| `backend` | FastAPI REST API | 8000 |
| `db` | PostgreSQL 16 | 5432 (nicht exponiert) |

## Nächste Schritte

- [Konfiguration →](/getting-started/configuration) — Alle Environment-Variablen
- [Erste Schritte →](/getting-started/first-steps) — Erstes Produkt anlegen
- [PWA installieren →](/getting-started/pwa) — Als App auf dem Homescreen
