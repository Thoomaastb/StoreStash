# StoreStash — Versioning & Roadmap

## Versionsschema

StoreStash folgt [Semantic Versioning](https://semver.org/lang/de/):

| Commit-Prefix       | Ergebnis                    | Beispiel           |
|----------------------|-----------------------------|---------------------|
| `fix: ...`           | Patch (0.7.0 → 0.7.1)      | Bugfix, Hotfix      |
| `feat: ...`          | Patch (0.7.0 → 0.7.1)      | Neues Feature       |
| `feat(minor): ...`   | Minor (0.7.0 → 0.8.0)      | Großes Feature-Set  |
| `feat!: ...`         | Major (0.7.0 → 1.0.0)      | Breaking Change     |
| `chore: ...`         | Kein Release                | CI, Docs, Refactor  |

---

## Abgeschlossen

### v0.1.0 — Projekt-Skeleton ✅
- Projektstruktur, Docker Compose, Dockerfiles
- FastAPI + SvelteKit Grundgerüst
- PostgreSQL-Anbindung

### v0.2.0 — Datenmodell & API ✅
- SQLAlchemy Models, REST API, Pydantic Schemas
- Stock-Operationen, Audit Log, Alembic Setup

### v0.3.x — CI/CD, Security, Logo ✅
- GitHub Actions (Build + Release mit semantic-release)
- Security Audit (CORS, Secret Key, LIKE-Injection, CSP)
- Lizenzprüfung, D2-Diagramm
- StoreStash Logo + Pictogram-Varianten

### v0.4.x — Stabilität & UX ✅
- Produktdetail-Seite mit Bestandsverwaltung
- Skeleton Loading, Offline-Banner, Formular-Validierung
- Seed Data (Standard-Lagerorte & Kategorien)
- Bottom Sheet Padding-Fix, Security Hardening

### v0.5.0–v0.7.0 — Themes, Kategorien, Audit Log ✅
- 5 Preset-Themes + Custom Theme (5 Primärfarben)
- Kategorie-Verwaltung (CRUD, Icon-Picker, Farbwahl)
- Bestandsverlauf / Audit Log Seite
- Inline-Changelog Timeline, Versionsbadge
- GitHub Issue-Templates, README Redesign

### v0.7.1 — Bugfixes & Stabilisierung ✅ ← aktuell
- Product Create 500 Fix (Frontend Payload-Bereinigung)
- semantic-release: feat → Patch (kontrollierte Versionssprünge)
- Roadmap und Versionen bereinigt

---

## Geplant

### v0.7.4 — Stock Fix, Ganzzahl-Mengen, Preisdurchschnitt ✅ ← aktuell
- [x] Stock Create 500 Fix (Payload-Bereinigung alle API-Calls)
- [x] Ganzzahl-Mengen Default, Teilmengen in Settings aktivierbar
- [x] Gewichteter Preisdurchschnitt (⌀ Anzeige + Übernahme-Button)

### v0.7.3 — Settings, i18n, Device Session ✅
- [x] Settings-Seite (Gear-Icon → /settings)
- [x] i18n-System (DE + EN, erweiterbar durch Community)
- [x] Device Session (Geräte-ID + Einstellungen ohne Login)
- [x] OLED Theme Fix (Schrift kontrastreich)
- [x] Scrollbar-Fix (Chips horizontal)

### v0.7.2 — Sortierung, Filter, Bulk-Aktionen ✅
- [x] Sortierung (Name, Bestand, Kategorie) auf Produktliste
- [x] Bestandsfilter (Alle, Ausreichend, Knapp, Leer)
- [x] Bulk-Aktionen (Mehrfachauswahl + Verbrauchen)
- [x] Security Audit v0.7.2

### v0.8.0 — Barcode Scanner ✅ ← aktuell
- [x] `html5-qrcode` Library für Kamera-basiertes Scannen
- [x] Backend-Proxy für Open Food Facts API (`/api/v1/barcode/{code}`)
- [x] Scan → OFF API → Name, Kategorie vorausfüllen → User bestätigt
- [x] Fallback: Barcode nicht gefunden → manuelle Eingabe, Code gespeichert
- [x] Quick-Add: Scan → Produkt existiert? → direkt Bestand hinzufügen

### v0.9.0 — PWA & Quick Consume ✅ ← aktuell
- [x] PWA: installierbar, Fullscreen, App-Icon, Manifest
- [x] PWA Shortcuts: Long-Press Quick Actions ("Scannen", "Produkte", "Bestand")
- [x] Dashboard: "Quick Consume" mit Ein-Tap Minus-Button
- [x] Quick Consume: Tap → 1× verbraucht → Toast → fertig (kein Dialog)

### v0.10.0-beta — Authentifizierung & Distribution
- [ ] Lokale User-Verwaltung (Username/Passwort)
- [ ] Session Management, Multi-User Support
- [ ] API-Key-Authentifizierung (Maschine-zu-Maschine, z.B. Home Assistant)
- [ ] Scope-basierte Keys: read-only, read-write, admin
- [ ] EntraID (Azure AD) OAuth2 Integration
- [ ] GHCR Docker Images (Multi-Arch: amd64 + arm64)

### v0.11.0-beta — Production Readiness & HA-Integration
- [ ] Home Assistant REST-Sensor Integration (Doku + Beispiel-Config)
- [ ] Webhooks: StoreStash → HA bei Events (Bestand niedrig, MHD abgelaufen)
- [ ] Rate-Limiting per API-Key, IP-Whitelist pro Key
- [ ] Automated Tests (Backend + Frontend)
- [ ] Performance-Optimierung
- [ ] Security Audit

### v1.0.0 — Erster stabiler Release 🎉
- [ ] Offizielle Dokumentation (MkDocs / Docusaurus)
- [ ] GitHub Release mit vollständigem Changelog
- [ ] Docker Hub / GHCR Image
- [ ] README mit echten Screenshots
- [ ] Contributing Guide finalisiert
- [ ] Code Hygiene (tsconfig Docker-Build Warning, etc.)

---

## Future Ideas (v1.0.0+)

> Ideen für die Zukunft — kein fester Zeitplan, Community-Input willkommen!

- 🛒 **Einkaufsliste** — Automatisch basierend auf Mindestbestand, manuell ergänzbar
- 📲 **Bring! Integration** — Einkaufsliste direkt mit Bring! synchronisieren
- 🛒 **Prospekt-Verlinkungen** — Verknüpfungen zu Supermarkt-Prospekten (Marktguru, KaufDA)
- 📊 **Preisvergleich über Zeit** — Preisentwicklung pro Produkt als Chart
- 🔗 **Externe Verknüpfungen** — Rezepte, Händler, Lieferanten an Produkte verknüpfen
- 🔔 **Angebots-Alerts** — "Produkt X ist gerade im Angebot bei Y"
- 🔄 **Multi-Device Sync** — Einstellungen über Geräte synchronisieren (via Auth)
- 📸 **Produktbilder** — Bilder von Open Food Facts oder eigene Uploads

---

## Release-Prozess (ab v1.0)

1. Feature-Freeze auf `main`
2. Branch `release/vX.Y.Z` erstellen
3. Changelog + Version-Bumps
4. Tag setzen → semantic-release erstellt GitHub Release
5. Docker Image bauen und pushen
