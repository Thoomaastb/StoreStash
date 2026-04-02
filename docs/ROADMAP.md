# StoreStash — Versioning & Roadmap

## Versionsschema

StoreStash folgt [Semantic Versioning](https://semver.org/lang/de/):

| Commit-Prefix       | Ergebnis                    | Beispiel           |
|----------------------|-----------------------------|---------------------|
| `fix: ...`           | Patch (0.9.0 → 0.9.1)      | Bugfix, Hotfix      |
| `feat: ...`          | Patch (0.9.0 → 0.9.1)      | Neues Feature       |
| `feat(minor): ...`   | Minor (0.9.0 → 0.10.0)     | Großes Feature-Set  |
| `feat!: ...`         | Major (0.9.0 → 1.0.0)      | Breaking Change     |
| `chore: ...`         | Kein Release                | CI, Docs, Refactor  |

---

## Abgeschlossen

### v0.1.0 — Projekt-Skeleton ✅
- Projektstruktur, Docker Compose, Dockerfiles
- FastAPI + SvelteKit Grundgerüst, PostgreSQL-Anbindung

### v0.2.0 — Datenmodell & API ✅
- SQLAlchemy Models, REST API, Pydantic Schemas
- Stock-Operationen, Audit Log, Alembic Setup

### v0.3.x — CI/CD, Security, Logo ✅
- GitHub Actions (Build + Release mit semantic-release)
- Security Audit, Lizenzprüfung, D2-Diagramm
- StoreStash Logo + Pictogram-Varianten

### v0.4.x — Stabilität & UX ✅
- Produktdetail-Seite, Skeleton Loading, Offline-Banner
- Seed Data (6 Lagerorte, 10 Kategorien)
- Security Hardening (Referenz-ID Check, max_length, Debug-Default)

### v0.5.0–v0.7.0 — Themes, Kategorien, Audit Log ✅
- 5 Preset-Themes + Custom Theme (5 Primärfarben)
- Kategorie-Verwaltung (CRUD, Icon-Picker, Farbwahl)
- Bestandsverlauf, Inline-Changelog, README Redesign

### v0.7.1 — Bugfixes & Stabilisierung ✅
- Product Create 500 Fix
- semantic-release: feat → Patch (kontrollierte Versionen)

### v0.7.2 — Sortierung, Filter, Bulk-Aktionen ✅
- Sortierung (Name, Bestand, Kategorie), Bestandsfilter
- Bulk-Aktionen (Mehrfachauswahl + Verbrauchen)
- Security Audit v0.7.2

### v0.7.3 — Settings, i18n, Device Session ✅
- Settings-Seite mit Gear-Icon
- i18n (DE + EN), Device Session ohne Login
- OLED Theme Fix, Scrollbar-Fix

### v0.7.4 — Stock Fix, Ganzzahl-Mengen, Preisdurchschnitt ✅
- Payload-Bereinigung aller API-Calls
- Ganzzahl-Mengen Default, Teilmengen in Settings
- Gewichteter Preisdurchschnitt (⌀ Anzeige + Übernahme)

### v0.8.0 — Barcode Scanner ✅
- Kamera-basiertes Scannen via html5-qrcode
- Open Food Facts Backend-Proxy
- Quick-Add Workflow: Scan → erkennen → einlagern

### v0.9.0 — PWA & Quick Consume ✅ ← aktuell
- PWA installierbar (Manifest, Service Worker, Shortcuts)
- Quick Consume auf Dashboard (Ein-Tap Minus-Button)

---

## Geplant

### v0.10.0 — Authentifizierung & Distribution
- [ ] Lokale User-Verwaltung (Username/Passwort)
- [ ] Session Management, Multi-User Support
- [ ] API-Key-Authentifizierung (Maschine-zu-Maschine, z.B. Home Assistant)
- [ ] Scope-basierte Keys: read-only, read-write, admin
- [ ] EntraID (Azure AD) OAuth2 Integration
- [ ] GHCR Docker Images (Multi-Arch: amd64 + arm64)

### v0.11.0 — Production Readiness & HA-Integration
- [ ] Home Assistant REST-Sensor Integration (Doku + Beispiel-Config)
- [ ] Webhooks: StoreStash → HA bei Events (Bestand niedrig, MHD abgelaufen)
- [ ] Rate-Limiting per API-Key, IP-Whitelist pro Key
- [ ] Automated Tests (Backend + Frontend)
- [ ] Performance-Optimierung, Security Audit

### v1.0.0 — Erster stabiler Release 🎉
- [ ] Offizielle Dokumentation (MkDocs / Docusaurus)
- [ ] GitHub Release mit vollständigem Changelog
- [ ] Docker Hub / GHCR Image
- [ ] README mit echten Screenshots
- [ ] Contributing Guide finalisiert
- [ ] Code Hygiene (tsconfig Docker-Build Warning, etc.)
- [ ] CHANGELOG.md Merge-Konflikte bereinigen

---

## Future Ideas (v1.0.0+)

> Konkrete Features für nach dem stabilen Release — Community-Input willkommen!

- 🛒 **Einkaufsliste** — Automatisch basierend auf Mindestbestand, manuell ergänzbar
- 📲 **Bring! Integration** — Einkaufsliste direkt mit Bring! synchronisieren
- 🧠 **Prädiktive Einkaufslisten** — Verbrauchszyklen lernen, proaktiv auf Liste setzen
- 🍳 **Dynamische Rezeptvorschläge** — Gerichte priorisiert nach baldigem MHD
- 👥 **Echtzeitkollaboration** — Live-Sync beim Einkaufen für mehrere Personen
- 🧾 **OCR Kassenbon-Extraktion** — Bestandserfassung direkt vom Bon
- 📍 **Standortbasiertes Management** — Umlagerungshinweise, Doppelkauf-Vermeidung
- 💰 **Visuelle Kostenkontrolle** — Dashboard mit Budget pro Kategorie, Ausgaben-Trends
- 🦸 **Lebensmittelrettungs-Score** — "Du hast 47,30 € vor der Tonne gerettet"
- 🛒 **Prospekt-Verlinkungen** — Verknüpfungen zu Supermarkt-Prospekten (Marktguru, KaufDA)
- 📊 **Preisvergleich über Zeit** — Preisentwicklung pro Produkt als Chart
- 🔗 **Externe Verknüpfungen** — Rezepte, Händler, Lieferanten an Produkte verknüpfen
- 🔔 **Angebots-Alerts** — "Produkt X ist gerade im Angebot bei Y"
- 🔄 **Multi-Device Sync** — Einstellungen über Geräte synchronisieren
- 📸 **Produktbilder** — Bilder von Open Food Facts oder eigene Uploads

---

## Visionary (v3.0+ / Langfristforschung)

> Ambitionierte Ideen — können kommen, oder auch nicht. Dienen als Inspiration und Richtung.

- 🤖 **LLM-gestützte Bon-Extraktion** — Vision Models wandeln abfotografierte Kassenbons direkt in saubere JSON-Strukturen um, statt fehleranfälliger Standard-OCR
- 💎 **Open Core Geschäftsmodell** — Intelligente Bon-Extraktion als Premium-Feature. Nutzer hinterlegen eigene API-Schlüssel oder nutzen einen kostenpflichtigen Managed Service
- 📡 **Offline-First via CRDTs** — Conflict-Free Replicated Data Types für fehlerfreie Live-Synchronisation der Einkaufsliste, selbst bei Verbindungsabbruch im Supermarkt
- 🏢 **Native Mandantenfähigkeit** — Row-Level-Security in PostgreSQL 16 für hunderte isolierte Haushalte auf einer Instanz
- 🔌 **Plugin-Architektur** — Modulares System für Community-Scraper (à la Mealie), ohne den Kerncode zu berühren
- 📻 **MQTT Auto Discovery** — Leichtgewichtige Home-Assistant-Integration ohne manuellen Konfigurationsaufwand
- 🧪 **Dynamische MHD-Heuristik** — System lernt aus Nutzerverhalten, wann Produkte wirklich schlecht werden (nicht nur das gedruckte Datum)
- 📈 **Saisonale Einkaufsmatrix** — Historische Preisschwankungen analysieren und proaktiv zum strategischen Vorratsaufbau raten

---

## Release-Prozess (ab v1.0)

1. Feature-Freeze auf `main`
2. Branch `release/vX.Y.Z` erstellen
3. Changelog + Version-Bumps
4. Tag setzen → semantic-release erstellt GitHub Release
5. Docker Image bauen und pushen
