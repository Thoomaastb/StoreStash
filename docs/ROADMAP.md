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
- Bulk-Aktionen, Security Audit v0.7.2

### v0.7.3 — Settings, i18n, Device Session ✅
- Settings-Seite, i18n (DE + EN), Device Session
- OLED Theme Fix, Scrollbar-Fix

### v0.7.4 — Stock Fix, Ganzzahl-Mengen, Preisdurchschnitt ✅
- Payload-Bereinigung aller API-Calls
- Ganzzahl-Mengen Default, gewichteter Preisdurchschnitt

### v0.8.0 — Barcode Scanner ✅
- Kamera-basiertes Scannen via html5-qrcode
- Open Food Facts Backend-Proxy
- Quick-Add Workflow: Scan → erkennen → einlagern

### v0.9.0 — PWA & Quick Consume ✅ ← aktuell
- PWA installierbar (Manifest, Service Worker, Shortcuts)
- Quick Consume auf Dashboard (Ein-Tap Minus-Button)

---

## Geplant

### v0.10.0 — Authentifizierung & Autorisierung ✅
> Siehe [AUTH_DESIGN.md](AUTH_DESIGN.md) für das vollständige Design-Dokument.

- [x] Setup-Wizard beim ersten Start (Admin-Account anlegen)
- [x] Lokale User-Verwaltung (Argon2id, RBAC: viewer/user/admin)
- [x] HTTP-Only Cookie Sessions (kein JWT im localStorage)
- [x] Kiosk-Modus (Device-Token, granulare Permissions)
- [x] API-Keys für Home Assistant (SHA-256 gehasht, scope-basiert)
- [x] Auth-Event Audit-Log
- [x] `AUTH_ENABLED=false` Notfallschalter für Migration
- [x] Self-Hosted Fonts (DSGVO-konform, keine externen Requests)
- [x] Alle Stock 500er behoben
- [ ] GHCR Docker Images (Multi-Arch: amd64 + arm64)

### v0.11.0 — Auth Frontend ✅
> Automatisch von semantic-release erstellt (enthält v0.10.x Features)

- [x] Setup-Wizard UI (`/setup`)
- [x] Login-Seite (`/login`)
- [x] Auth-Guard im Root Layout
- [x] Logout-Button in Settings

### v0.11.1 — BottomNav Fix ✅
- [x] BottomNav fehlte nach Auth-Guard Einführung (Timing-Bug)
- [x] Auth-Guard Fallback: zeigt App normal wenn Backend nicht erreichbar
- [x] Roadmap auf v0.11.0-Basis korrigiert

### v0.11.2 — Security Audit: Auth-Fokus 🔒 ✅
> Siehe [SECURITY_AUDIT_v0.11.2.md](SECURITY_AUDIT_v0.11.2.md)

- [x] OWASP ASVS Level 1 (Kapitel V2–V4: Auth, Sessions, Access Control)
- [x] Login Rate-Limiting (5/username/15min, 20/ip/15min)
- [x] Auth-Dependency auf allen Inventory-Endpoints
- [x] Timing-Schutz mit pre-computed DUMMY_HASH
- [x] Scope/Permission-Validierung gegen Whitelist
- [x] Session-Cleanup bei Startup
- [x] 0 offene Findings

### v0.11.4 — Nerd Stats 🤓 ✅
- [x] Subtiles 📊 Icon im Header (neben ⚙️ und 🌙)
- [x] Stats-Seite (`/stats`) mit Kennzahlen und Charts
- [x] Gesamtwert des Inventars (Σ Preis × Menge)
- [x] Produkte nach Kategorie (Balkendiagramm mit Farben)
- [x] Lagerort-Auslastung (Balkendiagramm)
- [x] Top 10 meistverbrauchte Produkte
- [x] Verschwendungsquote (entsorgt vs. verbraucht)
- [x] SVG-Flaggen (plattformunabhängig)

### v0.11.5 — Versions-Cleanup ✅
- [x] CHANGELOG, Roadmap und alle Versionsreferenzen synchronisiert
- [x] App-Header zeigt aktuelle Version
- [x] ChangelogTimeline-Komponente aktualisiert

