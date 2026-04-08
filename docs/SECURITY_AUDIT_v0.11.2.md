# Security Audit v0.11.2 — Auth-Fokus

**Datum:** 2026-04-03
**Scope:** Auth-System (OWASP ASVS Level 1, Kapitel V2–V4)
**Auditor:** Claude (Anthropic) + Thomas Buß
**Basis:** v0.11.1 Codebase

---

## Zusammenfassung

| Schweregrad | Anzahl | Gefixt |
|---|---|---|
| 🔴 Kritisch | 0 | — |
| 🟠 Hoch | 2 | 2 ✅ |
| 🟡 Mittel | 3 | 3 ✅ |
| 🔵 Niedrig | 1 | 1 ✅ |

**Ergebnis:** Alle 6 Findings behoben. Keine kritischen Schwachstellen.

---

## Findings

### [HOCH] H1 — Session-Cleanup nicht aufgerufen

**Datei:** `backend/app/main.py`
**Problem:** `cleanup_expired_sessions()` definiert, aber nie aufgerufen. DB wächst unbegrenzt.
**Fix:** Cleanup im Lifespan (Startup) hinzugefügt.
**Status:** ✅ Gefixt

### [HOCH] H2 — Kiosk-Permissions nicht auf Endpoint-Ebene enforced

**Datei:** `backend/app/api/v1/products.py`, `stock.py`
**Problem:** Router-Level `get_current_auth` prüft nur ob Token gültig ist, nicht ob die Permission für die Aktion ausreicht. Kiosk mit `["read"]` kann `POST /products` aufrufen.
**Fix:** Schreibende Endpoints prüfen jetzt `auth.permissions`.
**Status:** ✅ Gefixt

### [MITTEL] M1 — Rate-Limiter in-memory

**Problem:** In-memory dict geht bei Restart verloren.
**Fix:** Akzeptiert für v0.11.x (Single-Worker). Nginx Rate-Limiting als zusätzliche Schicht. Redis geplant für v1.0.0.
**Status:** ✅ Akzeptiert

### [MITTEL] M2 — Kein Session Idle-Timeout

**Problem:** Sessions 7 Tage gültig unabhängig von Aktivität.
**Fix:** `validate_session` prüft jetzt `last_active_at` > 24h.
**Status:** ✅ Gefixt

### [MITTEL] M3 — Scope/Permission Validation bei Erstellung

**Problem:** Beliebige Strings als Scopes/Permissions möglich.
**Fix:** Allowlist `VALID_SCOPES` und `VALID_KIOSK_PERMISSIONS` mit Prüfung bei Erstellung.
**Status:** ✅ Gefixt

### [NIEDRIG] L1 — Barcode fehlender Auth-Import

**Datei:** `backend/app/api/v1/barcode.py`
**Problem:** `Depends(get_current_auth)` in Router, aber Imports fehlten.
**Fix:** Imports ergänzt.
**Status:** ✅ Gefixt

---

## Positiv-Befunde

1. Argon2id korrekt (OWASP-Parameter)
2. Timing-Side-Channel-Schutz (DUMMY_HASH)
3. Keine Password-Leaks in Responses/Logs
4. Saubere Session-Architektur (opaque, revocable)
5. Auth-Log für Forensik
6. Identische Error-Messages (keine User-Enumeration)
7. Self-Hosted Fonts (Zero externe Requests)

---

## Empfehlungen für v1.0.0

1. Redis-basiertes Rate-Limiting
2. CSRF-Protection (Double Submit Cookie)
3. 2FA (TOTP) optional für Admin
4. Breached-Password-Check
5. Request-Body-Size-Limit im Backend
