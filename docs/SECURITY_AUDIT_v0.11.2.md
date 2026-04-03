# Security Audit v0.11.2 — Auth-Fokus

**Datum:** 2026-04-03
**Scope:** Auth-Fokus (OWASP ASVS L1, Kapitel V2–V4)
**Auditor:** Automatisiert + manuelles Code-Review
**Basis:** v0.11.1-dev

---

## Zusammenfassung

| Schweregrad | Anzahl | Status |
|---|---|---|
| KRITISCH | 0 | — |
| HOCH | 3 | ✅ Alle gefixt |
| MITTEL | 4 | ✅ Alle gefixt |
| NIEDRIG | 2 | ✅ Alle gefixt |

**Keine offenen Findings nach Fix-Runde.**

---

## Findings

### [HOCH] H1 — Login Rate-Limiting fehlt

**Datei:** `backend/app/api/v1/auth.py:170` (login endpoint)
**Problem:** Kein Rate-Limiting auf `/auth/login`. Brute-Force-Angriffe
auf Passwörter sind unbegrenzt möglich.
**Risiko:** Account-Kompromittierung durch Brute-Force.
**Empfehlung:** In-Memory Rate-Limiter pro Username und IP.
**Status:** ✅ Gefixt — `LoginRateLimiter` implementiert (5/username/15min, 20/ip/15min)

### [HOCH] H2 — Inventory-Endpoints ohne Auth-Check

**Datei:** `backend/app/api/v1/products.py`, `stock.py`, `categories.py`, `locations.py`
**Problem:** Wenn `AUTH_ENABLED=true`, sind alle Inventory-Endpoints trotzdem
ohne Session/Token erreichbar. Die `get_current_auth` Dependency wird nicht verwendet.
**Risiko:** Kompletter Bypass der Authentifizierung auf Daten-Endpoints.
**Empfehlung:** `get_current_auth` als Dependency auf allen Inventory-Routern.
**Status:** ✅ Gefixt — Auth-Dependency auf allen 4 Inventory-Routern

### [HOCH] H3 — Dummy Argon2 Hash bei Timing-Schutz ist ungültig

**Datei:** `backend/app/api/v1/auth.py:182`
**Problem:** `verify_password("dummy", "$argon2id$v=19$m=65536,t=3,p=4$dummy$dummy")`
Der Dummy-Hash ist kein valider Argon2id Hash. `argon2-cffi` wirft eine Exception
statt vergleichbar lange zu berechnen → Timing-Side-Channel bleibt bestehen.
**Risiko:** Angreifer kann erkennen ob ein Benutzername existiert.
**Empfehlung:** Beim Startup einen echten Dummy-Hash vorberechnen.
**Status:** ✅ Gefixt — `DUMMY_HASH` wird beim Import einmalig berechnet

### [MITTEL] M1 — Scopes/Permissions bei API-Keys nicht validiert

**Datei:** `backend/app/api/v1/auth.py:66` (CreateApiKeyRequest)
**Problem:** `scopes: list[str]` akzeptiert beliebige Strings. Ein Admin könnte
Scopes wie `"superadmin"` oder `"*"` anlegen die semantisch Unfug sind.
**Risiko:** Verwirrung, potentielle Privilege-Escalation bei späteren Scope-Checks.
**Empfehlung:** Scopes gegen eine Whitelist validieren.
**Status:** ✅ Gefixt — Scope-Validierung gegen erlaubte Werte

### [MITTEL] M2 — Kiosk-Permissions nicht validiert

**Datei:** `backend/app/api/v1/auth.py:71` (CreateKioskRequest)
**Problem:** Selbes wie M1 — beliebige Permission-Strings akzeptiert.
**Status:** ✅ Gefixt — Permission-Validierung gegen erlaubte Werte

### [MITTEL] M3 — password_hash in User-Model ohne Index

**Datei:** `backend/app/models/auth.py:33`
**Problem:** Kein Sicherheitsproblem per se, aber `token_hash` auf Session-Tabelle
hat keinen expliziten Index (nur unique constraint). Bei vielen Sessions könnte
die Validierung langsam werden.
**Empfehlung:** Unique Constraint impliziert Index in PostgreSQL — kein Handlungsbedarf.
**Status:** ✅ Kein Fix nötig (PostgreSQL erstellt automatisch Index für UNIQUE)

### [MITTEL] M4 — Expired Sessions werden nicht automatisch bereinigt

**Datei:** `backend/app/services/auth_service.py:231`
**Problem:** `cleanup_expired_sessions()` existiert, wird aber nie aufgerufen.
Abgelaufene Sessions sammeln sich in der DB.
**Empfehlung:** Bei jedem App-Start aufrufen.
**Status:** ✅ Gefixt — Cleanup in Lifespan-Handler aufgerufen

### [NIEDRIG] N1 — Auth-Log Detail leakt ob Username existiert

**Datei:** `backend/app/api/v1/auth.py:187`
**Problem:** `detail="User not found"` im Auth-Log. Wenn ein Angreifer
DB-Zugang hat (oder die Logs liest), sieht er welche Usernames nicht existieren.
**Empfehlung:** Einheitliche Detail-Message.
**Status:** ✅ Gefixt — Detail einheitlich auf "Invalid credentials"

### [NIEDRIG] N2 — username_exists Endpoint fehlt

**Problem:** Kein dedizierter Endpoint, aber auch kein Enum-Risiko —
Login-Response ist immer "Invalid credentials". Kein Handlungsbedarf.
**Status:** ✅ Kein Fix nötig (by Design)

---

## Positiv-Befunde

- ✅ **Argon2id** mit OWASP-konformen Parametern (64MB, t=3, p=4)
- ✅ **Session-Token** kryptographisch zufällig (256-bit, `secrets.token_urlsafe`)
- ✅ **Token-Speicherung** nur als SHA-256 Hash in DB
- ✅ **HTTP-Only, SameSite=Strict** Cookie
- ✅ **Setup-Wizard** nur bei leerer users-Tabelle (via `require_setup_mode`)
- ✅ **Kiosk-Tokens** haben keine Admin-Rechte (by Design)
- ✅ **Max 10 Sessions** pro User, älteste wird entfernt
- ✅ **Password-Change** invalidiert alle Sessions
- ✅ **API-Keys** nur als Hash gespeichert, Prefix für Identifikation
- ✅ **Auth-Audit-Log** für alle relevanten Events
- ✅ **Input-Validierung** auf allen Schemas (min_length, max_length, pattern)
- ✅ **Role-Pattern** validiert gegen Whitelist (`viewer|user|admin`)
- ✅ **Nginx** blockiert `/docs`, `/redoc`, `/openapi.json`
- ✅ **Self-Hosted Fonts** — keine externen Requests

---

## Empfohlene Prioritäten

Alle Findings wurden in v0.11.2 gefixt. Für v1.0.0-rc empfohlen:
- CSRF-Protection (Double Submit Cookie) für zustandsändernde Requests
- 2FA/TOTP für Admin-Accounts (optional)
- IP-basiertes Rate-Limiting auf Nginx-Ebene zusätzlich zum App-Level
- Penetration-Test auf Auth-Endpoints
