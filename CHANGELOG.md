# Changelog

Alle relevanten Änderungen an StoreStash werden hier dokumentiert.
Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/de/1.1.0/)
und dieses Projekt folgt [Semantic Versioning](https://semver.org/lang/de/).

> Ab v0.3.1 wird dieses Changelog automatisch durch
> [semantic-release](https://github.com/semantic-release/semantic-release) gepflegt.

## [0.3.1] — 2026-03-31

### Hinzugefügt
- GitHub Actions CI/CD Pipeline (Build + Release)
- semantic-release für automatische Versionierung und Tagging
- Info-Seite mit Changelog-Link und Copyright
- CHANGELOG.md

### Geändert
- Versionsschema auf SemVer mit `-dev`/`-alpha`/`-beta` Suffixen

## [0.3.0] — 2026-03-31

### Hinzugefügt
- Dashboard mit Übersicht (Produkte, knapper Bestand, ablaufend)
- Produkte-Seite mit Suche, Kategorie-Filter, Hinzufügen
- Bestandsseite mit Verbrauchen-Dialog und Lagerort-Filter
- Lagerorte-Verwaltung mit Icon-Picker
- Dark/Light Theme mit automatischer Systemerkennung
- Bottom Navigation (mobile-optimiert)
- Toast-Benachrichtigungen
- Typed API Client

### Bugfixes
- Frontend Dockerfile: `npm ci` → `npm install` (fehlende lockfile)
- Paketversionen pinned (Svelte 4 + SvelteKit 2 Kompatibilität)
- API Client: relative URLs statt Docker-interner Hostnames
- CORS-Konfiguration für Nginx-Proxy erweitert

## [0.2.0] — 2026-03-31

### Hinzugefügt
- SQLAlchemy Models: Category, Location, Product, StockEntry, StockLog
- REST API: vollständiges CRUD für alle Ressourcen
- Stock-Operationen: Hinzufügen, Verbrauchen, Umlagern
- Audit-Log für alle Bestandsänderungen
- Pydantic v2 Request/Response Schemas
- Service Layer (Business-Logik getrennt von API)
- Alembic Migrations Setup

## [0.1.0] — 2026-03-31

### Hinzugefügt
- Projektstruktur (Monorepo: backend + frontend)
- Docker Compose mit 4 Services (db, backend, frontend, nginx)
- FastAPI Grundgerüst mit Health Check
- SvelteKit Grundgerüst mit Tailwind CSS
- PostgreSQL 16 Anbindung (async via asyncpg)
- Nginx Reverse Proxy mit Rate Limiting
- README, LICENSE (AGPL-3.0), .env.example
