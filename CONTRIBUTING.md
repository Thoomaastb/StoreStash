# Contributing to StoreStash

Danke für dein Interesse an StoreStash! Hier sind die Richtlinien für Beiträge.

## Development Setup

### Prerequisites

- Python 3.12+
- Node.js 22+
- Docker & Docker Compose v2
- PostgreSQL 16 (or use Docker)

### Local Development

```bash
# Clone
git clone https://github.com/Thoomaastb/StoreStash.git
cd storestash

# Backend
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend (separate terminal)
cd frontend
npm install
npm run dev
```

### With Docker

```bash
cp .env.example .env
docker compose up -d
```

## Code Style

### Python (Backend)
- Follow PEP 8
- Use type hints everywhere
- Docstrings for public functions
- Run `ruff check .` before committing

### TypeScript (Frontend)
- Strict mode enabled
- Prefer `const` over `let`
- Svelte 5 runes syntax where possible
- Run `npm run check` before committing

## Commit Messages

Use conventional commits:

```
feat: add barcode scanner
fix: correct expiration date calculation
docs: update API documentation
chore: update dependencies
```

## Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

By contributing, you agree that your contributions will be licensed under AGPL-3.0.

## Third-Party Libraries

When adding new dependencies:
- Check the license is compatible with AGPL-3.0
- Add the library to the Tech Stack table in README.md
- Document the license in comments or requirements.txt