### v0.12.0 — Public Release 🎉 ✅ ← aktuell
- [x] Versionen konsolidiert (Backend, Frontend, Docs-Site, App-Header)
- [x] Multi-Arch Docker-Images auf GHCR (amd64 + arm64)
- [x] `docker-compose.prod.yml` mit fertigen Images
- [x] SECURITY.md mit Responsible Disclosure Policy
- [x] CODE_OF_CONDUCT.md (Contributor Covenant 2.1)
- [x] Dependabot konfiguriert
- [x] Docs-Site live (docs.storestash.de)
- [x] Docker-Entrypoint mit SECRET_KEY Auto-Gen
- [x] `AUTH_ENABLED=false` als First-Run-Default

### v0.13.0 — Schnellaktionen & Wiederkehrende Produkte
- [ ] Favoriten-Produkte (markierbar, eigener Bereich)
- [ ] "Zuletzt gekauft" und "Häufig gekauft" Listen
- [ ] 1-Tap Re-Add (letzten Einkauf wiederholen)
- [ ] Standard-Menge pro Produkt (Quick-Add übernimmt Default)
- [ ] Standard-Lagerort pro Produkt (kein Auswählen mehr nötig)
- [ ] Standard-Haltbarkeit pro Produktgruppe/Kategorie
- [ ] Ziel: Erfassung in 2–3 Taps statt 6–8

### v0.14.0 — Undo & Sicherheitsnetz
- [ ] Undo-Toast: letzte Aktion 5 Sekunden rückgängig machbar
- [ ] Soft-Delete für Produkte und Kategorien
- [ ] Papierkorb-Ansicht (Wiederherstellung innerhalb von 30 Tagen)
- [ ] Wiederherstellung versehentlich verbrauchter Einträge
- [ ] Konfliktarme Bulk-Undo-Logik

### v0.14.1 — Security Audit: Standard 🔒
- [ ] Neue Endpoints seit v0.11.2 prüfen
- [ ] Soft-Delete: kein Daten-Leak durch gelöschte Einträge
- [ ] Dependency-Scan (pip-audit, npm audit)

### v0.15.0 — Produktzusammenführung & Alias-Logik
- [ ] Produkt-Merge (zwei Produkte zu einem zusammenführen)
- [ ] Alias-Mapping (Banane = Bananen = Bio Banane)
- [ ] Dubletten-Vorschläge (Levenshtein-Distance auf Produktnamen)
- [ ] Canonical Product + Varianten
- [ ] Barcode-Konflikt-Warnung (selber Barcode, anderes Produkt)

### v1.0.0 — Erster stabiler Release 🎉
> Alle Features die StoreStash "erwachsen" machen.

**Security (v1.0.0-rc):** 🔒
- [ ] OWASP ASVS Level 2 Voll-Audit
- [ ] SAST: Bandit (Python), ESLint Security (TypeScript), Hadolint, Trivy
- [ ] DAST: API-Fuzzing, Auth-Bypass-Tests, CSRF-Verifizierung
- [ ] API-Audit & Härtung
- [ ] Infrastruktur-Empfehlung (TLS, Backups, Monitoring)
- [ ] `SECURITY.md` mit Responsible Disclosure Policy
- [ ] Dependabot aktivieren

**Kern-Features:**
- [ ] Geöffnet/Angebrochen-Status (opened_at, after_opening_days, Priorisierung)
- [ ] MHD-Priorisierung ("Heute verbrauchen", "Diese Woche", "Bald kritisch")
- [ ] Verbrauchsprognose Stufe 1 (Reichweite, Nachkaufintervall, "wird bald knapp")
- [ ] In-App Benachrichtigungen (täglicher/wöchentlicher Digest)
- [ ] Intelligentes Dashboard ("5 Produkte bald kritisch", "3 fast leer")
- [ ] Onboarding-Flow ("Lege deinen Haushalt in 3 Minuten an")
- [ ] CSV Import/Export

