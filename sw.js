const CACHE = 'papas-arcade-v16';
const ASSETS = ['./', './index.html', './games.json', './manifest.json',
  './icon-192.png', './icon-512.png', './assets/logo.png', './assets/og.jpg',
  './assets/patapata-satoko.jpg', './assets/satoko-fever.jpg', './assets/tokimeki.jpg', './assets/juicy-plum.jpg',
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
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request)));
});
