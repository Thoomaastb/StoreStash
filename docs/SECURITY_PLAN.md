# StoreStash — Security Plan

**Status:** Living Document
**Autor:** Thomas Buß
**Letzte Aktualisierung:** 2026-04-02

---

## 1. Philosophie

Sicherheit ist kein Feature — es ist eine Eigenschaft des gesamten Systems.
StoreStash verfolgt einen **Security-by-Default** Ansatz:

- Kein Feature geht ohne Security-Review in Produktion
- Kritische Bausteine (Auth, API-Keys) bekommen ein dediziertes Audit
- Regelmäßige Audits verhindern schleichende Regression
- Findings werden nach Schweregrad priorisiert und zeitnah gefixt

---

## 2. Audit-Kadenz

### Regelwerk

| Trigger | Audit-Typ | Scope |
|---|---|---|
| **Jeder 2. Minor-Release** (v0.12, v0.14, v1.2, ...) | Standard-Audit | Neuer Code seit letztem Audit |
| **Nach Auth-Implementierung** (v0.10.1) | Fokus-Audit Auth | OWASP ASVS Kapitel 2–4, Session, API-Keys |
| **Vor jedem Major-Release** (v1.0.0-rc) | Voll-Audit | Gesamtes System, ASVS Level 2, SAST+DAST |
| **Sicherheitskritische Changes** (ad-hoc) | Fokus-Audit | Betroffene Komponente |
| **Dependency-Updates** (monatlich) | Dependency-Scan | `pip-audit`, `npm audit` |

### Geplante Audits

| Version | Typ | Schwerpunkt | Status |
|---|---|---|---|
| v0.4.0 | Standard | Erste API, Docker, Nginx | ✅ Abgeschlossen |
| v0.7.2 | Standard | Sort/Filter, Bulk-Aktionen | ✅ Abgeschlossen |
| v0.10.1 | **Fokus Auth** | ASVS L1, Auth, Sessions, API-Keys | 🔲 Geplant |
| v0.12.x | Standard | Undo, Soft-Delete, neue Endpoints | 🔲 Geplant |
| v1.0.0-rc | **Voll-Audit** | ASVS L2, SAST, DAST, API, Infra | 🔲 Geplant |
| v1.2.x | Standard | Post-Release Features | 🔲 Geplant |
| v1.4.x | Standard | Fortlaufend | 🔲 Geplant |

---

## 3. Audit-Typen im Detail

### 3.1 Standard-Audit (jeder 2. Minor)

**Dauer:** 1–2 Stunden
**Scope:** Neuer Code seit letztem Audit

Checkliste:
- [ ] Neue API-Endpoints: Input-Validierung, Auth-Check, Error-Handling
- [ ] Neue Datenbankfelder: Constraints, Injection-Risiko
- [ ] Frontend: Kein `{@html}` mit User-Input, kein `eval()`
- [ ] Dependencies: `pip-audit` + `npm audit`
- [ ] Nginx: CSP-Header noch korrekt nach Änderungen
- [ ] Docker: Non-root, keine neuen Ports exponiert

**Output:** `docs/SECURITY_AUDIT_vX.Y.Z.md`

---

### 3.2 Fokus-Audit Auth (v0.10.1)

**Dauer:** 4–6 Stunden
**Scope:** Gesamtes Auth-System

#### OWASP ASVS (angelehnt, relevante Kapitel)

**V2 — Authentication:**
- [ ] Passwörter mit Argon2id gehasht (korrekte Parameter)
- [ ] Kein Klartext-Passwort in Logs, Errors, Responses
- [ ] Kein Timing-Side-Channel bei Login
- [ ] Rate-Limiting auf Login-Endpoint (per Username + per IP)
- [ ] Breached-Password-Check implementiert
- [ ] Passwort-Mindestlänge enforced (Backend, nicht nur Frontend)

**V3 — Session Management:**
- [ ] Session-Token kryptographisch zufällig (≥256 Bit)
- [ ] Token nur als SHA-256 Hash in DB gespeichert
- [ ] HTTP-Only, Secure, SameSite=Strict Cookie
- [ ] Session-Invalidierung bei Passwort-Änderung
- [ ] Session-Timeout implementiert (idle + absolute)
- [ ] Max Sessions pro User begrenzt
- [ ] Logout löscht Session serverseitig

**V4 — Access Control:**
- [ ] Alle Endpoints prüfen Auth (kein Bypass)
- [ ] RBAC korrekt implementiert (viewer kann nicht schreiben)
- [ ] Kiosk-Token hat keine Admin-Rechte
- [ ] API-Key Scopes werden enforced
- [ ] Horizontale Privilege-Escalation nicht möglich
- [ ] Setup-Wizard nur bei leerer users-Tabelle erreichbar

**API-Key Sicherheit:**
- [ ] Keys nur als SHA-256 Hash in DB
- [ ] Key wird nur einmal angezeigt (bei Erstellung)
- [ ] Scopes korrekt implementiert
- [ ] IP-Whitelist funktioniert
- [ ] Deaktivierte Keys werden sofort abgelehnt

