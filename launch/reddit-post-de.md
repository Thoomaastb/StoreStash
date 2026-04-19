# StoreStash — Mobile-first Inventarverwaltung für den Haushalt (self-hosted, Grocy-Alternative)

Hi zusammen,

ich hab Grocy eine Weile benutzt, aber die Mobile-UX hat mich immer gestört — winzige Buttons, Desktop-Formulare auf dem Handy. Also hab ich was eigenes gebaut.

**StoreStash** ist eine selbst gehostete Inventar-App für den Haushalt, primär designed für Smartphones und Tablets. Läuft auf Docker (auch Raspberry Pi, Synology, Unraid) und setzt auf schnelle Workflows — Bestand erfassen oder verbrauchen soll 2-3 Taps dauern, nicht 6-8.

## Was es kann

- **Barcode Scanner** — Produkte mit der Handy-Kamera scannen, automatisch via Open Food Facts befüllen
- **Quick Consume** — Ein Tap auf dem Dashboard zum Verbrauchen, Favoriten werden priorisiert
- **6 Themes + Custom** — OLED, Ocean Blue, Forest und mehr
- **PWA** — Installierbar, Fullscreen, fühlt sich nativ an
- **Auth** — Lokale User mit Rollen, API-Keys für Home Assistant, Kiosk-Modus für Küchen-Tablets
- **Nerd Stats** — Inventarwert, Verschwendungsquote, Kategorie-Verteilung mit SVG-Charts

## Was es (noch) nicht kann

- Keine Rezeptintegration (geplant)
- Keine Einkaufslisten-Sync (Bring! Integration geplant)
- Kein Offline-First

## Ausprobieren

```bash
git clone https://github.com/Thoomaastb/StoreStash
cd StoreStash && cp .env.example .env
docker compose up -d
```

Das ist v0.12.0 — stabil und ich nutz es täglich, aber ein Ein-Personen-Projekt. Feedback willkommen!

**GitHub:** https://github.com/Thoomaastb/StoreStash
**Lizenz:** AGPL-3.0
