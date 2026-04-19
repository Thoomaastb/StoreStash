# StoreStash Launch — Übergabe für Fortsetzungs-Chat

**Ausgangslage:** StoreStash v0.12.0-dev soll als erster öffentlicher Release
unter AGPL-3.0 publiziert werden. Ziel: Qualitäts-Launch (alle drei Ziele —
live gehen, Nutzer gewinnen, Contributors anziehen) mit voller Politur
inkl. Docker Images und Docs-Site. Community-Kanäle: r/selfhosted,
Awesome-Selfhosted PR, AlternativeTo.

**Kontakt-E-Mail für Security/Launch:** `mail@storestash.app`

**Repo-Owner:** `Thoomaastb` — Repo-Name `StoreStash`

---

## ✅ Bereits erledigt (in diesem Repo-Stand enthalten)

### Versions-Konsolidierung auf `0.12.0`
Alle Stellen wurden von inkonsistenten Werten (0.11.5 / 0.12.0-dev) auf
einheitlich `0.12.0` gezogen:

- `frontend/package.json`
- `backend/app/core/config.py` (app_version)
- `docs-site/static/version.json` (+ neues Datum 2026-04-19 + Label)
- `frontend/src/routes/about/+page.svelte`
- `frontend/src/lib/components/ui/ChangelogTimeline.svelte` (neuer
  v0.12.0-Eintrag an erster Position)
- `docs-site/docs/developer/roadmap.md`
- `docs-site/docs/intro.md`
- `README.md`-Badge ist jetzt **dynamisch** via GitHub-API
  (`shields.io/github/v/release`)

### CHANGELOG.md
Neuer Eintrag `[0.12.0] — 2026-04-19` ergänzt, dokumentiert ehrlich als
"Erster öffentlicher Release" mit den Infrastruktur-Änderungen (keine
Feature-Behauptungen).

### docs/ROADMAP.md
- v0.12.0 als "aktuell" markiert und mit abgeschlossenen Aufgaben aufgelistet
- **Bugfix in der Roadmap:** v0.13.0 war vorher zweimal vergeben
  (Schnellaktionen UND Undo). Undo wurde auf v0.14.0 verschoben,
  Security Audit auf v0.14.1, Produkt-Merge auf v0.15.0.

---

## 🚧 Noch zu tun (bitte im nächsten Chat erledigen)

### 1. `SECURITY.md` im Root
Responsible Disclosure Policy, Kontakt `mail@storestash.app`, Supported
Versions (nur `latest` / `v0.12.x`), Response-Time (72h Acknowledge, 30
Tage Fix). Hall of Fame ankündigen. PGP-Key optional mit Platzhalter.

### 2. `CODE_OF_CONDUCT.md` im Root
Contributor Covenant 2.1, copy-paste, Kontakt `mail@storestash.app`.

### 3. `CONTRIBUTING.md` ins Root
Inhalt von `docs/CONTRIBUTING.md` ins Root kopieren. Alte Datei als
Redirect-Stub behalten oder entfernen. GitHub zeigt den
Contributing-Hinweis nur an, wenn die Datei im Root oder in `.github/`
liegt.

### 4. `.github/dependabot.yml`
Ecosystems:
- `pip` (backend/) — weekly
- `npm` (frontend/ und docs-site/) — weekly
- `github-actions` (.github/workflows/) — weekly
- `docker` (backend/Dockerfile, frontend/Dockerfile, docker-compose.yml) — weekly

Alle auf montags, 09:00 Europe/Berlin. `open-pull-requests-limit: 5` pro
Ecosystem. Commit-Prefix `chore(deps):` damit semantic-release sie
ignoriert.

### 5. Docker-Entrypoint für SECRET_KEY Auto-Gen

**Wichtig:** Die `config.py` hat bereits eine `validate_production_settings()`
Funktion, die bei `debug=true` einen Key auto-generiert, bei `debug=false`
aber hart crasht. Das ist sicher, aber schlecht für First-Run-UX.

**Lösung:** `docker/backend-entrypoint.sh` erstellen, der vor dem Uvicorn-Start
SECRET_KEY prüft und bei leerem Wert einen generiert + ins Log schreibt mit
deutlicher Warnung, dass Sessions beim Neustart verloren gehen, falls der Key
nicht explizit gesetzt wird. Backend-Dockerfile-CMD auf Entrypoint umstellen.

Code-Skizze:
```bash
#!/bin/sh
set -e
if [ -z "$SECRET_KEY" ]; then
  export SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
  echo "⚠️  SECRET_KEY auto-generated. Set it in .env for session persistence!" >&2
fi
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
```

Außerdem: `validate_production_settings()` so anpassen, dass sie nicht mehr
per `sys.exit(1)` crasht, sondern die Warnung bringt (der Entrypoint kümmert
sich). **ODER** das Entrypoint-Approach wählen und `validate_production_settings()`
unverändert lassen, weil der Key dann immer gesetzt ist, bevor Uvicorn startet.
Zweite Variante ist sauberer.

