---
slug: /
sidebar_position: 1
title: Willkommen
---

# StoreStash Dokumentation

<div className="hero-banner">
  <h1>📦 StoreStash</h1>
  <p>Moderne Inventarverwaltung — selbst gehostet, touch-optimiert, intelligent.</p>
  <span className="version-badge">v0.11.5</span>
</div>

## Was ist StoreStash?

StoreStash ist eine moderne Inventarverwaltungs-App für den Haushalt. Inspiriert von [Grocy](https://grocy.info/), komplett neu designed mit Fokus auf **Geschwindigkeit**, **Mobile-First UX** und **Einfachheit**.

- **Self-Hosted** — Deine Daten bleiben bei dir. Keine Cloud, keine Accounts, keine Telemetrie.
- **Touch-First** — Optimiert für Tablets und Smartphones, nicht Desktop.
- **PWA** — Installierbar als App, Fullscreen, Home-Screen-Shortcuts.
- **Barcode Scanner** — Kamera-basiert mit Open Food Facts Integration.

## Schnelleinstieg

```bash
git clone https://github.com/Thoomaastb/StoreStash.git
cd StoreStash
cp .env.example .env    # SECRET_KEY und DEBUG=true setzen
docker compose up -d
```

StoreStash läuft unter **http://localhost:3000** 🎉

➡️ [Zur vollständigen Installationsanleitung](/getting-started/installation)

## Dokumentations-Übersicht

<div className="feature-grid">

<div className="feature-card">

### 🚀 Getting Started
Installation, Konfiguration, erste Schritte und PWA-Setup.

[Los geht's →](/getting-started/installation)

</div>

<div className="feature-card">

### 📱 User Guide
Dashboard, Produkte, Bestand, Barcode Scanner, Themes und alle App-Funktionen.

[Zum Guide →](/user-guide/dashboard)

</div>

<div className="feature-card">

### 🔌 API Reference
REST API Dokumentation mit allen Endpoints, Request/Response-Beispielen.

[Zur API →](/api/overview)

</div>

<div className="feature-card">

### 🛠️ Developer Guide
Architektur, Tech Stack, Contributing, Roadmap und Internationalisierung.

[Für Entwickler →](/developer/architecture)

</div>

<div className="feature-card">

### 🔒 Deployment & Security
Production-Setup, TLS, Backups, Security-Audits und Härtung.

[Zum Deployment →](/deployment/production)

</div>

</div>

## Tech Stack

| Schicht | Technologie |
|---|---|
| Frontend | SvelteKit + TypeScript + Tailwind CSS |
| Backend | FastAPI (Python 3.12) + SQLAlchemy 2.0 |
| Datenbank | PostgreSQL 16 |
| Barcode | html5-qrcode + Open Food Facts |
| Container | Docker + Docker Compose + Nginx |
| CI/CD | GitHub Actions + semantic-release |
