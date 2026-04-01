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
  <img src="https://img.shields.io/badge/version-0.8.0--dev-orange" alt="Version" />
  <img src="https://img.shields.io/badge/platform-tablet%20%7C%20smartphone%20%7C%20desktop-blueviolet" alt="Platform" />
</p>

---

## What is StoreStash?

StoreStash is a modern inventory management application inspired by [Grocy](https://grocy.info/), redesigned from scratch with a focus on **mobile-first UX**, **speed**, and **simplicity**. It runs entirely self-hosted in Docker — your data stays yours.

### Why StoreStash?

| | Grocy | StoreStash |
|---|---|---|
| **UI** | Desktop-first, PHP-rendered | Touch-first, reactive SPA |
| **Stack** | PHP + SQLite | SvelteKit + FastAPI + PostgreSQL |
| **Theme** | Single theme | 6 color themes (incl. OLED) |
| **Mobile** | Responsive, not optimized | Built for tablets & smartphones |
| **Start** | Manual setup | `docker compose up` with seed data |

---

## Screenshots

> 📸 **Screenshots coming soon** — the images below are placeholders. We'll update these with real app screenshots as the UI matures.

<p align="center">
  <img src="docs/screenshots/placeholder-dashboard.jpg" alt="Dashboard" width="280" />
  <img src="docs/screenshots/placeholder-products.jpg" alt="Products" width="280" />
</p>

<p align="center">
  <em>Left: Dashboard with stock overview — Right: Product list with search & categories</em>
</p>

<p align="center">
  <img src="docs/screenshots/placeholder-stock.jpg" alt="Stock Management" width="280" />
  <img src="docs/screenshots/placeholder-themes.jpg" alt="Themes" width="280" />
</p>

<p align="center">
  <em>Left: Stock management with expiration tracking — Right: 6 color themes including OLED</em>
</p>

<p align="center">
  <sub>Placeholder photo by <a href="https://unsplash.com/@kellysikkema">Kelly Sikkema</a> on <a href="https://unsplash.com">Unsplash</a></sub>
</p>

---

## Features

### Available now

- **Product Management** — Create, edit, delete, and organize products with categories
- **Stock Tracking** — Track quantities, expiration dates (MHD), and storage locations
- **Product Detail** — Full overview with stock entries, add/consume/edit in one place
- **Location Management** — Define storage locations (fridge, pantry, freezer, etc.)
- **Quick Actions** — Consume, add, transfer stock with minimal taps
- **Search & Filter** — Full-text search, category filter chips
- **6 Color Themes** — Classic, Friendly OLED, Ocean Blue, Forest Green, Danger Red, Light Danger Red
- **Dark/Light Mode** — Automatic detection + manual toggle
- **Seed Data** — Default locations & categories on first start
- **Offline Detection** — Connection banner with retry
- **Skeleton Loading** — Smooth loading states, no spinners

### Planned

See the full [Roadmap](docs/ROADMAP.md) for details.

- 🔍 Barcode scanner (camera-based)
- 🛒 Shopping list generation
- 🔐 Authentication (local + EntraID / Azure AD)
- 👥 Multi-user support
- 🐳 GHCR Docker images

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
| Container | [Docker](https://www.docker.com/) + Docker Compose | Apache 2.0 |
| Icons | [Lucide](https://lucide.dev/) | ISC |
| Validation | [Pydantic](https://docs.pydantic.dev/) v2 | MIT |
| CI/CD | [semantic-release](https://github.com/semantic-release/semantic-release) | MIT |

---

## Development

```bash
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend (separate terminal)
cd frontend
npm install
npm run dev
```

API docs: `http://localhost:8000/docs` (requires `DEBUG=true`)

---

## Project Structure

```
StoreStash/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # REST endpoints
│   │   ├── core/            # Config, database, seed
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   └── services/        # Business logic
│   ├── alembic/             # DB migrations
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── lib/
│   │   │   ├── components/  # Svelte components (UI, inventory, layout)
│   │   │   ├── stores/      # Svelte stores + theme system
│   │   │   ├── api/         # Typed API client
│   │   │   └── types/       # TypeScript types
│   │   └── routes/          # SvelteKit pages
│   ├── static/assets/       # Logos & images
│   └── Dockerfile
├── docker/
│   └── nginx.conf           # Reverse proxy + security headers
├── docs/
│   ├── screenshots/         # App screenshots
│   ├── ROADMAP.md
│   ├── CONTRIBUTING.md
│   └── SECURITY_AUDIT_*.md
├── .github/workflows/       # CI/CD (build + release)
├── docker-compose.yml
└── .env.example
```

---

## Security

StoreStash takes security seriously. Key measures:

- Secret key validation on startup (won't start without it)
- CORS restricted to explicit origins
- CSP and security headers via Nginx
- SQL injection protection (SQLAlchemy ORM + LIKE escaping)
- Input validation with max lengths on all fields
- Rate limiting on API endpoints
- Non-root Docker containers
- Regular security audits (see `docs/SECURITY_AUDIT_*.md`)

> ⚠️ **Note:** Authentication is not yet implemented (planned for v0.10.0). Do not expose StoreStash to the public internet without additional protection (VPN, IP whitelist, etc.)

---

## License

This project is licensed under **AGPL-3.0**. See [LICENSE](./LICENSE).

You can use, modify, and distribute StoreStash freely. If you run a modified version as a network service, you must make the source code available.

---

## Contributing

Contributions welcome! Please read [CONTRIBUTING.md](docs/CONTRIBUTING.md) first.

---

## Acknowledgements

- Inspired by [Grocy](https://grocy.info/) by Bernd Bestel (MIT License)
- Built with many excellent open-source libraries (see Tech Stack)
- Placeholder screenshots by [Kelly Sikkema](https://unsplash.com/@kellysikkema) on [Unsplash](https://unsplash.com)

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/Thoomaastb">Thomas Buß</a>
</p>
