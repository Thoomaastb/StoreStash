# StoreStash — Authentication & Authorization Design

**Version:** v0.10.0 (lokal) + v0.11.0 (EntraID)
**Status:** Draft
**Autor:** Thomas Buß
**Datum:** 2026-04-02

---

## 1. Übersicht

StoreStash erhält ein mehrstufiges Auth-System mit drei Zugangsarten:

| Zugangsart | Zielgruppe | Auth-Methode | Version |
|---|---|---|---|
| **Lokaler User** | Haushaltsmitglieder | Username + Passwort | v0.10.0 |
| **Kiosk-Modus** | Küchen-Tablet, Shared Devices | Device-Token (QR) | v0.10.0 |
| **API-Key** | Home Assistant, Automationen | Bearer Token | v0.10.0 |
| **EntraID / OAuth2** | Unternehmen, Organisationen | PKCE Flow | v0.11.0+ |

### Design-Prinzipien

1. **Security First** — Argon2id, HTTP-Only Cookies, kein JWT im localStorage
2. **Zero-Trust by Default** — Alle Endpunkte geschützt, Kiosk explizit freigeschaltet
3. **Graceful Migration** — Bestehende Installationen ohne Auth laufen nach Update im Setup-Wizard
4. **Offline-Resilient** — Sessions funktionieren ohne externe Dienste

---

## 2. Setup-Wizard (Erster Start)

### Trigger

Der Wizard erscheint automatisch wenn:
- Die `users`-Tabelle leer ist (kein Admin existiert)
- Einmalig nach dem Update von v0.9.x auf v0.10.0

### Wizard-Schritte

```
Schritt 1: Willkommen
  → "StoreStash wird eingerichtet. Erstelle deinen Admin-Account."

Schritt 2: Admin-Account
  → Username (min. 3 Zeichen)
  → Passwort (min. 12 Zeichen, Stärke-Indikator)
  → Passwort bestätigen

Schritt 3: Haushalt konfigurieren
  → Haushaltsname (z.B. "Familie Buß")
  → Sprache (DE/EN)
  → Kiosk-Modus aktivieren? (Ja/Nein + Erklärung)

Schritt 4: Fertig
  → "Dein StoreStash ist bereit. Du bist als Admin angemeldet."
  → Weiterleitung zum Dashboard
```

### Sicherheit

- Wizard-Endpoint nur erreichbar wenn `users`-Tabelle leer
- Nach Erstellung des ersten Admins wird der Wizard-Endpoint permanent blockiert
- Kein API-Zugang möglich solange kein Admin existiert (503 Service Unavailable)

---

## 3. Lokale User

### Datenmodell

```sql
CREATE TABLE users (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username        VARCHAR(50) UNIQUE NOT NULL,
    display_name    VARCHAR(200),
    email           VARCHAR(300),
    password_hash   VARCHAR(500) NOT NULL,
    role            VARCHAR(20) NOT NULL DEFAULT 'user',
    is_active       BOOLEAN NOT NULL DEFAULT true,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    last_login_at   TIMESTAMPTZ
);
```

### Passwort-Hashing

- **Algorithmus:** Argon2id (OWASP empfohlen, NIST SP 800-63B)
- **Warum nicht bcrypt:** Argon2id ist speicher-hart (resistent gegen GPU/ASIC-Angriffe)
- **Parameter:** `memory_cost=65536 (64MB)`, `time_cost=3`, `parallelism=4`
- **Library:** `argon2-cffi` (BSD License)
- **Pepper:** Optionaler Server-Side-Pepper via `AUTH_PEPPER` Env-Variable

```python
from argon2 import PasswordHasher

ph = PasswordHasher(
    memory_cost=65536,
    time_cost=3,
    parallelism=4,
)

# Hash
password_hash = ph.hash(password + pepper)

# Verify
ph.verify(password_hash, password + pepper)
```

### Passwort-Richtlinien

- Minimum 12 Zeichen (NIST SP 800-63B empfiehlt min. 8, wir nehmen 12)
- Keine Komplexitätsregeln (NIST rät davon ab)
- Frontend zeigt Stärke-Indikator (zxcvbn-basiert)
- Breached-Password-Check gegen lokale Top-100k-Liste (kein externer API-Call)

### Rollen (RBAC)

| Rolle | Lesen | Schreiben | Verbrauchen | User verwalten | API-Keys | Settings |
|---|---|---|---|---|---|---|
| `viewer` | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `user` | ✅ | ✅ | ✅ | ❌ | ❌ | Eigene |
| `admin` | ✅ | ✅ | ✅ | ✅ | ✅ | Alle |

### User-Verwaltung (Admin)

