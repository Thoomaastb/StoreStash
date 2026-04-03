<p align="center">
  <img src="docs/logo.png" alt="StoreStash Logo" width="200" />
</p>

<h1 align="center">StoreStash</h1>

<p align="center">
  <strong>Modern, self-hosted inventory management — built for speed, designed for touch.</strong>
</p>

<p align="center">
  <a href="https://github.com/Thoomaastb/StoreStash/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-blue" alt="License" /></a>
  <img src="https://img.shields.io/badge/docker-ready-brightgreen" alt="Docker" />
  <img src="https://img.shields.io/badge/version-0.10.1--dev-orange" alt="Version" />
  <img src="https://img.shields.io/badge/PWA-installable-blueviolet" alt="PWA" />
</p>

---

## What is StoreStash?

StoreStash is a modern inventory management app inspired by [Grocy](https://grocy.info/), redesigned from scratch with a focus on **mobile-first UX**, **speed**, and **simplicity**. It runs entirely self-hosted in Docker — your data stays yours.

### Why StoreStash?

| | Grocy | StoreStash |
|---|---|---|
| **UI** | Desktop-first, PHP-rendered | Touch-first, reactive SPA |
| **Stack** | PHP + SQLite | SvelteKit + FastAPI + PostgreSQL |
| **Themes** | Single theme | 5 presets + custom colors |
| **Mobile** | Responsive, not optimized | PWA — installable, fullscreen |
| **Barcode** | Plugin-based | Built-in (Open Food Facts) |
| **Quick Actions** | Navigate → find → consume | One-tap consume from dashboard |
| **Start** | Manual setup | `docker compose up` with seed data |

---

## Screenshots

> 📸 **Screenshots coming soon** — we'll update these with real app screenshots as the UI matures.

<p align="center">
  <img src="docs/screenshots/placeholder-dashboard.jpg" alt="Dashboard" width="280" />
  <img src="docs/screenshots/placeholder-products.jpg" alt="Products" width="280" />
</p>

<p align="center">
  <em>Left: Dashboard with Quick Consume — Right: Product list with filters</em>
</p>

<p align="center">
  <img src="docs/screenshots/placeholder-stock.jpg" alt="Stock Management" width="280" />
  <img src="docs/screenshots/placeholder-themes.jpg" alt="Themes" width="280" />
</p>

<p align="center">
  <em>Left: Barcode Scanner with Open Food Facts — Right: 5 color themes + custom</em>
</p>

<p align="center">
  <sub>Placeholder photo by <a href="https://unsplash.com/@kellysikkema">Kelly Sikkema</a> on <a href="https://unsplash.com">Unsplash</a></sub>
</p>

---

## Features

### Available now

- **📦 Product Management** — Create, edit, organize with categories & icons
- **📊 Stock Tracking** — Quantities, expiration dates (MHD), storage locations
- **📷 Barcode Scanner** — Camera-based scanning with Open Food Facts lookup
- **⚡ Quick Consume** — One-tap from dashboard, no dialogs, under 2 seconds
- **🔍 Search, Sort & Filter** — Full-text search, category chips, stock status filter
- **✅ Bulk Actions** — Multi-select and batch consume
- **🎨 6 Color Themes** — Classic, OLED, Ocean, Forest, Danger + custom colors
- **🌍 Multilingual** — German & English, community-extensible
- **📱 PWA** — Installable, fullscreen, home screen shortcuts
- **🗂️ Category Management** — CRUD with icon picker & color selection
- **📋 Audit Log** — Full stock change history
- **⚙️ Settings** — Theme, language, device preferences — no login required
- **💰 Price Tracking** — Weighted average price per product

### Coming Soon

See the full [Roadmap](docs/ROADMAP.md) for details.

- 🔐 Authentication (local + EntraID / Azure AD)
- 🔑 API keys for Home Assistant integration
- 🏠 Home Assistant REST sensors & webhooks
- 🐳 GHCR Docker images (multi-arch)

### Vision — what makes StoreStash different

> We're not just building an inventory app. We're building an **intelligent household assistant**.

- 🦸 **Food Rescue Score** — Track how much money you saved by consuming before expiry
- 🧠 **Predictive Shopping** — System learns your consumption cycles
- 🍳 **Smart Recipes** — Suggest meals based on what's about to expire
- 📲 **Bring! Integration** — Sync shopping lists with the apps you already use
- 🧾 **Receipt Scanning** — LLM-powered extraction from grocery receipts

---

## Quick Start

### Prerequisites

- Docker Engine 24+ (rootless mode supported ✅)
- Docker Compose v2

### 1. Clone & Configure

```bash
git clone https://github.com/Thoomaastb/StoreStash.git
cd StoreStash
cp .env.example .env
```

Edit `.env` — at minimum set:

```env
SECRET_KEY=your-random-secret-key
DEBUG=true
```

> 💡 Generate a secret key: `python -c "import secrets; print(secrets.token_urlsafe(32))"`

### 2. Start

```bash
docker compose up -d
```

StoreStash is now running at **http://localhost:3000** 🎉

On your phone, open the URL and tap "Add to Home Screen" for the full PWA experience.

### 3. Optional: Clean install (no seed data)

```env
SEED_DEFAULT_DATA=false
```

### Environment Variables

| Variable | Default | Description |
|---|---|---|
| `SECRET_KEY` | *(required)* | App secret — generate a random string |
| `DEBUG` | `false` | Enables Swagger UI, SQL echo, detailed errors |
| `SEED_DEFAULT_DATA` | `true` | Populate default locations & categories |
| `POSTGRES_PASSWORD` | `changeme` | Database password — **change this!** |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed CORS origins |
| `PORT` | `3000` | External port for the web UI |

---

## Tech Stack

| Layer | Technology | License |
|---|---|---|
| Frontend | [SvelteKit](https://kit.svelte.dev/) + TypeScript | MIT |
| Backend | [FastAPI](https://fastapi.tiangolo.com/) (Python 3.12) | MIT |
| Database | [PostgreSQL](https://www.postgresql.org/) 16 | PostgreSQL |
| ORM | [SQLAlchemy](https://www.sqlalchemy.org/) 2.0 + Alembic | MIT |
| CSS | [Tailwind CSS](https://tailwindcss.com/) 3 | MIT |
| Barcode | [html5-qrcode](https://github.com/mebjas/html5-qrcode) | Apache 2.0 |
| Food Data | [Open Food Facts](https://openfoodfacts.org/) | ODbL |
| Container | [Docker](https://www.docker.com/) + Docker Compose | Apache 2.0 |
| Icons | [Lucide](https://lucide.dev/) | ISC |
| CI/CD | [semantic-release](https://github.com/semantic-release/semantic-release) | MIT |

---

## Security

StoreStash takes security seriously. Key measures:

- Secret key validation on startup
- CORS restricted to explicit origins
- CSP and security headers via Nginx
- SQL injection protection (SQLAlchemy ORM + LIKE escaping)
- Input validation with max lengths on all fields
- Rate limiting on API endpoints
- Non-root Docker containers
- Regular security audits (see `docs/SECURITY_AUDIT_*.md`)

> ⚠️ **Note:** Authentication is available since v0.10.0 (`AUTH_ENABLED=true`). For existing installations upgrading from v0.9.x, set `AUTH_ENABLED=false` initially, then run the setup wizard to create your admin account.

---

## Project Structure

```
StoreStash/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # REST endpoints (products, stock, barcode)
│   │   ├── core/            # Config, database, seed
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   └── services/        # Business logic
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── lib/
│   │   │   ├── components/  # Svelte components (UI, inventory, layout)
│   │   │   ├── stores/      # Svelte stores + theme system + device session
│   │   │   ├── api/         # Typed API client
│   │   │   ├── i18n/        # Translations (DE, EN)
│   │   │   └── types/       # TypeScript types
│   │   └── routes/          # 10 SvelteKit pages
│   ├── static/
│   │   ├── assets/          # Logos & images
│   │   ├── manifest.json    # PWA manifest
│   │   └── sw.js            # Service worker
│   └── Dockerfile
├── docker/
│   └── nginx.conf           # Reverse proxy + security headers
├── docs/
│   ├── screenshots/         # App screenshots
│   ├── ROADMAP.md           # Full roadmap with vision
│   └── SECURITY_AUDIT_*.md  # Security audits
├── .github/
│   ├── workflows/           # CI/CD (build + release)
│   └── ISSUE_TEMPLATE/      # Feature request + bug report
├── docker-compose.yml
└── .env.example
```

---

## Contributing

Contributions welcome! Please read [CONTRIBUTING.md](docs/CONTRIBUTING.md) first.

**Translations especially welcome** — copy `frontend/src/lib/i18n/de.ts`, translate, and submit a PR!

---

## License

This project is licensed under **AGPL-3.0**. See [LICENSE](./LICENSE).

You can use, modify, and distribute StoreStash freely. If you run a modified version as a network service, you must make the source code available.

---

## Acknowledgements

- Inspired by [Grocy](https://grocy.info/) by Bernd Bestel (MIT License)
- Food data by [Open Food Facts](https://openfoodfacts.org/) (ODbL License)
- Placeholder screenshots by [Kelly Sikkema](https://unsplash.com/@kellysikkema) on [Unsplash](https://unsplash.com)

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/Thoomaastb">Thomas Buß</a>
</p>