**Qualität & Distribution:**
- [ ] Offizielle Dokumentation (MkDocs / Docusaurus)
- [ ] Automated Tests (Backend + Frontend)
- [ ] Docker Hub / GHCR Images
- [ ] README mit echten Screenshots
- [ ] Contributing Guide finalisiert
- [ ] Code Hygiene (tsconfig Warning, CHANGELOG Cleanup)
- [ ] Security Audit v1.0

---

## Post v1.0 — Feature Releases

### v1.x — Erweiterungen
- [ ] EntraID (Azure AD) OAuth2 Integration (PKCE Flow)
- [ ] Home Assistant REST-Sensor Integration + Webhooks
- [ ] PWA Push Notifications (Web Push API)
- [ ] Grocy-Import (strategisches Marketing-Feature)
- [ ] Intelligente Dubletten-Vorschläge (Fuzzy Matching)
- [ ] Papierkorb + Bulk-Undo erweitert
- [ ] Verbrauchsprognose Stufe 2 (gleitender Durchschnitt, Saisonalität)
- [ ] Rate-Limiting per API-Key, IP-Whitelist pro Key

---

## Future Ideas (v2.0+)

> Konkrete Features für die Zukunft — Community-Input willkommen!

- 🛒 **Einkaufsliste** — Automatisch basierend auf Mindestbestand, manuell ergänzbar
- 📲 **Bring! Integration** — Einkaufsliste direkt mit Bring! synchronisieren
- 🧠 **Prädiktive Einkaufslisten** — Verbrauchszyklen lernen, proaktiv auf Liste setzen
- 🍳 **Dynamische Rezeptvorschläge** — Gerichte priorisiert nach baldigem MHD
- 👥 **Echtzeitkollaboration** — Live-Sync beim Einkaufen für mehrere Personen
- 🧾 **OCR Kassenbon-Extraktion** — Bestandserfassung direkt vom Bon
- 📍 **Standortbasiertes Management** — Umlagerungshinweise, Doppelkauf-Vermeidung
- 💰 **Visuelle Kostenkontrolle** — Budget-Dashboard pro Kategorie, Ausgaben-Trends
- 🦸 **Lebensmittelrettungs-Score** — "Du hast 47,30 € vor der Tonne gerettet"
- 📊 **Preisvergleich über Zeit** — Preisentwicklung pro Produkt als Chart
- 🔗 **Externe Verknüpfungen** — Rezepte, Händler, Lieferanten
- 🔔 **Angebots-Alerts** — "Produkt X ist im Angebot bei Y"
- 📸 **Produktbilder** — Open Food Facts oder eigene Uploads
- 🔄 **Multi-Device Sync** — Einstellungen über Geräte synchronisieren
- 📦 **Verpackungsgrößen** — Kaufeinheiten, Preis pro 100g
- 🗑️ **Abfallanalyse / Waste Intelligence** — Entsorgungs-Tracking und Optimierung

---

## Visionary (v3.0+ / Langfristforschung)

> Ambitionierte Ideen — können kommen, oder auch nicht.

- 🤖 **LLM-gestützte Bon-Extraktion** — Vision Models → saubere JSON-Strukturen
- 💎 **Open Core Geschäftsmodell** — Premium Bon-Service oder eigene API-Keys
- 📡 **Offline-First via CRDTs** — Konfliktfreie Echtzeit-Sync auch ohne Verbindung
- 🏢 **Native Mandantenfähigkeit** — PostgreSQL Row-Level-Security (Low Priority)
- 🔌 **Plugin-Architektur** — Community Scraper à la Mealie (Low Priority)
- 📻 **MQTT Auto Discovery** — Zero-Config Home-Assistant-Anbindung
- 🧪 **Dynamische MHD-Heuristik** — Lernt echte Haltbarkeit aus Nutzerverhalten
- 📈 **Saisonale Einkaufsmatrix** — Historische Preiszyklen → strategischer Vorratsaufbau

---

## Release-Prozess (ab v1.0)

1. Feature-Freeze auf `main`
2. Branch `release/vX.Y.Z` erstellen
3. Changelog + Version-Bumps
4. Tag setzen → semantic-release erstellt GitHub Release
5. Docker Image bauen und pushen
