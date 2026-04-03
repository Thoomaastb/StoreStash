# Self-Hosted Fonts — Download-Anleitung

StoreStash nutzt keine externen Font-Services (DSGVO-konform, kein Cookie-Banner nötig).

## Benötigte Fonts

1. **DM Sans** — Fließtext (Weights: 300, 400, 500, 600, 700)
2. **Outfit** — Überschriften (Weights: 400, 500, 600, 700)
3. **JetBrains Mono** — Code/Monospace (Weights: 400, 500)

## Download

### Option A: google-webfonts-helper (empfohlen)

1. Öffne https://gwfh.mranftl.com/fonts
2. Suche "DM Sans" → wähle 300, 400, 500, 600, 700 → "latin" → Download
3. Suche "Outfit" → wähle 400, 500, 600, 700 → "latin" → Download
4. Suche "JetBrains Mono" → wähle 400, 500 → "latin" → Download

### Option B: Google Fonts direkt

1. https://fonts.google.com/specimen/DM+Sans → Download Family
2. https://fonts.google.com/specimen/Outfit → Download Family
3. https://fonts.google.com/specimen/JetBrains+Mono → Download Family
4. TTF zu WOFF2 konvertieren: https://cloudconvert.com/ttf-to-woff2

## Installation

Kopiere die `.woff2` Dateien in diese Verzeichnisse:

```
frontend/static/fonts/          ← StoreStash App
storestash-website/public/fonts/ ← Landing Page
docs-site/static/fonts/          ← Docusaurus Docs
```

Die `fonts.css` Datei referenziert diese Dateinamen:
- `dm-sans-v15-latin-300.woff2`
- `dm-sans-v15-latin-regular.woff2`
- `dm-sans-v15-latin-500.woff2`
- `dm-sans-v15-latin-600.woff2`
- `dm-sans-v15-latin-700.woff2`
- `outfit-v11-latin-regular.woff2`
- `outfit-v11-latin-500.woff2`
- `outfit-v11-latin-600.woff2`
- `outfit-v11-latin-700.woff2`
- `jetbrains-mono-v18-latin-regular.woff2`
- `jetbrains-mono-v18-latin-500.woff2`

Falls die Versionsnummern abweichen (z.B. v16 statt v15), passe die
Dateinamen an oder benenne die heruntergeladenen Dateien entsprechend um.
