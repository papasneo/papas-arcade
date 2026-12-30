const CACHE = 'papas-arcade-v46';
const ASSETS = ['./', './index.html', './about.html', './privacy.html', './operator.html', './contact.html', './games.json', './manifest.json',
  './icon-192.png', './icon-512.png', './assets/logo.webp', './assets/og.jpg', './assets/promo-satoko-v8.jpg',
  './assets/patapata-satoko.jpg', './assets/satoko-fever.jpg', './assets/tokimeki.jpg', './assets/juicy-plum.jpg', './assets/mimic-satoko.jpg', './assets/coin-rush.jpg',
  './assets/seseragi-senki.jpg', './assets/pita-densha.jpg', './assets/gacchan-express.jpg', './assets/hyakki-rush.jpg', './assets/echo-garden.jpg',
  './assets/breakable-chocolate.jpg', './assets/elaborate-green.jpg',
  './assets/electoral-teal.jpg', './assets/medical-ivory.jpg',
  './assets/personal-bronze.jpg', './assets/enthusiastic-red.jpg',
  './assets/existing-silver.jpg', './assets/last-ward.jpg',
  './assets/tonakul.jpg', './assets/simple-aquamarine.jpg'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys =>
    Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  // stale-while-revalidate: serve cache instantly, refresh in background
  e.respondWith(caches.open(CACHE).then(cache =>
    cache.match(e.request).then(hit => {
      const net = fetch(e.request).then(res => {
        if (res && res.ok) cache.put(e.request, res.clone());
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  ));
});
