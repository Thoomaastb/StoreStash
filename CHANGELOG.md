## [0.9.2](https://github.com/Thoomaastb/StoreStash/compare/v0.9.1...v0.9.2) (2026-04-03)


### Bugfixes

* resolve all 500 errors, transparent logos, settings improvements (v0.9.2) ([6cfe5c5](https://github.com/Thoomaastb/StoreStash/commit/6cfe5c5e3ac83eac233869079f133940b98b2aca))

# Changelog

Alle relevanten Änderungen an StoreStash werden hier dokumentiert.
Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/de/1.1.0/)
und dieses Projekt folgt [Semantic Versioning](https://semver.org/lang/de/).

> Ab v0.3.1 wird dieses Changelog automatisch durch
> [semantic-release](https://github.com/semantic-release/semantic-release) gepflegt.

## [0.9.2] — 2026-04-03

### Bugfixes
- **Consume 500 Fix:** Alle Stock-Operationen (add, consume, transfer) laden
  jetzt Product.category und Location Relationships — keine 500er mehr
- **Expiring 500 Fix:** get_stock_entries lädt verschachtelte Relationships
- **CSP:** Google Fonts in connect-src erlaubt (kein Fetch-Block mehr)
- **Service Worker:** Überspringt chrome-extension:// und Nicht-HTTP-Schemas
- **Meta Tag:** `mobile-web-app-capable` ergänzt (deprecated Warning behoben)
- **Transfer Toast:** "kommt in v0.5" → "zukünftige Version"

### Geändert
- **Logos:** Überall transparente Varianten statt Hintergrund-Versionen
  (Header, About, Apple Touch Icon)
- **Settings Sprache:** Große Flaggen (🇩🇪 🇬🇧) mit leichter Schrift darunter
- **Teilmengen-Toggle:** Neuer Switch in Settings "Teilmengen erlauben"
  (steuert step/min bei Mengenfeldern via Device Session)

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
