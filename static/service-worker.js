
const CACHE_NAME = "gap2grow-v1";
const OFFLINE_PAGE = "/static/offline.html";

self.addEventListener("install", (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME).then((cache) => {
            return cache.add(OFFLINE_PAGE);
        })
    );

    self.skipWaiting();
});

self.addEventListener("activate", (event) => {
    event.waitUntil(
        caches.keys().then((keys) =>
            Promise.all(
                keys
                    .filter((key) => key !== CACHE_NAME)
                    .map((key) => caches.delete(key))
            )
        )
    );

    self.clients.claim();
});

self.addEventListener("fetch", (event) => {
    const request = event.request;

    if (request.method !== "GET") return;

    const url = new URL(request.url);

    if (url.origin !== self.location.origin) return;

    // Keep Flask page requests online so session-based
    // reports and analysis are not served from an old cache.
    if (request.mode === "navigate") {
        event.respondWith(
            fetch(request).catch(async () => {
                return await caches.match(OFFLINE_PAGE);
            })
        );
        return;
    }

    // Cache static assets such as CSS, JavaScript and images.
    if (url.pathname.startsWith("/static/")) {
        event.respondWith(
            caches.match(request).then(async (cached) => {
                const network = fetch(request).then((response) => {
                    if (response.ok) {
                        const copy = response.clone();
                        caches.open(CACHE_NAME).then((cache) => {
                            cache.put(request, copy);
                        });
                    }
                    return response;
                });

                return cached || network;
            })
        );
    }
});
