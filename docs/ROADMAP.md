# StoreStash — Versioning & Roadmap

## Versionsschema

StoreStash folgt [Semantic Versioning](https://semver.org/lang/de/) mit Suffixen:

| Version         | Bedeutung                                        |
|-----------------|--------------------------------------------------|
| `0.x.0-dev`     | Aktive Entwicklung, instabil, keine Garantien    |
| `0.x.0-alpha`   | Feature-komplett für die Version, ungetestet      |
| `0.x.0-beta`    | Getestet, Bugfixes only, bereit für Feedback     |
| `0.x.0`         | Stabiler Release                                  |
| `1.0.0-rc.1`    | Release Candidate — letzter Check vor v1         |
| `1.0.0`         | Erster stabiler Major Release, GitHub Release     |

## Roadmap

### v0.1.0 — Projekt-Skeleton ✅
- Projektstruktur, Docker Compose, Dockerfiles
- FastAPI + SvelteKit Grundgerüst
- PostgreSQL-Anbindung

### v0.2.0 — Datenmodell & API ✅
- SQLAlchemy Models (Products, Categories, Locations, Stock)
- REST API Endpoints (CRUD)
- Pydantic Schemas, Service Layer
- Alembic Migration Setup

### v0.3.0 — Frontend UI ✅
- Mobile-first UI mit Tailwind CSS
- Dashboard, Produkte, Bestand, Lagerorte
- Dark/Light Theme
- Bottom Navigation
- API Client Integration

### v0.4.0 — Stabilität & UX ✅ ← aktuell
- [x] Fehlerbehandlung verbessern (Retry, Offline-Hinweis)
- [x] Formular-Validierung im Frontend
- [x] Lade-Skeletons statt Spinner
- [x] Produktdetail-Seite mit Bestandsübersicht
- [x] Bestand hinzufügen (Bottom Sheet auf Produktseite)
- [x] Logo-Varianten (transparent, weiß, schwarz) theme-aware

### v0.3.5 — License & Release Fix ✅

### v0.3.4 — Logo & Release-Fix ✅
- [x] semantic-release: cycjimmy/semantic-release-action@v4 + v19.0.5
- [x] pip-licenses Format-Fix
- [x] StoreStash Logo (Favicon, Header, About, README)

### v0.3.3 — CI/CD Stabilisierung ✅
- [x] semantic-release lodash-es Fix (npm overrides)
- [x] Build-Workflow: SECRET_KEY für CI-Umgebung
- [x] Lizenzprüfung (Frontend + Backend) im Build-Workflow
- [x] D2-Architekturdiagramm (generiert bei Minor/Major-Releases)

### v0.3.2 — Security Audit & Fixes ✅
- [x] Security Audit (8 Findings gefixt, 3 dokumentiert)
- [x] CORS-Wildcard entfernt, Secret Key Validierung
- [x] SQL LIKE-Injection Fix, Swagger nur im Debug-Modus
- [x] Nginx Security-Header (CSP, Permissions-Policy)
- [x] semantic-release Fix (Node 22 + v25)
- [x] GitHub-URLs auf echtes Repo aktualisiert

### v0.3.1 — CI/CD & Info ✅
- [x] GitHub Actions: Build-Pipeline (Backend, Frontend, Docker Compose)
- [x] GitHub Actions: Release-Pipeline mit semantic-release
- [x] Automatisches Versionieren und Tagging via Conventional Commits
- [x] Info-Seite (Version, Changelog, Copyright, Tech Stack, Lizenz)
- [x] CHANGELOG.md

### v0.4.0 — Stabilität & UX ✅
- [x] Fehlerbehandlung verbessern (Retry, Offline-Hinweis)
- [x] Formular-Validierung im Frontend
- [x] Lade-Skeletons statt Spinner
- [x] Produktdetail-Seite mit Bestandsübersicht
- [x] Bestand hinzufügen (Bottom Sheet auf Produktseite)

### v0.5.1 — Theme-System, Kategorien, Audit Log ✅ ← aktuell
- [x] Theme-System: Tailwind auf CSS-Variablen, 5 Presets + Custom Theme
- [x] Kategorie-Verwaltung (eigene Seite mit CRUD, Icon-Picker, Farbwahl)
- [x] Bestandsverlauf / Audit Log Seite
- [x] GitHub Issue-Templates (Feature Request + Bug Report)
- [x] Feature Request Link in About-Seite

### v0.5.0 — Erweiterte Features ✅
- [x] Kategorie-Verwaltung (eigene Seite mit CRUD)
- [ ] Sortierung & erweiterte Filter *(→ v0.6.0)*
- [x] Bestandsverlauf / Audit Log Ansicht
- [ ] Bulk-Aktionen (mehrere Produkte verbrauchen) *(→ v0.6.0)*

### v0.6.0 — Barcode Scanner & Polish
- [ ] Kamera-basierter Barcode-Scanner
- [ ] Produkt-Lookup via Barcode
- [ ] Quick-Add Workflow: Scan → Menge → Fertig
- [ ] Sortierung & erweiterte Filter (aus v0.5.0)
- [ ] Bulk-Aktionen (mehrere Produkte verbrauchen, aus v0.5.0)

### v0.7.0 — Einkaufsliste
- [ ] Automatische Einkaufsliste (basierend auf Mindestbestand)
- [ ] Manuelle Einkaufsliste
- [ ] Einkaufsliste abhaken → Bestand buchen

### v0.8.0-beta — Authentifizierung & Distribution
- [ ] Lokale User-Verwaltung (Username/Passwort)
- [ ] Session Management
- [ ] Multi-User Support
- [ ] EntraID (Azure AD) OAuth2 Integration
- [ ] GHCR Docker Images (Multi-Arch: amd64 + arm64, rootless)
- [ ] Automatischer Image-Push bei GitHub Release

### v0.9.0-beta — Production Readiness
- [ ] Automated Tests (Backend + Frontend)
- [ ] CI/CD Pipeline (GitHub Actions)
- [ ] Dokumentation vervollständigen
- [ ] Performance-Optimierung
- [ ] Security Audit

### v1.0.0 — Erster stabiler Release 🎉
- [ ] GitHub Release mit Changelog
- [ ] Docker Hub Image
- [ ] Vollständige README mit Screenshots
- [ ] Contributing Guide finalisiert

## Release-Prozess (ab v1.0)

1. Feature-Freeze auf `main`
2. Branch `release/vX.Y.Z` erstellen
3. Version-Bumps in `package.json`, `config.py`, `README.md`
4. Changelog schreiben
5. Tag `vX.Y.Z` setzen
6. GitHub Release mit Changelog erstellen
7. Docker Image bauen und pushen