**Kiosk-Modus:**
- [ ] Token kryptographisch zufällig
- [ ] Permissions granular und enforced
- [ ] Remote-Kill funktioniert sofort
- [ ] Kein Zugang zu User-Verwaltung oder API-Key-Erstellung

**Output:** `docs/SECURITY_AUDIT_v0.10.1.md`

---

### 3.3 Voll-Audit (v1.0.0-rc)

**Dauer:** 8–12 Stunden
**Scope:** Gesamtes System

#### Phase 1: OWASP ASVS Level 2

Alle Kapitel aus dem Fokus-Audit plus:

**V1 — Architecture:**
- [ ] Klare Trennung Frontend / Backend / DB
- [ ] Secrets nicht im Code, nur via Env-Variablen
- [ ] Keine Debug-Endpoints in Produktion
- [ ] Error-Responses leaken keine internen Details

**V5 — Validation, Sanitization, Encoding:**
- [ ] Alle User-Inputs validiert (Pydantic Schemas)
- [ ] max_length auf allen Textfeldern
- [ ] SQL-Injection über ORM verhindert
- [ ] LIKE-Escape implementiert
- [ ] XSS: Kein unsicheres `{@html}` mit User-Input
- [ ] Path Traversal: Keine User-kontrollierten Dateipfade

**V7 — Cryptography:**
- [ ] Argon2id Parameter nach OWASP-Empfehlung
- [ ] Session-Tokens: `secrets.token_urlsafe(32)`
- [ ] API-Keys: `secrets.token_urlsafe(30)`
- [ ] Kein eigenes Crypto (keine custom Hash-Funktionen)
- [ ] SECRET_KEY Validierung auf Startup

**V8 — Data Protection:**
- [ ] Passwörter nie in Logs
- [ ] API-Keys nie in Responses (nur bei Erstellung)
- [ ] Kein sensitiver Daten-Leak in Error-Responses
- [ ] DB-Backup-Empfehlung dokumentiert

**V13 — API Security:**
- [ ] Alle Endpoints authentifiziert (außer /health, /auth/login)
- [ ] Rate-Limiting auf allen schreibenden Endpoints
- [ ] Request-Body-Größe limitiert (Nginx: 2MB)
- [ ] Content-Type Validation
- [ ] CORS nur explizite Origins
- [ ] Keine Mass-Assignment-Schwachstellen

**V14 — Configuration:**
- [ ] Debug-Modus default false
- [ ] Default-Passwörter dokumentiert (PostgreSQL)
- [ ] Nginx Security-Header vollständig
- [ ] Docker: Non-root, keine privileged Container
- [ ] Keine unnötigen Ports exponiert

#### Phase 2: SAST (Statische Codeanalyse)

**Backend (Python):**
```bash
# Bandit — Security Linter für Python
pip install bandit
bandit -r backend/app/ -f json -o docs/sast-bandit.json

# Safety — Dependency-Vulnerabilities
pip install safety
safety check -r backend/requirements.txt
```

**Frontend (TypeScript):**
```bash
# ESLint Security Plugin
npm install eslint-plugin-security --save-dev
npx eslint --ext .ts,.svelte src/ --rule '{"security/detect-object-injection": "warn"}'

# npm audit
npm audit --json > docs/sast-npm-audit.json
```

**Docker:**
```bash
# Hadolint — Dockerfile Linter
hadolint backend/Dockerfile
hadolint frontend/Dockerfile

# Trivy — Container Image Scan
trivy image storestash-backend:latest
trivy image storestash-frontend:latest
```

#### Phase 3: DAST (Dynamische Analyse)

**API-Fuzzing:**
```bash
# Gezielte Tests gegen laufende Instanz
# 1. Auth-Bypass: Alle Endpoints ohne Token aufrufen
# 2. Injection: SQL, NoSQL, Command Injection Payloads
# 3. Broken Auth: Abgelaufene Tokens, falsche Scopes
# 4. Rate-Limit: Burst-Tests auf Login und Stock-Endpoints
# 5. CSRF: Requests ohne CSRF-Token
# 6. Large Payloads: Body > 2MB, extrem lange Strings
```

