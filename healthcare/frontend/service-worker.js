const CACHE_NAME = 'healthcare-v1';
const ASSETS_TO_CACHE = [
    '/',
    '/index.html',
    '/login-patient.html',
    '/login-doctor.html',
    '/login-chw.html',
    '/login-ngo.html',
    '/register.html',
    '/dashboard-patient.html',
    '/dashboard-doctor.html',
    '/dashboard-chw.html',
    '/dashboard-ngo.html',
    '/triage.html',
    '/chatbot.html',
    '/consultation.html',
    '/resources.html',
    '/profile.html',
    '/settings.html',
    '/sync.html',
    '/css/styles.css',
    '/js/app.js',
    '/js/indexeddb.js',
    'https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css'
];

// Cache static assets on install
self.addEventListener('install', (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            return cache.addAll(ASSETS_TO_CACHE);
        })
    );
});

// Intercept fetch requests
self.addEventListener('fetch', (event) => {
    const { request } = event;
    const url = new URL(request.url);

    // Skip non-HTTP/HTTPS schemes (e.g. chrome-extension://)
    if (!url.protocol.startsWith('http')) return;

    // Cache-first for static assets, Network-first for API
    if (url.pathname.startsWith('/api') || url.port === '8000') {
        event.respondWith(
            fetch(request).catch(() => {
                return caches.match(request);
            })
        );
    } else {
        event.respondWith(
            caches.match(request).then((response) => {
                return response || fetch(request).then((networkResponse) => {
                    return caches.open(CACHE_NAME).then((cache) => {
                        cache.put(request, networkResponse.clone());
                        return networkResponse;
                    });
                });
            })
        );
    }
});

// Clean up old caches
self.addEventListener('activate', (event) => {
    event.waitUntil(
        caches.keys().then((keys) => {
            return Promise.all(
                keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
            );
        })
    );
});
