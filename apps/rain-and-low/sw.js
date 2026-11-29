// Keeps the app shell available offline. Weather requests always go to the
// network; the page falls back to its own saved forecast when they fail.
const SHELL = "rain-and-low-v4"
const FILES = ["./", "index.html", "manifest.webmanifest", "icon.svg", "icon-180.png", "icon-192.png", "icon-512.png"]

self.addEventListener("install", e => {
  e.waitUntil(caches.open(SHELL).then(c => c.addAll(FILES)).then(() => self.skipWaiting()))
})

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== SHELL).map(k => caches.delete(k))))
      .then(() => self.clients.claim()),
  )
})

self.addEventListener("fetch", e => {
  const url = new URL(e.request.url)
  if (e.request.method !== "GET" || url.origin !== location.origin) return
  // Network first so updates arrive, cache when offline
  // "no-cache" makes the browser check for a newer file instead of reusing its own copy
  e.respondWith(
    fetch(e.request, { cache: "no-cache" })
      .then(r => {
        const copy = r.clone()
        caches.open(SHELL).then(c => c.put(e.request, copy))
        return r
      })
      .catch(() => caches.match(e.request, { ignoreSearch: true })),
  )
})
