# StoreStash — Security Audit v0.3.2

**Datum:** 2026-03-31
**Auditor:** Automatisiert (Claude)
**Scope:** Backend, Frontend, Docker, Nginx, CI/CD

---

## Zusammenfassung

| Schweregrad | Anzahl | Status          |
|-------------|--------|-----------------|
| KRITISCH    | 2      | ✅ Gefixt       |
| HOCH        | 3      | ✅ Gefixt       |
| MITTEL      | 3      | ✅ Gefixt       |
| NIEDRIG     | 3      | ℹ️ Dokumentiert |

---

## KRITISCH

### K1 — CORS Wildcard in Produktion
**Datei:** `backend/app/core/config.py:27`
**Problem:** CORS default enthielt `*` — erlaubt jeder Domain API-Zugriff.
**Risiko:** Jede Website kann API-Requests im Namen des Nutzers senden.
**Fix:** Wildcard entfernt, nur `http://localhost:3000` als Default.
In Produktion über `.env` CORS_ORIGINS explizit setzen.

### K2 — Hardcoded Default Secret Key
**Datei:** `backend/app/core/config.py:23`
**Problem:** `secret_key` hatte einen statischen Default-Wert.
**Risiko:** Session/Token-Fälschung bei unverändertem Default.
**Fix:** Startup-Check: App startet nicht mehr ohne gesetzte SECRET_KEY
Umgebungsvariable (kein Default-Fallback in Produktion).

---

## HOCH

### H1 — SQL LIKE-Injection in Produktsuche
**Datei:** `backend/app/services/inventory.py:125`
**Problem:** `ilike(f"%{search}%")` — Sonderzeichen `%` und `_` in der
Sucheingabe werden nicht escaped. Ein Angreifer kann mit `%` oder `_`
das LIKE-Pattern manipulieren.
**Risiko:** Informationsleck durch manipulierte Suchmuster.
**Fix:** Search-Input wird vor dem LIKE-Query escaped (`%` → `\%`, `_` → `\_`).

### H2 — Swagger UI in Produktion erreichbar
**Datei:** `docker/nginx.conf:57`, `backend/app/main.py:31`
**Problem:** `/docs` und `/openapi.json` sind uneingeschränkt über Nginx erreichbar.
**Risiko:** API-Schema offengelegt, erleichtert gezielte Angriffe.
**Fix:** Docs-Endpunkte nur im Debug-Modus aktiviert. Nginx-Block für
`/docs` und `/openapi.json` entfernt (nur intern erreichbar).

### H3 — Unsichere Update-Logik mit **kwargs
**Datei:** `backend/app/services/inventory.py:90`
**Problem:** `setattr(category, key, value)` mit unkontrollierten kwargs.
Theoretisch könnten interne Felder überschrieben werden, wenn Pydantic
Schemas erweitert werden ohne die Service-Schicht anzupassen.
**Risiko:** Mass Assignment — unbeabsichtigte Feldänderungen.
**Fix:** Update-Funktionen akzeptieren jetzt nur explizite Felder via
`model_dump(exclude_unset=True)` mit allowlist im Service Layer.

---

## MITTEL

### M1 — Keine Request-Body-Size-Limits
**Datei:** `docker/nginx.conf`
**Problem:** Kein `client_max_body_size` gesetzt (Nginx default: 1MB).
**Risiko:** Kein explizites Limit dokumentiert, bei späterem File-Upload relevant.
**Fix:** `client_max_body_size 2m;` explizit gesetzt.

### M2 — Fehlende Content-Security-Policy
**Datei:** `docker/nginx.conf:36-39`
**Problem:** CSP-Header fehlt in den Security-Headern.
**Risiko:** XSS-Angriffe werden nicht durch den Browser blockiert.
**Fix:** CSP-Header hinzugefügt.

### M3 — Postgres Default-Passwort
**Datei:** `docker-compose.yml:11`
**Problem:** Default-Passwort `changeme` wenn `.env` nicht gesetzt.
**Risiko:** Bei vergessener Konfiguration ist die DB mit bekanntem Passwort erreichbar.
**Fix:** Hinweis in docker-compose.yml und .env.example verstärkt.
DB-Container nur im Docker-Netzwerk erreichbar (kein Port-Mapping) — mitigiert.

---

## NIEDRIG

### N1 — Server-Version-Leak
`/health` gibt die App-Version zurück. In Produktion könnte das einem
Angreifer helfen, bekannte Schwachstellen gezielt auszunutzen.
**Empfehlung:** Version nur im Debug-Modus ausgeben.

### N2 — Keine Rate-Limits auf Stock-Operationen
`/api/v1/stock/consume` und `/stock/transfer` haben keine eigene
Rate-Limitierung jenseits des globalen Nginx-Limits.
**Empfehlung:** Für v0.8.0 (Auth) per-User Rate-Limits einbauen.

### N3 — Kein HTTPS erzwungen
Nginx lauscht nur auf Port 80. In Produktion sollte HTTPS über einen
vorgelagerten Reverse Proxy (Traefik, Caddy) terminiert werden.
**Empfehlung:** Dokumentation für Produktions-Deployment mit HTTPS ergänzen.

---

## Nicht betroffen

- **SQL Injection:** SQLAlchemy ORM mit parameterisierten Queries — sicher.
- **XSS im Frontend:** SvelteKit escaped HTML-Output standardmäßig.
  `{@html}` wird nur für SVG-Icons in BottomNav verwendet (statisch, kein User-Input).
- **CSRF:** Kein Session-basiertes Auth in v0.3 — kein CSRF-Risiko.
- **Directory Traversal:** Keine File-Upload/Download-Endpunkte vorhanden.
- **Docker-Sicherheit:** Container laufen als non-root User.
  DB-Port nicht nach außen gemappt. Rootless Docker kompatibel.