### 6. `.env.example` entschärfen
Aktuell: `AUTH_ENABLED=true` ist der Default. Das führt beim Erststart zum
Setup-Wizard, was für Leute, die "nur mal ausprobieren" wollen, eine Hürde ist.

Ändern auf:
```env
# Auth — disable for initial testing, enable when going multi-user
AUTH_ENABLED=false
```

Mit Kommentar, dass Auth über den Setup-Wizard aktiviert wird, sobald der User
mehrere Geräte oder Haushaltsmitglieder hat. README "Quick Start" entsprechend
anpassen.

### 7. Erweiterte `.github/workflows/release.yml` mit GHCR

Nach dem bestehenden `semantic-release`-Job einen zweiten Job `docker-publish`
hinzufügen:

```yaml
docker-publish:
  name: Build & Push Docker Images
  needs: release
  if: needs.release.outputs.new_release_published == 'true'
  runs-on: ubuntu-latest
  permissions:
    contents: read
    packages: write
  strategy:
    matrix:
      component: [backend, frontend]
  steps:
    - uses: actions/checkout@v4
      with:
        ref: v${{ needs.release.outputs.new_release_version }}

    - uses: docker/setup-qemu-action@v3
    - uses: docker/setup-buildx-action@v3

    - uses: docker/login-action@v3
      with:
        registry: ghcr.io
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}

    - uses: docker/metadata-action@v5
      id: meta
      with:
        images: ghcr.io/thoomaastb/storestash-${{ matrix.component }}
        tags: |
          type=semver,pattern={{version}},value=v${{ needs.release.outputs.new_release_version }}
          type=semver,pattern={{major}}.{{minor}},value=v${{ needs.release.outputs.new_release_version }}
          type=raw,value=latest

    - uses: docker/build-push-action@v5
      with:
        context: ./${{ matrix.component }}
        platforms: linux/amd64,linux/arm64
        push: true
        tags: ${{ steps.meta.outputs.tags }}
        labels: ${{ steps.meta.outputs.labels }}
        provenance: true
        sbom: true
        cache-from: type=gha
        cache-to: type=gha,mode=max
```

Den bestehenden `release`-Job so erweitern, dass er `outputs.new_release_version`
und `outputs.new_release_published` exposed (semantic-release-action unterstützt
das).

### 8. `docker-compose.prod.yml` im Root
Parallel zur bestehenden `docker-compose.yml`. Nutzt GHCR-Images statt lokalem
Build:

```yaml
services:
  db:
    image: postgres:16-alpine
    # ... (wie bisher)
  backend:
    image: ghcr.io/thoomaastb/storestash-backend:latest
    # ... rest identisch, aber ohne "build:" Block
  frontend:
    image: ghcr.io/thoomaastb/storestash-frontend:latest
    # ...
  nginx:
    image: nginx:alpine
    # ...
```

README-Quickstart auf `docker compose -f docker-compose.prod.yml up -d`
umstellen — das ist die "normale User"-Variante. Die bestehende
`docker-compose.yml` bleibt für Dev/Contributors (baut lokal).

### 9. Cloudflare-Pages-Workflow für Docs-Site

`.github/workflows/docs-deploy.yml`:
```yaml
name: Deploy Docs
on:
  push:
    branches: [main]
    paths: ['docs-site/**']

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: cd docs-site && npm install && npm run build
      - uses: cloudflare/pages-action@v1
        with:
          apiToken: ${{ secrets.CF_API_TOKEN }}
          accountId: ${{ secrets.CF_ACCOUNT_ID }}
          projectName: storestash-docs
          directory: docs-site/build
```

Setup-Schritte für User (im Handover erwähnen):
1. Cloudflare-Account → Pages → Project `storestash-docs` anlegen
2. Custom Domain `docs.storestash.de` konfigurieren
3. API-Token mit "Cloudflare Pages:Edit" generieren
4. GitHub Secrets setzen: `CF_API_TOKEN`, `CF_ACCOUNT_ID`

In `docusaurus.config.js`: `editUrl` von `undefined` auf
`https://github.com/Thoomaastb/StoreStash/tree/main/docs-site/` umstellen
(Repo ist ja nun public).

### 10. Launch-Materialien in `launch/`

#### `launch/reddit-post.md`
Englisch, für r/selfhosted. ~400 Wörter. Aufbau:
- Hook (persönliches Problem mit Grocy-Mobile-UX)
- Was StoreStash ist (1 Satz)
- Key Features als Bullet-Liste (max 6)
- Screenshots/GIF-Verweis
- Tech Stack (knapp)
- Demo-Link + Docker-Pull-Befehl
- Was noch fehlt / auf der Roadmap
- Ehrliche Einordnung ("v0.12.0 — early but stable, one person project")
- Feedback-CTA

