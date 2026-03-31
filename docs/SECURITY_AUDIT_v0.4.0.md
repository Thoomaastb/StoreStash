# StoreStash — Security Audit v0.4.0

**Datum:** 2026-03-31
**Auditor:** Automatisiert (Claude)
**Scope:** Backend, Frontend, Docker, Nginx, CI/CD
**Basis:** Vergleich mit Audit v0.3.2 — alle vorherigen Fixes verifiziert

---

## Zusammenfassung

| Schweregrad | Anzahl | Status            |
|-------------|--------|-------------------|
| KRITISCH    | 0      | —                 |
| HOCH        | 2      | ⚠️ Offen (v0.5+) |
| MITTEL      | 3      | ⚠️ Zu beachten    |
| NIEDRIG     | 3      | ℹ️ Dokumentiert   |
| BEHOBEN     | 8      | ✅ Aus v0.3.2     |

**Gesamtbewertung:** Deutlich verbessert gegenüber v0.3.2. Keine kritischen
Findings. Die offenen hohen Findings sind architekturbedingt und werden
planmäßig in v0.8.0 (Authentifizierung) adressiert.

---

## Status der v0.3.2 Findings

| ID | Finding                    | Status    |
|----|----------------------------|-----------|
| K1 | CORS Wildcard              | ✅ Gefixt |
| K2 | Hardcoded Secret Key       | ✅ Gefixt |
| H1 | SQL LIKE-Injection         | ✅ Gefixt |
| H2 | Swagger UI in Produktion   | ✅ Gefixt |
| H3 | Unsichere **kwargs Updates | ✅ Mitigiert (Pydantic exclude_unset) |
| M1 | Kein Body-Size-Limit       | ✅ Gefixt |
| M2 | Fehlende CSP               | ✅ Gefixt |
| M3 | Postgres Default-Passwort  | ✅ Dokumentiert |

---

## Neue Findings v0.4.0

### HOCH

#### H4 — Keine Authentifizierung / Autorisierung
**Scope:** Gesamte API
**Problem:** Alle API-Endpunkte sind ohne Authentifizierung erreichbar.
Jeder im Netzwerk kann Produkte löschen, Bestände manipulieren, und
alle Daten lesen.
**Risiko:** Unbefugter Zugriff auf alle Inventardaten und Operationen.
**Mitigierung aktuell:** App ist nur im lokalen Docker-Netzwerk erreichbar
(kein öffentlicher Zugang). Nginx Rate-Limiting begrenzt Anfragen.
**Plan:** v0.8.0 — Authentifizierung (lokale User + EntraID)
**Empfehlung bis dahin:** Kein Zugang aus dem öffentlichen Internet.
Ggf. VPN oder IP-Whitelist in Nginx.

#### H5 — Keine Validierung von Referenz-IDs bei Stock-Operationen
**Datei:** `backend/app/services/inventory.py:222`
**Problem:** `add_stock()` nimmt `product_id` und `location_id` entgegen,
prüft aber nicht, ob diese IDs tatsächlich existieren. Bei ungültiger
UUID entsteht ein Foreign-Key-Fehler in PostgreSQL, der als 500 Internal
Server Error an den Client geht statt als sauberer 400/404.
**Risiko:** Unerwartete 500er-Fehler, schlechte Fehlermeldungen.
**Empfehlung:** Existenz-Check vor INSERT, oder DB-Fehler abfangen und
in HTTP 400/404 übersetzen.

### MITTEL

#### M4 — `confirm()` für Löschoperationen statt Custom Dialog
**Datei:** `frontend/src/routes/products/[id]/+page.svelte:143`
**Problem:** `confirm()` nutzt den nativen Browser-Dialog, der auf
manchen mobilen Browsern (WebView, PWA) nicht zuverlässig funktioniert
und nicht zur App-Ästhetik passt.
**Risiko:** Nutzer könnte versehentlich löschen auf Geräten wo der
Dialog nicht angezeigt wird.
**Empfehlung:** Custom Confirmation-Dialog als Bottom Sheet.

