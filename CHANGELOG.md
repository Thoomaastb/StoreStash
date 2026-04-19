## [1.0.0](https://github.com/Thoomaastb/StoreStash/compare/v0.11.8...v1.0.0) (2026-04-19)


### ⚠ BREAKING CHANGES

* StoreStash v0.12.0 — first public release

### Features

* first public release ([7e96963](https://github.com/Thoomaastb/StoreStash/commit/7e96963dfd4344313501d61fae372110a6ad123b))
* StoreStash v0.12.0 — first public release ([bfcd9ad](https://github.com/Thoomaastb/StoreStash/commit/bfcd9adb9e6aff8b128e53c9f5199c8355d41335))

## [0.11.8](https://github.com/Thoomaastb/StoreStash/compare/v0.11.7...v0.11.8) (2026-04-19)


### Features

* v0.12.0 — favorites, charts, wider layout, GHCR, launch prep ([de945e6](https://github.com/Thoomaastb/StoreStash/commit/de945e664468bae29767d34f27b414361a393848))

## [0.11.7](https://github.com/Thoomaastb/StoreStash/compare/v0.11.6...v0.11.7) (2026-04-19)


### Bugfixes

* workflow fix ([66194a6](https://github.com/Thoomaastb/StoreStash/commit/66194a69c5df16150ce0516e33b98d440114a86d))

## [0.11.6](https://github.com/Thoomaastb/StoreStash/compare/v0.11.5...v0.11.6) (2026-04-19)


### Features

* v0.12.0 launch prep — GHCR, dependabot, entrypoint, community files, launch materials ([abb9fae](https://github.com/Thoomaastb/StoreStash/commit/abb9fae8d495f740f0ce32f9d3a23323b98cd606))

## [0.11.5](https://github.com/Thoomaastb/StoreStash/compare/v0.11.4...v0.11.5) (2026-04-19)


### Features

* favorites, SVG charts, wider layout, price fix (v0.12.0) ([b15940b](https://github.com/Thoomaastb/StoreStash/commit/b15940b621a04b317388c94d6ece466f2b6b1618))

# Changelog

Alle relevanten Änderungen an StoreStash werden hier dokumentiert.
Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/de/1.1.0/)
und dieses Projekt folgt [Semantic Versioning](https://semver.org/lang/de/).

> Ab v0.3.1 wird dieses Changelog automatisch durch
> [semantic-release](https://github.com/semantic-release/semantic-release) gepflegt.

## [0.12.0] — 2026-04-19

### 🎉 Erster öffentlicher Release

StoreStash wird unter AGPL-3.0 veröffentlicht. Die Funktionalität entspricht
v0.11.5, aber die Infrastruktur rund um das Repo ist releasereif gemacht
worden.

### Geändert
- **Versionen konsolidiert:** Backend, Frontend, Docs-Site und App-Header
  verwenden jetzt durchgängig dieselbe Version
- **`AUTH_ENABLED=false` als First-Run-Default** — Erststart ohne manuellen
  Setup-Wizard, Auth kann per `.env` aktiviert werden
- **Docker-Entrypoint:** Backend generiert SECRET_KEY automatisch, wenn leer
  (mit deutlicher Warnung im Log — empfohlen wird weiterhin explizite Setzung)

### Infrastruktur
- **Multi-Arch Docker-Images** auf GitHub Container Registry (`linux/amd64`
  und `linux/arm64`) — direkt nutzbar auf Raspberry Pi, Apple Silicon und
  Hetzner-ARM-Instanzen
- **`docker-compose.prod.yml`** — nutzt GHCR-Images statt lokalem Build
- **SECURITY.md** mit Responsible Disclosure Policy (mail@storestash.app)
- **CODE_OF_CONDUCT.md** (Contributor Covenant 2.1)
- **Dependabot** für pip, npm, GitHub Actions und Docker
- **Docs-Site** live unter `docs.storestash.de` (Cloudflare Pages)
- **CONTRIBUTING.md** ins Root verschoben, damit GitHub den Hinweis bei PRs
  automatisch anzeigt



### Geändert
- **Versions-Cleanup:** CHANGELOG, Roadmap, App-Header und alle Versionsreferenzen
  konsistent nachgezogen nachdem semantic-release v0.11.4 statt erwartetem v0.11.3
  veröffentlicht hat (`feat:` triggert Minor-Bump in unserer Convention)
- ChangelogTimeline-Komponente in der App aktualisiert
- Roadmap-Bezeichnungen vereinheitlicht

## [0.11.4] — 2026-04-03

### Features
- **Nerd Stats 📊** — Neue Statistik-Seite (`/stats`)
  - Subtiles Chart-Icon im Header (neben Einstellungen und Theme-Toggle)
  - Overview: Inventarwert, Gesamtmenge, Produkte, Einträge, Expiry-Status
  - Verschwendungsquote (consumed vs. spoiled)
  - Produkte nach Kategorie (Balkendiagramm mit Kategorie-Farben)
  - Lagerort-Auslastung (Balkendiagramm)
  - Top 10 meistverbrauchte Produkte
  - Backend-Endpoints: `/stats/overview`, `/by-category`, `/by-location`,
    `/top-consumed`, `/waste-ratio`, `/activity`
- **SVG-Flaggen** — Ersetzen Emoji-Flags die auf manchen Systemen als "DE"/"GB"
  statt 🇩🇪/🇬🇧 angezeigt wurden
  - Neue Flag-Komponente mit DE, GB, FR, ES, IT Flaggen
  - Plattformunabhängig, kein Emoji-Font benötigt

## [0.11.2] — 2026-04-03

### Sicherheit — Auth-Fokus Audit
> Siehe [SECURITY_AUDIT_v0.11.2.md](docs/SECURITY_AUDIT_v0.11.2.md) für den vollständigen Report.

- **[H1] Login Rate-Limiting** — 5 Versuche/Username/15min, 20/IP/15min (429 bei Überschreitung)
- **[H2] Auth auf allen Endpoints** — Inventory-Router (Products, Stock, Categories, Locations, Barcode)
  erfordern jetzt Authentifizierung wenn `AUTH_ENABLED=true`
- **[H3] Timing-Schutz** — Pre-computed DUMMY_HASH für konstante Antwortzeit bei unbekanntem User
- **[M1/M2] Scope-Validierung** — API-Key Scopes und Kiosk-Permissions gegen Whitelist geprüft
- **[M4] Session-Cleanup** — Abgelaufene Sessions werden beim App-Start automatisch bereinigt
- **[N1] Auth-Log** — Einheitliche Detail-Message "Invalid credentials" (kein Info-Leak)

### Ergebnis: 0 offene Findings (3× Hoch, 4× Mittel, 2× Niedrig — alle gefixt)

## [0.11.1] — 2026-04-03

### Bugfixes
- **BottomNav Fix:** Navigation fehlte nach Auth-Guard Einführung
  - `authEnabled` Default auf `false` geändert (statt `true`)
  - `showChrome` zeigt BottomNav sobald Auth-Check abgeschlossen
  - Fallback: App funktioniert normal wenn Backend nicht erreichbar
- **Roadmap:** Versionsnummern auf v0.11.0-Basis korrigiert

## [0.10.1] — 2026-04-03

### Features
- **Setup-Wizard UI** (`/setup`) — Erststart-Seite mit Admin-Account-Erstellung
  - Passwort-Stärke-Indikator, Bestätigung, Validierung
  - Auto-Login nach Setup
- **Login-Seite** (`/login`) — Username/Passwort mit Fehlermeldungen
- **Auth-Guard** — Root Layout prüft Auth-Status, redirected zu /setup oder /login
- **Logout** — Button in Settings, löscht Session serverseitig + Cookie
- **Loading-Screen** — Logo-Animation während Auth-Check

### Geändert
- **Fonts:** Variable Font Referenzen auf echte Dateinamen angepasst
  (`DMSans-VariableFont_opsz,wght.woff2`, etc.)
- **Layout:** BottomNav nur sichtbar wenn authentifiziert
- Login/Setup Seiten ohne BottomNav (eigenständiges Layout)

## [0.10.0] — 2026-04-03

### Features
- **Authentifizierung & Autorisierung** — Vollständiges Auth-System
  - Setup-Wizard beim ersten Start (Admin-Account anlegen)
  - Lokale User-Verwaltung (Argon2id Passwort-Hashing, OWASP-konform)
  - RBAC: viewer (nur lesen), user (lesen + schreiben), admin (alles)
  - HTTP-Only Cookie Sessions (kein JWT im localStorage)
  - API-Keys für Home Assistant (`ss_live_...`, SHA-256 gehasht, scope-basiert)
  - Kiosk-Modus (Device-Token per QR, granulare Permissions)
  - Auth-Event Audit-Log (Login, Logout, Failed, Key Created)
  - `AUTH_ENABLED=false` Notfallschalter für Migration
  - Setup-Wizard nur erreichbar wenn keine User existieren
  - Timing-Side-Channel-Schutz bei Login
  - Max 10 Sessions pro User, älteste wird automatisch gelöscht
- **Teilmengen-Toggle** — Switch in Settings "Teilmengen erlauben"

### Bugfixes
- **Alle Stock 500er behoben** — add, consume, transfer, expiring laden
  jetzt Product.category + Location Relationships vollständig
- **CSP Google Fonts** → entfernt, Fonts sind jetzt self-hosted
- **Service Worker** — Überspringt chrome-extension:// Schemas
- **Meta Tag** — `mobile-web-app-capable` ergänzt
- **Transfer Toast** — "kommt in v0.5" → "zukünftige Version"

### Geändert
- **Self-Hosted Fonts** (DSGVO-konform) — Google Fonts komplett entfernt
  - DM Sans, Outfit, JetBrains Mono als lokale woff2-Dateien
  - Kein externer Request, kein Cookie-Banner nötig
- **Nginx CSP** — Alle externen Font-Domains entfernt
- **Logos** — Transparente Varianten überall
- **Settings** — Große Flaggen mit leichter Schrift, Teilmengen-Toggle
- **Dependencies** — `argon2-cffi` ersetzt `passlib[bcrypt]`

## [0.9.1] — 2026-04-03

### Features
- **Demo-Modus** — `DEMO_MODE=true` befüllt die Datenbank mit realistischen Beispieldaten
  - 40 Produkte aus 10 Kategorien (Milch, Obst, Fleisch, Backwaren, Getränke, ...)
  - 42 Bestandseinträge über 6 Lagerorte mit Preisen und MHD
  - Audit-Log-Einträge für alle Demo-Bestände
  - Idempotent — überspringt wenn bereits Produkte existieren
  - Deaktivierbar mit `DEMO_MODE=false` (Default)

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

### Geändert
- Einkaufsliste nach v1.0.0+ verschoben
- Roadmap: Bring! Integration und Einkaufsliste in Future Ideas

## [0.8.0] — 2026-04-01

### Features
- **Barcode Scanner** — Kamera-basiertes Scannen via `html5-qrcode`
  - Scan-Seite (`/scan`) mit 5 Workflow-States
  - Backend-Proxy für Open Food Facts API (`/api/v1/barcode/{code}`)
  - Produkt erkannt → Name, Brand, Kategorien, Bild, Nutri-Score vorausgefüllt
  - Produkt existiert bereits → direkt Bestand hinzufügen (Quick-Add)
  - Nicht gefunden → manuelle Eingabe mit Barcode gespeichert
  - Quick-Action "Barcode scannen" auf dem Dashboard

### Geändert
- Nginx CSP: Open Food Facts Bilder + Kamera erlaubt
- Neue Dependency: `html5-qrcode@2.3.8` (Apache 2.0)

## [0.7.4] — 2026-04-01

### Bugfixes
- **Stock Create 500 Fix:** Payload-Bereinigung bei allen Stock-Operationen

### Features
- **Ganzzahl-Mengen als Default:** Teilmengen in Settings aktivierbar
- **Gewichteter Preisdurchschnitt:** ⌀-Anzeige + Ein-Tap Übernahme-Button

## [0.7.3] — 2026-04-01

### Features
- **Settings-Seite** (`/settings`): Theme, Sprache, Verwaltungslinks
- **i18n-System**: Deutsch + Englisch, erweiterbar
- **Device Session**: Geräte-ID + Einstellungen ohne Login

### Bugfixes
- OLED Theme: Schrift weiß/hellgrau auf True Black
- Scrollbar bei Kategorie-Chips versteckt

## [0.7.2] — 2026-04-01

### Features
- **Sortierung:** Name, Bestand (auf-/absteigend), Kategorie
- **Bestandsfilter:** Alle, Ausreichend, Knapp, Leer
- **Bulk-Aktionen:** Mehrfachauswahl + Batch-Verbrauchen

### Sicherheit
- Security Audit v0.7.2

## [0.7.1] — 2026-04-01

### Bugfixes
- Product Create 500 Fix (Payload-Bereinigung)
- semantic-release: `feat:` → Patch statt Minor

### Geändert
- Roadmap und Versionen auf v0.7.0-Basis bereinigt

## [0.7.0] — 2026-04-01

### Features
- 5 Preset-Themes + Custom Theme (5 Primärfarben)
- Kategorie-Verwaltung (CRUD, Icon-Picker, Farbwahl)
- Bestandsverlauf / Audit Log Seite
- Inline-Changelog Timeline, Versionsbadge
- GitHub Issue-Templates, README Redesign

## [0.4.x] — 2026-03-31

### Features
- Produktdetail-Seite mit Bestandsverwaltung
- Skeleton Loading, Offline-Banner, Formular-Validierung
- Seed Data (6 Lagerorte, 10 Kategorien)

### Sicherheit
- Security Audit v0.4.0
- Referenz-ID Validierung, max_length, Debug-Default

## [0.3.x] — 2026-03-31

### Features
- CI/CD mit semantic-release
- Security Audit & Fixes (CORS, Secret Key, CSP)
- Lizenzprüfung, D2-Architekturdiagramm
- StoreStash Logo + Pictogram-Varianten

## [0.2.0] — 2026-03-31

### Features
- REST API (Products, Categories, Locations, Stock)
- SQLAlchemy Models, Pydantic Schemas
- Stock-Operationen: Hinzufügen, Verbrauchen, Umlagern

## [0.1.0] — 2026-03-31

### Features
- Projektstruktur, Docker Compose
- FastAPI + SvelteKit Grundgerüst
- PostgreSQL-Anbindung
