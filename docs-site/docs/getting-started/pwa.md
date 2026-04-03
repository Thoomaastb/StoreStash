---
sidebar_position: 4
title: PWA installieren
---

# Als App installieren (PWA)

StoreStash ist eine Progressive Web App — du kannst sie wie eine native App auf deinem Homescreen installieren.

## Vorteile

- **Fullscreen** — Kein Browser-Chrome, fühlt sich wie eine echte App an
- **Schnellzugriff** — Ein Tap vom Homescreen
- **Shortcuts** — Long-Press auf das App-Icon für Quick Actions
- **Offline-Shell** — Grundlegende Seiten werden gecacht

## Installation

### Android / Chrome

1. Öffne StoreStash im Chrome-Browser
2. Tippe auf die **drei Punkte** (Menü) oben rechts
3. Wähle **"Zum Startbildschirm hinzufügen"** oder **"App installieren"**
4. Bestätige mit **Installieren**

### iOS / Safari

1. Öffne StoreStash in Safari
2. Tippe auf das **Teilen-Symbol** (Quadrat mit Pfeil nach oben)
3. Scrolle nach unten zu **"Zum Home-Bildschirm"**
4. Tippe **Hinzufügen**

:::info iOS Einschränkungen
Safari unterstützt keine PWA Push Notifications und keine App-Shortcuts (Long-Press). Die App funktioniert aber im Fullscreen-Modus.
:::

## PWA Shortcuts

Auf Android (Chrome) kannst du **lang auf das App-Icon drücken** für Quick Actions:

- **Barcode scannen** — Öffnet direkt die Scan-Seite
- **Produkte** — Springt zur Produktliste
- **Bestand** — Zeigt den Bestandsüberblick

## Offline-Verhalten

StoreStash cached die App-Shell (HTML, CSS, JS) für schnelles Laden. Die Daten selbst benötigen eine Verbindung zum Backend.

Bei fehlender Verbindung:
- Die App öffnet sich trotzdem (cached Shell)
- Ein **Offline-Banner** zeigt den Verbindungsstatus
- Sobald die Verbindung zurück ist, werden Daten geladen