**Titel-Vorschlag:** "I built StoreStash — a mobile-first, self-hosted
pantry/inventory app (Grocy alternative)"

**Kein Hype-Sprech.** Kein "revolutionary". Tonfall: persönlich, technisch,
bescheiden. Reddit riecht Marketing auf 100 Meter.

#### `launch/reddit-post-de.md`
Deutsche Version für r/selfhosted.de, separater Post Woche 2-3.

#### `launch/awesome-selfhosted-entry.md`
Format laut Guidelines (2026, siehe search-Ergebnisse):
```markdown
- [StoreStash](https://github.com/Thoomaastb/StoreStash) - Mobile-first
  household inventory management with barcode scanning, PWA support and
  built-in analytics. Inspired by Grocy, rebuilt with a modern stack.
  ([Demo](https://demo.storestash.de),
  [Source Code](https://github.com/Thoomaastb/StoreStash))
  `AGPL-3.0` `Python/TypeScript`
```

Plus Hinweis: Erst 4–6 Wochen nach Public-Release einreichen, wenn Stars
+ Issues + idealerweise 1-2 externe PRs vorliegen.

#### `launch/alternativeto-submission.md`
Checkliste für AlternativeTo-Eintrag:
- Account erstellen
- "Grocy" suchen → "Add alternative"
- Name, URL, Description (max 180 Zeichen)
- Logo (das existierende `docs/logo.png` funktioniert)
- 3 Screenshots hochladen
- Tags: Self-hosted, Free, Open Source, Docker, PWA, Inventory
- Platforms: Web, Self-Hosted
- License: GPL (AGPL-3.0 ist im Dropdown)

#### `launch/checklist.md`
Timing-Plan Tag 0 bis Tag +45, abgeleitet aus dem Phasenplan.
Checkbox-Liste zum Abhaken.

---

## 📋 Reihenfolge im Fortsetzungs-Chat

1. **SECURITY.md + CODE_OF_CONDUCT.md + CONTRIBUTING.md verschieben** (20 min,
   niedrigstes Risiko, gute Warmup-Tasks)
2. **`.env.example` + Dependabot** (15 min)
3. **Docker-Entrypoint + `docker-compose.prod.yml`** (30 min)
4. **Release.yml mit GHCR erweitern** (30 min)
5. **Cloudflare-Pages-Workflow** (15 min)
6. **Launch-Materialien** (45 min — das ist die eigentliche kreative Arbeit)

Gesamt: ~2,5 Stunden reine Ausführungszeit, in einem frischen Chat gut machbar.

---

## 🎯 Nach dem Fortsetzungs-Chat: Go-Live-Checkliste

**Am Release-Tag (Di/Mi/Do, 08:00–10:00 MEZ):**
1. Lokaler Final-Check: `docker compose -f docker-compose.prod.yml up` auf
   einer frischen VM, 5 Min rumklicken
2. Repo Settings → Danger Zone → Change visibility to Public
3. `git tag v0.12.0 && git push origin v0.12.0` → semantic-release läuft,
   GHCR-Build läuft (~10 Min)
4. GHCR: Package-Visibility beider Images auf Public stellen (GitHub →
   Your packages)
5. Repo-Polish:
   - Description: "Modern, self-hosted inventory management — mobile-first
     alternative to Grocy"
   - Website: `https://docs.storestash.de`
   - Topics: `inventory`, `self-hosted`, `pwa`, `sveltekit`, `fastapi`,
     `docker`, `grocy-alternative`, `household`, `pantry`, `barcode-scanner`
   - Social Preview Image (1280×640) hochladen
6. r/selfhosted-Post absetzen → erste 2h aktiv Kommentare beantworten
7. Uptime-Monitoring für Demo-Instanz aktivieren

**Wochen 2–3:** selfh.st Newsletter einreichen, r/selfhosted.de-Post
**Wochen 4–6:** Awesome-Selfhosted PR, AlternativeTo Submission

---

## ⚠️ Wichtige Hinweise für den nächsten Chat

- **Kontakt-E-Mail ist `mail@storestash.app`** (überall, wo SECURITY/CoC/
  etc. eine E-Mail brauchen)
- **Copyright-Zeile in LICENSE:** User hat sich dazu noch nicht festgelegt.
  Aktuell `Copyright (C) 2026 StoreStash Contributors`. Kann so bleiben,
  nicht blockierend. Bei Rückfrage: Grocy macht es genauso.
- **Demo-Instanz ist noch nicht provisioniert** — wird in Phase 1.7 gebaut.
  Reddit-Post sollte einen Platzhalter-Hinweis haben, aber idealerweise ist
  die Demo am Release-Tag live. Hetzner CAX11 + Caddy + Docker, täglicher
  DB-Reset via Cron.
- **Screenshots** der neuen Stats-Page (v0.11.4) fehlen im README. Sollten
  vor Release aktualisiert werden — ist aber nicht in meiner Offen-Liste,
  weil ich keine Screenshots generieren kann.
