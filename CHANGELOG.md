## [0.3.5](https://github.com/Thoomaastb/StoreStash/compare/v0.3.4...v0.3.5) (2026-03-31)


### Bugfixes

* license compliance and semantic-release tag creation (v0.3.5) ([506dc7e](https://github.com/Thoomaastb/StoreStash/commit/506dc7e658a844a8ea4cf17b01c5d243ea0820a5))

# Changelog

Alle relevanten Änderungen an StoreStash werden hier dokumentiert.
Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/de/1.1.0/)
und dieses Projekt folgt [Semantic Versioning](https://semver.org/lang/de/).

> Ab v0.3.1 wird dieses Changelog automatisch durch
> [semantic-release](https://github.com/semantic-release/semantic-release) gepflegt.

## [0.3.5] — 2026-03-31

### Bugfixes
- License Compliance: `greenlet` Dual-Lizenz `MIT AND PSF-2.0` zur Allowlist hinzugefügt,
  `--partial-match` Flag für flexiblere Lizenz-Erkennung
- semantic-release: `persist-credentials` auf `true` (nötig für `@semantic-release/git` Push)
- semantic-release: `conventional-changelog-conventionalcommits` v7 → v6.1.0
  (Kompatibilität mit semantic-release v19)

### Geändert
- Logo aktualisiert (dunkler Hintergrund)

## [0.3.4] — 2026-03-31

### Bugfixes
- semantic-release: Komplett-Umbau auf `cycjimmy/semantic-release-action@v4` mit
  gepinnter semantic-release v19.0.5 (vermeidet lodash-es ESM/CJS Konflikt)
- semantic-release: `@semantic-release/exec` und `@semantic-release/npm` entfernt
  (verursachten lodash template Fehler)
- License Compliance: `pip-licenses` Format-Flag auf `-f plain` korrigiert

### Hinzugefügt
- StoreStash Logo: Favicon, Header, About-Seite, README
- Logo-Datei in `frontend/static/` und `docs/`

### Geändert
- Release-Config vereinfacht (nur changelog + git + github Plugins)

## [0.3.3] — 2026-03-31

### Bugfixes
- semantic-release: lodash-es `assignWith` Fix via npm overrides (lodash-es → lodash CJS)
- semantic-release: pinned v24.2.0 mit lokaler package.json statt globaler Installation
- Build-Workflow: SECRET_KEY + DEBUG env für CI-Umgebung gesetzt

### Hinzugefügt
- Lizenzprüfung im Build-Workflow (Frontend: license-checker-rseidelsohn, Backend: pip-licenses)
- D2-Architekturdiagramm (`docs/architecture.d2`) — wird bei Minor/Major-Releases generiert
- D2-Diagramm-Job in GitHub Actions (generiert SVG + PNG)

### Geändert
- Release-Workflow: lokales npm install statt globaler Pakete (reproduzierbar)
- GHCR Docker Images auf Roadmap v0.8.0 verschoben

## [0.3.2] — 2026-03-31

### Sicherheit
- CORS: Wildcard `*` entfernt, nur explizite Origins erlaubt
- Secret Key: Startup-Validierung, App startet nicht ohne gesetzten Key
- SQL LIKE-Injection: Sonderzeichen in Suchfeld werden escaped
- Swagger UI/OpenAPI: nur im Debug-Modus erreichbar
- Nginx: Content-Security-Policy und Permissions-Policy Header
- Nginx: Explizites `client_max_body_size 2m`
- Nginx: `/docs`, `/redoc`, `/openapi.json` blockiert
- CORS: `allow_methods` und `allow_headers` auf benötigte Werte eingeschränkt
- Health-Endpoint gibt Version nur im Debug-Modus aus

### Geändert
- semantic-release: Node 22 + v25 (Fix für lodash-es/assignWith Bug)
- GitHub-URLs auf https://github.com/Thoomaastb/StoreStash aktualisiert
- .env.example: stärkere Sicherheitshinweise, SECRET_KEY ohne Default

### Hinzugefügt
- Security Audit Dokument (`docs/SECURITY_AUDIT_v0.3.2.md`)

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