#### M5 — Keine Input-Sanitization für Textfelder
**Datei:** `backend/app/schemas/inventory.py`
**Problem:** `description`, `note`, und andere Textfelder haben keine
maximale Länge. Ein Angreifer könnte extrem lange Strings senden
(mehrere MB), was die Datenbank belastet.
**Risiko:** Denial of Service über große Payloads.
**Mitigierung:** Nginx `client_max_body_size 2m` begrenzt den
Request-Body global. Empfohlen: zusätzlich `max_length` auf
Pydantic-Schema-Ebene (z.B. 5000 Zeichen für descriptions).

#### M6 — Fehlende CSRF-Protection bei zustandsändernden Operationen
**Scope:** POST/PATCH/DELETE Endpunkte
**Problem:** Kein CSRF-Token-Mechanismus implementiert. Da aktuell
keine Session-basierte Auth existiert, ist dies kein aktives Risiko.
**Plan:** Wird relevant mit v0.8.0 (Authentifizierung). Dann CSRF-Token
oder SameSite-Cookie-Policy implementieren.

### NIEDRIG

#### N4 — `window.location.href` statt SvelteKit Navigation
**Datei:** `frontend/src/routes/products/[id]/+page.svelte:147`
**Problem:** Nach Produktlöschung wird `window.location.href = '/products'`
verwendet statt SvelteKit's `goto()`. Das erzeugt einen vollständigen
Page-Reload statt einer clientseitigen Navigation.
**Risiko:** Kein Sicherheitsrisiko, nur UX-Mangel.

#### N5 — Keine Rate-Limitierung für Schreiboperationen
**Scope:** POST/PATCH/DELETE Endpunkte
**Problem:** Nginx rate-limited alle `/api/*` Anfragen gleich (30r/s).
Schreiboperationen (Produkt löschen, Bestand manipulieren) sollten
strenger limitiert werden als Leseoperationen.
**Empfehlung:** Separates Nginx Rate-Limit für POST/PATCH/DELETE
(z.B. 5r/s) zusätzlich zum globalen Limit.

#### N6 — Debug-Modus als Default in docker-compose.yml
**Datei:** `docker-compose.yml:35`
**Problem:** `DEBUG: ${DEBUG:-true}` setzt Debug als Default. In
Produktion muss der Operator aktiv `DEBUG=false` setzen.
**Risiko:** Swagger UI, detaillierte Fehlermeldungen und SQL-Echo
in Produktion sichtbar, wenn `.env` nicht korrekt konfiguriert.
**Empfehlung:** Default auf `false` ändern, Debug explizit aktivieren.

---

## Positiv-Befunde

- **CORS:** Nur explizite Origins, keine Wildcards ✅
- **Secret Key:** Startup-Validierung, kein Default in Prod ✅
- **SQL Injection:** SQLAlchemy ORM + LIKE-Escape ✅
- **XSS:** Svelte escaped standardmäßig, `{@html}` nur für statische Icons ✅
- **Swagger:** Nur im Debug-Modus ✅
- **Docker:** Non-root User, DB-Port nicht exponiert ✅
- **Nginx:** CSP, Permissions-Policy, Rate-Limiting ✅
- **Input-Validierung:** Pydantic-Schemas mit Field-Constraints ✅
- **Fehlerbehandlung:** ConnectionBanner mit Retry, kein Stacktrace-Leak ✅
- **CI/CD:** License-Check für alle Dependencies ✅

---

## Empfohlene Prioritäten

1. **v0.4.1** — H5 (Referenz-ID Validierung), M5 (max_length auf Textfelder),
   N6 (Debug-Default auf false)
2. **v0.5.0** — M4 (Custom Confirmation Dialog), N4 (SvelteKit goto)
3. **v0.8.0** — H4 (Auth), M6 (CSRF), N5 (Write Rate-Limits)
