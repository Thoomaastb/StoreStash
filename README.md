# StoreStash

<p align="center">
  <img src="docs/logo.png" alt="StoreStash Logo" width="180" />
</p>

> Modern, self-hosted inventory management — built for speed, designed for touch.

![License](https://img.shields.io/badge/license-AGPL--3.0-blue)
![Docker](https://img.shields.io/badge/docker-ready-brightgreen)
![Version](https://img.shields.io/badge/version-0.3.4--dev-orange)

## What is StoreStash?

StoreStash is a modern inventory management application inspired by [Grocy](https://grocy.info/), redesigned from scratch with a focus on **mobile-first UX**, **speed**, and **simplicity**. It runs entirely self-hosted in Docker.

### Key Differences from Grocy

- **Touch-first UI** — Optimized for tablets and smartphones, not desktop
- **Modern stack** — SvelteKit frontend + FastAPI backend, not PHP
- **Minimal by design** — Only the features you actually use
- **Real-time updates** — Instant feedback on every action
- **Dark mode** — Native dark/light theme support

## Features (v1)

- **Product Management** — Create, edit, organize products with categories
- **Stock Tracking** — Track quantities, expiration dates (MHD), and storage locations
- **Location Management** — Define storage locations (fridge, pantry, freezer, etc.)
- **Quick Actions** — Consume, add, transfer stock with minimal taps
- **Search & Filter** — Fast full-text search across all inventory

### Planned (v2)

- Barcode scanner (camera-based)
- Shopping list generation
- EntraID (Azure AD) authentication
- Multi-user support
- API webhooks

## Tech Stack

| Layer      | Technology                                                        | License      |
|------------|-------------------------------------------------------------------|--------------|
| Frontend   | [SvelteKit](https://kit.svelte.dev/) + TypeScript                 | MIT          |
| Backend    | [FastAPI](https://fastapi.tiangolo.com/) (Python 3.12)            | MIT          |
| Database   | [PostgreSQL](https://www.postgresql.org/) 16                      | PostgreSQL   |
| ORM        | [SQLAlchemy](https://www.sqlalchemy.org/) 2.0 + Alembic           | MIT          |
| CSS        | [Tailwind CSS](https://tailwindcss.com/) 3                        | MIT          |
| Container  | [Docker](https://www.docker.com/) + Docker Compose                | Apache 2.0   |
| Icons      | [Lucide](https://lucide.dev/)                                     | ISC          |
| Validation | [Pydantic](https://docs.pydantic.dev/) v2                        | MIT          |

## Quick Start

### Prerequisites

- Docker Engine 24+ (rootless mode supported)
- Docker Compose v2

### Run

```bash
git clone https://github.com/Thoomaastb/StoreStash.git
cd storestash
cp .env.example .env   # Edit with your settings
docker compose up -d
```

StoreStash will be available at `http://localhost:3000`.

### Environment Variables

| Variable             | Default              | Description                    |
|----------------------|----------------------|--------------------------------|
| `DATABASE_URL`       | (see .env.example)   | PostgreSQL connection string   |
| `SECRET_KEY`         | (generate one!)      | App secret for sessions        |
| `CORS_ORIGINS`       | `http://localhost:3000` | Allowed CORS origins        |
| `LOG_LEVEL`          | `info`               | Logging level                  |

## Development

```bash
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev
```

API docs available at `http://localhost:8000/docs` (Swagger UI).

## Project Structure

```
storestash/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # REST endpoints
│   │   ├── core/            # Config, database, dependencies
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   └── services/        # Business logic
│   ├── alembic/             # DB migrations
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── lib/
│   │   │   ├── components/  # Svelte components
│   │   │   ├── stores/      # Svelte stores (state)
│   │   │   ├── api/         # API client
│   │   │   └── types/       # TypeScript types
│   │   └── routes/          # SvelteKit pages
│   ├── static/
│   ├── package.json
│   └── Dockerfile
├── docker/
│   └── nginx.conf           # Reverse proxy config
├── docker-compose.yml
├── .env.example
└── README.md
```

## License

This project is licensed under the **AGPL-3.0** license. See [LICENSE](./LICENSE) for details.

This means: you can use, modify, and distribute StoreStash freely, but if you run a modified version as a network service, you must make the source code available.

## Contributing

Contributions welcome! Please read [CONTRIBUTING.md](./docs/CONTRIBUTING.md) first.

## Acknowledgements

- Inspired by [Grocy](https://grocy.info/) by Bernd Bestel (MIT License)
- Built with many excellent open-source libraries (see Tech Stack table above)