- User erstellen (Username + temporäres Passwort)
- Rolle zuweisen / ändern
- User deaktivieren (Soft Delete, nicht löschen)
- Passwort zurücksetzen (generiert Reset-Token, gültig 1h)
- Kein offenes Signup — nur Admin kann User anlegen

---

## 4. Session Management

### Architektur

```
Browser                    Backend                    Database
  │                          │                          │
  ├─── POST /auth/login ────►│                          │
  │    (username + password)  ├─── verify password ─────►│
  │                          │◄── user record ──────────┤
  │                          ├─── create session ───────►│
  │◄── Set-Cookie ──────────┤    (sessions table)       │
  │    (httponly, secure,     │                          │
  │     samesite=strict)      │                          │
  │                          │                          │
  ├─── GET /api/v1/... ─────►│                          │
  │    (Cookie auto-sent)     ├─── validate session ────►│
  │                          │◄── session + user ───────┤
  │◄── 200 OK ──────────────┤                          │
```

### Session-Tabelle

```sql
CREATE TABLE sessions (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash      VARCHAR(500) NOT NULL UNIQUE,
    device_name     VARCHAR(200),
    ip_address      INET,
    user_agent      VARCHAR(500),
    expires_at      TIMESTAMPTZ NOT NULL,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    last_active_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### Token-Strategie

- **Kein JWT** — JWTs im localStorage sind XSS-anfällig und nicht revocable
- **Opaque Session Token** — 256-bit zufällig (`secrets.token_urlsafe(32)`)
- **Gespeichert:** SHA-256-Hash in der DB (Klartext nur im Cookie)
- **Cookie:** `storestash_session`, HTTP-Only, Secure, SameSite=Strict, Path=/

### Lebensdauer

| Einstellung | Wert | Konfigurierbar |
|---|---|---|
| Session-Dauer | 7 Tage | `SESSION_MAX_AGE_DAYS` |
| Idle-Timeout | 24 Stunden | `SESSION_IDLE_TIMEOUT_HOURS` |
| Max. Sessions pro User | 10 | `SESSION_MAX_PER_USER` |

### Session-Lifecycle

1. **Login** → Neues Token generieren, Hash in DB, Cookie setzen
2. **Jeder Request** → Cookie lesen, Hash berechnen, Session in DB suchen
3. **Idle** → `last_active_at` aktualisieren, bei Überschreitung invalidieren
4. **Logout** → Session aus DB löschen, Cookie entfernen
5. **Expired** → Cronjob/Startup: abgelaufene Sessions bereinigen
6. **Password Change** → Alle Sessions des Users invalidieren (außer aktueller)

### Rate-Limiting (Login)

- Max. 5 fehlgeschlagene Versuche pro Username in 15 Minuten
- Max. 20 fehlgeschlagene Versuche pro IP in 15 Minuten
- Bei Überschreitung: 429 Too Many Requests (kein Account-Lockout)
- Kein Timing-Side-Channel: immer `argon2.verify()` aufrufen, auch bei unbekanntem User

---

## 5. Kiosk-Modus

### Konzept

Für Geräte die ohne Login nutzbar sein sollen (Küchen-Tablet, Familien-iPad).
Ein Admin generiert einen **Device-Token** der auf dem Gerät gespeichert wird.

### Aktivierung

```
Admin öffnet Settings → "Kiosk-Geräte"
  → "Neues Gerät freischalten"
  → Gerätename eingeben (z.B. "Küchen-Tablet")
  → Berechtigungen wählen:
     ☑ Produkte ansehen
     ☑ Bestand verbrauchen (Quick Consume)
     ☑ Bestand hinzufügen
     ☐ Produkte erstellen/bearbeiten
     ☐ Einstellungen ändern
  → QR-Code wird generiert
  → Kiosk-Gerät scannt QR-Code
  → Gerät ist freigeschaltet
