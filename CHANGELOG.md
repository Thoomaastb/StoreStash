<<<<<<< HEAD
=======
## [0.9.0](https://github.com/Thoomaastb/StoreStash/compare/v0.8.0...v0.9.0) (2026-04-01)


### Features

* **minor:** PWA installable and quick consume dashboard (v0.9.0) ([a15969d](https://github.com/Thoomaastb/StoreStash/commit/a15969dc1fc0b80ffabef5b6f277d6eccce6f46f))

<<<<<<< HEAD
=======
## [0.8.0](https://github.com/Thoomaastb/StoreStash/compare/v0.7.4...v0.8.0) (2026-04-01)


### Features

* **minor:** barcode scanner with Open Food Facts integration (v0.8.0) ([50bf076](https://github.com/Thoomaastb/StoreStash/commit/50bf076835d59c34b44df60d675a978e7e3cf9ad))

<<<<<<< HEAD
=======
## [0.7.4](https://github.com/Thoomaastb/StoreStash/compare/v0.7.3...v0.7.4) (2026-04-01)


### Bugfixes

* stock create 500, integer amounts default, weighted avg price (v0.7.4) ([f465a6a](https://github.com/Thoomaastb/StoreStash/commit/f465a6a5584d8a8a91307003535af52ddd6e8fce))

<<<<<<< HEAD
=======
## [0.7.3](https://github.com/Thoomaastb/StoreStash/compare/v0.7.2...v0.7.3) (2026-04-01)


### Bugfixes

* settings page, i18n system, OLED theme fix, device session (v0.7.3) ([46078a4](https://github.com/Thoomaastb/StoreStash/commit/46078a4141de428ae6ef20db2c4001f0c493a8b2))

## [0.7.2](https://github.com/Thoomaastb/StoreStash/compare/v0.7.1...v0.7.2) (2026-04-01)


### Bugfixes

* add sorting, stock filters, and bulk consume actions (v0.7.2) ([caba2b7](https://github.com/Thoomaastb/StoreStash/commit/caba2b7604e16d2c151a178c746261602209ab8b))

>>>>>>> 23d0bfd32bd70d4448219620518dabfb94d50362
>>>>>>> bb35662706a8fdcd0c1d733f712e7f020bede7fd
>>>>>>> b2d6922fba26b9dc766dc098acdb17c6cb20c7e4
>>>>>>> 569aa8a0de7c427a2c4ff4ca1a535a411dcdd45c
# Changelog

Alle relevanten Änderungen an StoreStash werden hier dokumentiert.
Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/de/1.1.0/)
und dieses Projekt folgt [Semantic Versioning](https://semver.org/lang/de/).

> Ab v0.3.1 wird dieses Changelog automatisch durch
> [semantic-release](https://github.com/semantic-release/semantic-release) gepflegt.

## [0.9.0] — 2026-04-01

### Features
- **PWA installierbar** — Manifest, Service Worker, Add-to-Homescreen
  - Standalone Fullscreen-Modus (kein Browser-Chrome)
  - PWA Shortcuts: Long-Press → "Scannen", "Produkte", "Bestand"
  - Offline-Shell-Caching (Network-first mit Cache-Fallback)
  - Apple Touch Icon + meta tags für iOS
- **Quick Consume auf Dashboard** — Ein-Tap Verbrauchen
  - 2×4 Grid der am meisten vorhandenen Produkte
  - Minus-Button → 1× vom ältesten Eintrag verbraucht → Toast → fertig
  - Kein Dialog, kein Bottom Sheet, kein Bestätigen
  - Spinner-Animation während des Verbrauchens

### Geändert
- Einkaufsliste von v0.9.0 nach v1.0.0+ verschoben
- Roadmap: Bring! Integration und Einkaufsliste in Future Ideas
- Dashboard komplett überarbeitet (Quick Consume Sektion)

## [0.8.0] — 2026-04-01

### Features
- **Barcode Scanner** — Kamera-basiertes Scannen via `html5-qrcode`
  - Scan-Seite (`/scan`) mit 5 Workflow-States
  - Backend-Proxy für Open Food Facts API (`/api/v1/barcode/{code}`)
  - Produkt erkannt → Name, Brand, Kategorien, Bild, Nutri-Score vorausgefüllt
  - Produkt existiert bereits → direkt Bestand hinzufügen (Quick-Add)
  - Nicht gefunden → manuelle Eingabe mit Barcode gespeichert
  - Manuelle Barcode-Eingabe als Fallback (kein Kamera-Zugang nötig)
  - Quick-Action "Barcode scannen" auf dem Dashboard

### Geändert
- Nginx CSP: `img-src` erlaubt Open Food Facts Bilder, `media-src blob:` für Kamera
- Nginx Permissions-Policy: `camera=(self)` für Barcode-Scanner
- Neue Dependency: `html5-qrcode@2.3.8` (Apache 2.0)

## [0.7.4] — 2026-04-01

### Bugfixes
- **Stock Create 500 Fix:** API Client bereinigt Payloads bei allen Stock-Operationen
  (add, consume, transfer) — undefined-Felder entfernt, Zahlen konvertiert
- Systematische Payload-Bereinigung in allen API-Calls

### Features
- **Ganzzahl-Mengen als Default:** Menge step=1 / min=1, Teilmengen (0.1er)
  in Settings aktivierbar via `allowFractions` Device-Setting
- **Gewichteter Preisdurchschnitt:** Backend-Endpoint `/api/v1/stock/avg-price/{id}`
  berechnet ⌀-Preis gewichtet nach Menge. Im Add-Stock-Formular angezeigt als
  "Preis — ⌀ X.XX €" mit Ein-Tap "⌀"-Button zur Übernahme
- Kein Auto-Fill von Durchschnittspreisen — User entscheidet bewusst

### Roadmap
- Future Ideas (v2.0+): Prospekt-Verlinkungen, Preisvergleich, Rezept-Verknüpfungen

## [0.7.3] — 2026-04-01

### Features
- **Settings-Seite** (`/settings`): Zentraler Ort für Theme, Sprache, Verwaltungslinks
  - Gear-Icon im Header ersetzt Info-Icon
- **i18n-System**: Deutsch (komplett) + Englisch (komplett), erweiterbar
  - Sprachauswahl in Settings, Browser-Sprache als Fallback
  - `$t('key', { param })` Helper mit Platzhaltern
- **Device Session**: Geräte-ID + Einstellungen persistent ohne Login
  - Vorbereitet für spätere Sync-API mit Auth

### Bugfixes
- **Scrollbar-Fix**: Horizontaler Scrollbar bei Kategorie-Chips versteckt
  (CSS `scrollbar-none` Utility implementiert)
- **OLED Theme**: Schrift jetzt weiß/hellgrau auf True Black
  (Surface-Skala korrigiert: niedrige Werte = hell für Text)

## [0.7.2] — 2026-04-01

### Features
- **Sortierung:** Produktliste sortierbar nach Name, Bestand (auf-/absteigend), Kategorie
- **Bestandsfilter:** Produkte filtern nach Status — Alle, Ausreichend, Knapp, Leer
- **Bulk-Aktionen:** Mehrfachauswahl-Modus mit "Alle auswählen" und "X× verbrauchen"
  - Verbraucht je 1 Stück vom ältesten Bestandseintrag pro ausgewähltem Produkt
- **Sort/Filter Panel:** Aufklappbares Panel neben der Suche
- **Ergebniszähler:** Zeigt Anzahl gefundener Produkte

### Sicherheit
- Security Audit v0.7.2 (siehe `docs/SECURITY_AUDIT_v0.7.2.md`)

## [0.7.1] — 2026-04-01

### Bugfixes
- **Product Create 500 Fix:** Frontend sendet jetzt bereinigte Daten
  (undefined category_id entfernt, min_stock_amount als Number konvertiert)
- **Backend:** create_product lädt Relationships nach Insert
  (verhindert Serialisierungsfehler in ProductResponse)
- **semantic-release:** `feat:` macht jetzt Patch statt Minor.
  Nur `feat(minor):` → Minor, `feat!:` → Major. Keine unerwarteten Versionssprünge mehr.

### Geändert
- Alle Versionen korrigiert auf v0.7.x-Basis
- Roadmap komplett auf v0.7.0 aktualisiert
- Changelog-Timeline in der App aktualisiert

## [0.7.0] — 2026-04-01

> Automatisch von semantic-release erstellt (enthält v0.6.1 Features)

## [0.6.1] — 2026-04-01

### Bugfixes
- **Theme-System Build-Fix:** Tailwind-Farben bleiben statisch (Build-kompatibel),
  Themes werden via injiziertem `<style>`-Tag zur Laufzeit angewendet
- Docker Frontend Build-Fehler behoben
- Alle Versionen auf v0.6.x-Basis korrigiert (semantic-release bumped to v0.6.0)

### Features (aus v0.5.1, v0.6.0)
- **Funktionierendes Theme-System:** 5 Presets + Custom Theme mit 5 Farben
- **Kategorie-Verwaltung:** Eigene Seite mit CRUD, Icon-Picker, Farbwahl
- **Bestandsverlauf:** Audit Log Seite, gruppiert nach Datum
- **GitHub Issue-Templates:** Feature Request + Bug Report

## [0.6.0] — 2026-04-01

> Automatisch von semantic-release erstellt

## [0.5.1] — 2026-04-01

### Features
- **Theme-System funktioniert!** Tailwind komplett auf CSS-Variablen umgestellt
  - 5 Preset-Themes: Classic, Friendly OLED, Ocean Blue, Forest Green, Danger Red
  - Custom Theme: Wähle aus 5 Primärfarben (Violett, Türkis, Orange, Pink, Gold)
  - Themes werden live angewendet, Auswahl im Browser gespeichert
- **Kategorie-Verwaltung** — Eigene Seite (`/categories`) mit:
  - Erstellen mit Icon-Picker und Farbwahl
  - Inline-Bearbeitung (Name, Icon, Farbe)
  - Löschen mit Bestätigung
- **Bestandsverlauf** — Audit-Log-Seite (`/log`) mit:
  - Chronologische Ansicht aller Stock-Operationen
  - Gruppiert nach Datum (Heute, Gestern, Datum)
  - Farbcodierte Aktionen (Hinzugefügt, Verbraucht, Entsorgt, Umgelagert)
- **Feature Requests** — GitHub Issue-Templates:
  - Feature Request Template mit strukturiertem Formular
  - Bug Report Template
  - Link in About-Seite zum direkten Erstellen

### Geändert
- Tailwind Config: Alle Farben über CSS Custom Properties (`var(--brand-*)`, `var(--surface-*)`)
- About-Seite: Links zu Kategorien, Bestandsverlauf, Feature Requests
- Roadmap auf v0.5.0-Basis aktualisiert

## [0.5.0] — 2026-04-01

> Automatisch von semantic-release erstellt (enthält v0.4.3 Features)

## [0.4.3] — 2026-04-01

### Features
- **6 Farbthemes:** Classic, Friendly OLED, Ocean Blue, Forest Green, Danger Red, Light Danger Red
  - Theme-Picker auf der About-Seite
  - Auswahl wird im Browser gespeichert
- **Inline-Changelog:** Scrollbare Timeline auf der About-Seite
  - Expandierbare Versionseinträge mit Highlights
  - Kein externer Link mehr nötig
- **Versionsbadge:** App-Version dezent unter dem Titel auf dem Dashboard
- **README Redesign:** Komplett überarbeitet mit Screenshots-Sektion,
  Vergleichstabelle Grocy vs StoreStash, Security-Sektion, Platzhalterbilder

### Geändert
- About-Seite: komplett überarbeitet (Theme-Picker, Timeline, schlankere Links)
- Header-Komponente: neues `showVersion` Prop

## [0.4.2] — 2026-03-31

### Features
- Standard-Lagerorte und -Kategorien beim ersten Start (Seed Data)
  - 6 Lagerorte: Kühlschrank, Gefrierschrank, Speisekammer, Keller, Vorratsschrank, Gewürzregal
  - 10 Kategorien: Obst & Gemüse, Milchprodukte, Fleisch & Fisch, Backwaren, etc.
  - Steuerbar via `SEED_DEFAULT_DATA=true/false` (Default: true)
  - Idempotent — überspringt Seed wenn Tabellen bereits Daten haben

### Bugfixes
- Bottom Sheets: Buttons verschwinden nicht mehr hinter der Bottom Navigation
  - Neue `.bottom-sheet` CSS-Klasse mit 80px Bottom-Padding
  - Alle 6 Bottom Sheets (Produkte, Lagerorte, Bestand, Detail) aktualisiert

## [0.4.1] — 2026-03-31

### Sicherheit
- H5: Referenz-ID Validierung bei Stock-Operationen — ungültige product_id/location_id
  geben jetzt HTTP 400 statt 500 Internal Server Error
- M5: max_length auf alle Textfelder (description: 5000, note: 2000, unit: 50 Zeichen)
- M5: Obere Grenzen für numerische Felder (amount, price: max 1.000.000)
- M5: best_before_days begrenzt auf 0–36500 (100 Jahre)
- N6: Docker Compose DEBUG-Default von `true` auf `false` geändert

### Hinzugefügt
- Pictogram-Logo-Varianten (transparent, black-bg, white-bg) in `/static/assets/`
- Security Audit v0.4.0 Dokument (`docs/SECURITY_AUDIT_v0.4.0.md`)
- Pictogram als Favicon (besser erkennbar in Browser-Tabs)

## [0.4.0] — 2026-03-31

### Features
- **Produktdetail-Seite** (`/products/[id]`): Produktinfo, Bestandsübersicht,
  Bestand hinzufügen, Verbrauchen, Bearbeiten, Löschen — alles auf einer Seite
- **Bestand hinzufügen**: Bottom Sheet mit Lagerort, Menge, MHD, Preis, Notiz
- **Produkt bearbeiten**: Inline-Edit für Name, Beschreibung, Einheit, Mindestbestand
- **Skeleton Loading**: Animierte Platzhalter statt Spinner auf allen Seiten
- **Offline-/Fehlerbanner**: Erkennt Netzwerkstatus, zeigt Retry-Button
- **Formular-Validierung**: Name-Validierung beim Produkt erstellen (min 2 Zeichen)
- **Verlinkte Navigation**: Dashboard-Stats und ablaufende Einträge sind klickbar

### Geändert
- Logo: Alle 3 Varianten (transparent, weiß, schwarz) in `/static/assets/`
- Logo: Theme-aware — helles Logo im Dark Mode, dunkles im Light Mode
- Dashboard: Produkte-Stat verlinkt zur Produktliste

### Bugfixes
- License Compliance: `greenlet` MIT+PSF-2.0 Dual-Lizenz in Allowlist
- semantic-release: `conventional-changelog-conventionalcommits` v7 → v6.1.0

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
