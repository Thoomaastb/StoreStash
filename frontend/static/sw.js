// StoreStash — Service Worker
// Provides PWA installability and basic offline shell caching.

const CACHE_NAME = 'storestash-v0.9.1';
const SHELL_ASSETS = [
  '/',
  '/manifest.json',
  '/assets/pictogram-white-bg.png',
  '/assets/pictogram-black-bg.png',
  '/assets/pictogram-transparent.png',
];

// Install: cache shell assets
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(SHELL_ASSETS))
  );
  self.skipWaiting();
});

// Activate: clean old caches
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))
      )
    )
  );
  self.clients.claim();
});

// Fetch: network-first with cache fallback
self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);

  // Only handle http/https (skip chrome-extension://, etc.)
  if (!url.protocol.startsWith('http')) return;

  // Skip API calls and non-GET requests
  if (event.request.method !== 'GET') return;
  if (url.pathname.startsWith('/api/')) return;

  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response.ok && url.origin === self.location.origin) {
          const clone = response.clone();
          caches.open(CACHE_NAME).then((cache) => {
            try { cache.put(event.request, clone); } catch { /* ignore */ }
          });
        }
        return response;
      })
      .catch(() => {
        return caches.match(event.request).then((cached) => cached || caches.match('/'));
      })
  );
});
