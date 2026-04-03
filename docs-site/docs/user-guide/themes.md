---
sidebar_position: 8
title: Themes
---

# Themes

StoreStash bietet 5 vordefinierte Farbthemen und ein Custom Theme.

## Preset-Themes

| Theme | Stil | Empfohlen für |
|---|---|---|
| 🪵 Classic | Warme Brauntöne | Standard, gemütlich |
| 🖤 Friendly OLED | True Black + Grün | OLED-Displays, Akku sparen |
| 🌊 Ocean Blue | Kühle Blautöne | Beruhigend, modern |
| 🌲 Forest Green | Erdige Grüntöne | Natürlich, organisch |
| 🔴 Danger Red | Dunkles Rot | Edgy, kontraststark |

## Custom Theme

Wähle eine Primärfarbe — der Rest wird automatisch generiert:
- 💜 Violett
- 💎 Türkis
- 🟠 Orange
- 💗 Pink
- ✨ Gold

## Technisch

Themes funktionieren über CSS Custom Properties (`--brand-*`, `--surface-*`). Tailwind-Klassen referenzieren diese Variablen, sodass ein Theme-Wechsel sofort wirkt ohne Page-Reload.

Die Auswahl wird im Browser gespeichert (Device Session) — kein Login nötig.