**Manuelle Tests:**
- [ ] Horizontale Privilege-Escalation (User A greift auf User B's Daten zu)
- [ ] Vertikale Privilege-Escalation (User versucht Admin-Aktionen)
- [ ] Kiosk-Token mit manipulierten Permissions
- [ ] API-Key mit manipulierten Scopes
- [ ] Session-Fixation-Angriff
- [ ] CSRF auf alle zustandsändernden Endpoints

#### Phase 4: API-Audit & Härtung

**Audit-Checkliste:**
- [ ] Alle Endpoints dokumentiert (OpenAPI/Swagger)
- [ ] Keine undokumentierten Endpoints
- [ ] Konsistente Error-Responses (kein Stack-Trace-Leak)
- [ ] Pagination auf allen Listen-Endpoints (kein unbegrenztes SELECT)
- [ ] Keine N+1 Queries
- [ ] Response-Größe begrenzt

**Härtungs-Maßnahmen (falls nötig):**
- [ ] Request-Signing für API-Keys
- [ ] Response-Verschlüsselung für sensitive Daten
- [ ] API-Versioning Enforcement
- [ ] Deprecation-Header für alte Endpoints
- [ ] Audit-Log für alle Admin-Aktionen

#### Phase 5: Infrastruktur-Empfehlung

**Minimum (Self-Hosted):**
```
┌─────────────────────────┐
│  Reverse Proxy (Nginx)  │ ← TLS Termination, Rate-Limiting
│  ┌───────────────────┐  │
│  │   StoreStash App  │  │ ← Docker Compose
│  │  ┌─────┐ ┌─────┐ │  │
│  │  │Front│ │Back │ │  │
│  │  └─────┘ └─────┘ │  │
│  │      ┌─────┐     │  │
│  │      │ DB  │     │  │
│  │      └─────┘     │  │
│  └───────────────────┘  │
└─────────────────────────┘
```

- TLS zwingend (Let's Encrypt / Caddy / Traefik)
- Automatische DB-Backups (pg_dump Cronjob, mindestens täglich)
- Docker rootless mode empfohlen
- Firewall: nur Port 443 (HTTPS) offen
- Kein SSH-Zugang aus dem Internet
- Log-Rotation konfiguriert

**Empfohlen (Production):**
- Separater DB-Host oder managed PostgreSQL
- Reverse Proxy außerhalb des Docker-Netzwerks
- Monitoring: Uptime-Check (z.B. Uptime Kuma)
- Alerting: Disk-Space, DB-Connection, Error-Rate
- Backup-Retention: 30 Tage, off-site Kopie
- Update-Strategie: Watchtower oder manuelle Updates mit Backup

**Output:** `docs/SECURITY_AUDIT_v1.0.0-rc.md` + `docs/DEPLOYMENT_GUIDE.md`

---

## 4. Dependency-Management

### Monatlicher Scan

```bash
# Backend
cd backend
pip-audit -r requirements.txt
safety check -r requirements.txt

# Frontend
cd frontend
npm audit

# Docker Images
trivy image storestash-backend:latest --severity HIGH,CRITICAL
trivy image storestash-frontend:latest --severity HIGH,CRITICAL
```

### Renovate / Dependabot

Ab v1.0.0: GitHub Dependabot aktivieren für automatische PRs bei
Security-Updates. Konfiguration:

```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: pip
    directory: /backend
    schedule:
      interval: weekly
    open-pull-requests-limit: 5

  - package-ecosystem: npm
    directory: /frontend
    schedule:
      interval: weekly
    open-pull-requests-limit: 5

  - package-ecosystem: docker
    directory: /backend
    schedule:
      interval: monthly

  - package-ecosystem: docker
    directory: /frontend
    schedule:
      interval: monthly
```

---

## 5. Incident Response

### Bei Security-Finding in Produktion

1. **Severity bewerten** (Critical / High / Medium / Low)
2. **Critical/High:** Sofort-Patch innerhalb 24h, Hotfix-Release
3. **Medium:** Fix im nächsten Patch-Release (innerhalb 1 Woche)
4. **Low:** Fix im nächsten Minor-Release
5. **Kommunikation:** GitHub Security Advisory für Critical/High
6. **Post-Mortem:** Root-Cause-Analyse, wie wurde es übersehen?

### Responsible Disclosure

Ab v1.0.0: `SECURITY.md` im Repo-Root mit:
- E-Mail-Adresse für Security-Reports
- PGP-Key (optional)
- Erwartete Response-Zeit: 48h
- Disclosure-Policy: 90 Tage nach Fix

---

## 6. Audit-Report-Format

Jeder Audit-Report folgt dieser Struktur:

```markdown
# Security Audit vX.Y.Z

**Datum:** YYYY-MM-DD
**Scope:** [Standard | Auth-Fokus | Voll-Audit]
**Auditor:** [Name]

## Zusammenfassung
| Schweregrad | Anzahl | Status |
|---|---|---|

## Findings
### [KRITISCH|HOCH|MITTEL|NIEDRIG] — Titel
**Datei:** `path/to/file.py:line`
**Problem:** Beschreibung
**Risiko:** Auswirkung
**Empfehlung:** Fix
**Status:** ⚠️ Offen | ✅ Gefixt

## Positiv-Befunde
## Empfohlene Prioritäten
```

---

## 7. Security-Kultur

- **Jeder PR** mit API-Änderungen bekommt ein kurzes Security-Review
- **Neue Dependencies** werden vor Merge auf Lizenz und bekannte CVEs geprüft
- **Secrets** dürfen nie in Git landen (`.env` in `.gitignore`, CI/CD Secrets)
- **Principle of Least Privilege** bei allen neuen Features
- **Defense in Depth** — Validierung auf jeder Ebene (Frontend, Backend, DB)
