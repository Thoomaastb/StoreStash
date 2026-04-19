# I built StoreStash — a mobile-first, self-hosted pantry/inventory app (Grocy alternative)

Hey r/selfhosted,

I've been using Grocy for a while but kept running into the same issue: the mobile experience. Every time I wanted to log something after grocery shopping, I'd fight with tiny buttons and desktop-oriented forms on my phone. So I built something from scratch.

**StoreStash** is a self-hosted household inventory app designed for phones and tablets first. It runs on Docker (including Raspberry Pi / Synology / Unraid) and focuses on making the daily workflow fast — adding and consuming stock should take 2-3 taps, not 6-8.

## What it does

- **Barcode Scanner** — scan products with your phone camera, auto-fills from Open Food Facts
- **Quick Consume** — one tap on the dashboard to consume items, with favorites pinned to the top
- **6 Themes + Custom** — OLED black, Ocean Blue, Forest, and more
- **PWA** — installable, fullscreen, feels like a native app
- **Auth** — local users with RBAC, API keys for Home Assistant, kiosk mode for kitchen tablets
- **Nerd Stats** — inventory value, waste ratio, category breakdown with SVG charts

## Tech Stack

SvelteKit + FastAPI + PostgreSQL + Docker. Self-hosted fonts, zero external requests (GDPR compliant out of the box).

## What it doesn't do (yet)

- No recipe integration (planned)
- No shopping list sync (planned for Bring! integration)
- No multi-household / tenant support
- No offline-first (PWA shell caches, but data needs the backend)

Full roadmap: https://github.com/Thoomaastb/StoreStash/blob/main/docs/ROADMAP.md

## Try it

```bash
git clone https://github.com/Thoomaastb/StoreStash
cd StoreStash && cp .env.example .env
docker compose up -d
# → http://localhost:3000
```

## Honest assessment

This is v0.12.0 — it's stable and I use it daily, but it's a one-person project. The codebase is clean, tests are mostly manual, and there are rough edges. I'd love feedback on what matters most to you.

**GitHub:** https://github.com/Thoomaastb/StoreStash
**Docs:** https://docs.storestash.app
**License:** AGPL-3.0

Screenshots in the README. Happy to answer any questions!
