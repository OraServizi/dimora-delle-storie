// Guida ospiti: funziona anche senza connessione.
// Le pagine si aggiornano dalla rete quando c'è; altrimenti si usa la copia salvata.
const CACHE = "guida-v6";
const BASE = ["/guida", "/guida/app.js", "/guida/testi.js", "/guida/qr.js", "/guida/manifest.webmanifest",
  "/img/logo-chiaro.svg", "/img/velluto.jpg", "/img/velluto-largo.jpg", "/img/peonia-base.jpg", "/img/peonia-esterni.webp", "/img/peonia-centrali.webp", "/img/peonia-cuore.webp", "/fonts/bodoni-moda.woff2", "/fonts/bodoni-moda-italic.woff2",
  "/fonts/inter-latin-300-normal.woff2", "/fonts/inter-latin-400-normal.woff2", "/fonts/inter-latin-500-normal.woff2"];
self.addEventListener("install", (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin || u.pathname.startsWith("/api/")) return;
  if (u.pathname.startsWith("/img/guida/")) {
    // immagini: prima la copia salvata
    e.respondWith(caches.match(e.request).then((r) => r || fetch(e.request).then((res) => {
      const copia = res.clone(); caches.open(CACHE).then((c) => c.put(e.request, copia)); return res;
    })));
    return;
  }
  // tutto il resto: prima la rete, poi la copia
  e.respondWith(fetch(e.request).then((res) => {
    if (res.ok) { const copia = res.clone(); caches.open(CACHE).then((c) => c.put(u.pathname.startsWith("/guida") && !u.pathname.includes(".") ? "/guida" : e.request, copia)); }
    return res;
  }).catch(() => caches.match(u.pathname.startsWith("/guida") && !u.pathname.includes(".") ? "/guida" : e.request)));
});
