# StoreStash Docs — Docusaurus
# Build: docker build -t storestash-docs .
# Run:   docker run -p 3001:3001 storestash-docs

FROM node:20-alpine AS builder

WORKDIR /app
COPY package.json ./
RUN npm install --frozen-lockfile || npm install
COPY . .
RUN npm run build

FROM node:20-alpine AS runner

WORKDIR /app
RUN addgroup -g 1001 -S docs && adduser -S docs -u 1001 -G docs

COPY --from=builder /app/build ./build
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./

USER docs
EXPOSE 3001

CMD ["npm", "run", "serve"]
