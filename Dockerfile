# ==========================================
# Stage 1: Builder
# ==========================================
FROM node:22-alpine AS builder

# Arbeitsverzeichnis festlegen
WORKDIR /app

# Package-Dateien kopieren und Abhängigkeiten installieren
COPY package*.json ./
RUN npm ci

# Restlichen Quellcode kopieren
COPY . .

# SvelteKit App bauen
RUN npm run build

# Nur noch Produktions-Abhängigkeiten behalten (macht das Image kleiner)
RUN npm prune --omit=dev

# ==========================================
# Stage 2: Runner (Rootless & Minimal)
# ==========================================
FROM node:22-alpine AS runner

WORKDIR /app

# Umgebungsvariablen für Produktion setzen
ENV NODE_ENV=production
# SvelteKit Node-Adapter lauscht standardmäßig auf Port 3000
ENV PORT=3000 

# Gebaute App und node_modules aus dem Builder kopieren
# WICHTIG: Wir übergeben die Rechte direkt an den unprivilegierten User 'node'
COPY --from=builder --chown=node:node /app/build ./build
COPY --from=builder --chown=node:node /app/node_modules ./node_modules
COPY --from=builder --chown=node:node /app/package.json ./

# Auf den unprivilegierten User wechseln (Rootless Security)
USER node

# Port freigeben
EXPOSE 3000

# App starten
CMD ["node", "build/index.js"]