```

### Datenmodell

```sql
CREATE TABLE kiosk_devices (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name            VARCHAR(200) NOT NULL,
    token_hash      VARCHAR(500) NOT NULL UNIQUE,
    permissions     JSONB NOT NULL DEFAULT '["read", "consume"]',
    is_active       BOOLEAN NOT NULL DEFAULT true,
    created_by      UUID NOT NULL REFERENCES users(id),
    last_seen_at    TIMESTAMPTZ,
    ip_address      INET,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### Kiosk-Permissions

```json
{
  "permissions": ["read", "consume", "add_stock", "create_product", "edit", "scan"]
}
```

| Permission | Beschreibung |
|---|---|
| `read` | Produkte, Bestand, Kategorien, Lagerorte ansehen |
| `consume` | Quick Consume, Bestand verbrauchen |
| `add_stock` | Bestand hinzufügen |
| `scan` | Barcode Scanner nutzen |
| `create_product` | Produkte erstellen |
| `edit` | Produkte, Kategorien, Lagerorte bearbeiten |

### Token-Speicherung auf dem Gerät

- Token wird als langlebiger Cookie gespeichert (1 Jahr)
- **Zusätzlich** im `deviceSession` localStorage (Backup)
- Kein Passwort nötig — Token = Zugang
- Admin kann Token jederzeit widerrufen (Remote-Kill)

### Sicherheit

- Token ist 256-bit zufällig, in DB nur als SHA-256 Hash
- Kiosk-Token hat **niemals** Admin-Rechte
- Kiosk-Token kann keine User verwalten oder API-Keys erstellen
- IP-Binding optional (Token nur von einer IP nutzbar)
- Rate-Limiting: 100 Requests/Minute pro Kiosk-Device

---

## 6. API-Keys

### Zweck

Maschine-zu-Maschine-Authentifizierung für:
- Home Assistant
- Automations-Scripts
- Externe Tools

### Datenmodell

```sql
CREATE TABLE api_keys (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name            VARCHAR(200) NOT NULL,
    key_hash        VARCHAR(500) NOT NULL UNIQUE,
    key_prefix      VARCHAR(10) NOT NULL,  -- Erste 8 Zeichen für Identifikation
    scopes          JSONB NOT NULL DEFAULT '["read"]',
    ip_whitelist    INET[],  -- NULL = alle IPs erlaubt
    created_by      UUID NOT NULL REFERENCES users(id),
    is_active       BOOLEAN NOT NULL DEFAULT true,
    last_used_at    TIMESTAMPTZ,
    expires_at      TIMESTAMPTZ,  -- NULL = kein Ablauf
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

### Key-Format

```
ss_live_a3Bf9x2K...  (40 Zeichen)
│  │    │
│  │    └─ Zufälliger Teil (secrets.token_urlsafe(30))
│  └────── Umgebung (live / test)
└──────── Prefix (ss = StoreStash)
```

### Scopes

| Scope | Beschreibung | Beispiel-Endpoints |
|---|---|---|
| `read` | Alle GET-Requests | `/products`, `/stock`, `/categories` |
| `write` | POST/PATCH Requests | `/stock` (add), `/products` (create) |
| `consume` | Nur Verbrauchen | `/stock/consume` |
| `admin` | Alles inkl. User-Verwaltung | `/users`, `/api-keys` |

### Verwendung

```http
GET /api/v1/products
Authorization: Bearer ss_live_a3Bf9x2K...
```

### Sicherheit

- Key wird nur einmal angezeigt (bei Erstellung)
- In DB als SHA-256 Hash gespeichert
- `key_prefix` ermöglicht Identifikation ohne den vollen Key
- Optionales Ablaufdatum
- Optionale IP-Whitelist
- Rate-Limiting: 60 Requests/Minute pro API-Key (konfigurierbar)

---

## 7. EntraID / OAuth2 (v0.11.0+)

### Flow: Authorization Code + PKCE

```
Browser                    StoreStash Backend           Microsoft EntraID
  │                              │                              │
  ├─── GET /auth/entra/login ───►│                              │
  │                              ├─── Generate PKCE ───────────►│
  │◄── 302 Redirect ───────────┤    code_verifier + challenge  │
  │    (to Microsoft login)      │                              │
  │                              │                              │
  ├─── Login at Microsoft ──────────────────────────────────────►│
  │◄── 302 Redirect ──────────────────────────────────────────┤
  │    (back to /auth/entra/callback?code=...)                  │
  │                              │                              │
  ├─── GET /auth/entra/callback ►│                              │
  │                              ├─── Exchange code + verifier ─►│
  │                              │◄── access_token + id_token ──┤
  │                              ├─── Validate + map user ──────┤
  │                              ├─── Create session ───────────┤
  │◄── Set-Cookie ──────────────┤                              │
```

### Konfiguration

```env
ENTRA_CLIENT_ID=...
ENTRA_CLIENT_SECRET=...
ENTRA_TENANT_ID=...
ENTRA_REDIRECT_URI=https://storestash.example.com/auth/entra/callback
```

### User-Mapping

- Erster EntraID-Login erstellt automatisch einen lokalen User
- Rolle wird per EntraID-Gruppen-Mapping zugewiesen
- Admin kann Mapping konfigurieren:
  ```json
  {
    "group_map": {
      "StoreStash-Admins": "admin",
      "StoreStash-Users": "user",
      "default": "viewer"
    }
  }
  ```

---

## 8. Auth-Middleware

### Request-Pipeline

```
Request eingehend
    │
    ├─── /auth/* Endpoints ──────► Kein Auth nötig (Login, Callback)
    │
    ├─── /setup/* Endpoints ─────► Nur wenn keine User existieren
    │
    ├─── Cookie vorhanden? ──────► Session validieren → User laden
    │
    ├─── Authorization Header? ──► API-Key oder Kiosk-Token validieren
    │
    └─── Nichts? ────────────────► 401 Unauthorized
```

### FastAPI Dependency

```python
async def get_current_auth(
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> AuthContext:
    """
    Resolves authentication from Cookie or Authorization header.
    Returns AuthContext with user, role, permissions, and auth_type.
    """
    # 1. Check session cookie
    session_token = request.cookies.get("storestash_session")
    if session_token:
        return await validate_session(db, session_token)

    # 2. Check API key / Kiosk token
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header[7:]
        if token.startswith("ss_"):
            return await validate_api_key(db, token)
        else:
            return await validate_kiosk_token(db, token)

    raise HTTPException(401, "Authentication required")
```

### AuthContext

```python
@dataclass
class AuthContext:
    user_id: Optional[UUID]      # None für Kiosk
    username: Optional[str]
    role: str                    # 'viewer', 'user', 'admin'
    permissions: list[str]       # Granulare Permissions
    auth_type: str               # 'session', 'api_key', 'kiosk'
    device_name: Optional[str]   # Für Kiosk/API-Key Audit-Trail
```

---

## 9. Migration (v0.9.x → v0.10.0)

### Strategie

1. **Update durchführen** → Backend startet, erkennt leere `users`-Tabelle
2. **Setup-Wizard** erscheint automatisch
3. **Bestehende Daten** (Produkte, Bestand, etc.) bleiben vollständig erhalten
4. **Kein Datenverlust** — Auth wird additiv hinzugefügt
5. **Rollback möglich** — `AUTH_ENABLED=false` Env-Variable deaktiviert Auth komplett

### Env-Variablen (neu)

| Variable | Default | Beschreibung |
|---|---|---|
| `AUTH_ENABLED` | `true` | Auth ein-/ausschalten (für Migration) |
| `AUTH_PEPPER` | *(optional)* | Server-Side Pepper für Passwörter |
| `SESSION_MAX_AGE_DAYS` | `7` | Session-Lebensdauer |
| `SESSION_IDLE_TIMEOUT_HOURS` | `24` | Idle-Timeout |
| `KIOSK_ENABLED` | `false` | Kiosk-Modus erlauben |

---

## 10. Security Checklist

### Muss (v0.10.0)

- [ ] Argon2id mit OWASP-konformen Parametern
- [ ] HTTP-Only, Secure, SameSite=Strict Cookies
- [ ] CSRF-Token für alle zustandsändernden Requests
- [ ] Login Rate-Limiting (per Username + per IP)
- [ ] Kein Timing-Side-Channel bei Login
- [ ] Session-Revocation bei Passwort-Änderung
- [ ] API-Keys nur als SHA-256 Hash in DB
- [ ] Kiosk-Token ohne Admin-Rechte
- [ ] Setup-Wizard nur bei leerer users-Tabelle
- [ ] Audit-Log für Auth-Events (Login, Logout, Failed, Key Created)

### Sollte (v0.10.0)

- [ ] Breached-Password-Check (lokale Liste)
- [ ] Passwort-Stärke-Indikator im Frontend
- [ ] "Aktive Sessions" Ansicht für User
- [ ] "Dieses Gerät merken" Option (verlängerte Session)

### Kann (v0.11.0+)

- [ ] 2FA (TOTP) für Admin-Accounts
- [ ] WebAuthn/Passkeys als Alternative zu Passwörtern
- [ ] EntraID Gruppen-Mapping
- [ ] IP-basiertes Geo-Blocking

---

## 11. Offene Entscheidungen

| # | Frage | Optionen | Tendenz |
|---|---|---|---|
| 1 | CSRF-Strategie | Double Submit Cookie vs Synchronizer Token | Double Submit (einfacher bei SPA) |
| 2 | Session-Store | PostgreSQL vs Redis | PostgreSQL (kein extra Service) |
| 3 | Kiosk-QR-Code | Token direkt im QR vs URL mit Token | URL (Browser öffnet direkt) |
| 4 | Password Policy | Frontend-only vs Backend-validiert | Beides (Frontend Indikator + Backend Enforcement) |

---

## 12. Nicht-Ziele (explizit ausgeschlossen)

- **Kein JWT** als primäres Auth-Token (XSS-Risiko, nicht revocable)
- **Kein offenes Signup** (nur Admin erstellt User)
- **Kein Social Login** außer EntraID (kein Google, GitHub, etc. — Self-Hosted Fokus)
- **Kein E-Mail-Versand** (keine Passwort-Reset-Mails — Admin setzt zurück)
- **Keine 2FA in v0.10.0** (kommt optional in v0.11.0)
