// Dead Ground service worker: shows notifications sent by the server, even when the game is closed.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (x) { d = { title: 'Dead Ground', body: e.data ? e.data.text() : '' }; }
  e.waitUntil(self.registration.showNotification(d.title || 'Dead Ground', {
    body: d.body || 'Something happened in your world. Check your dispatch.',
    icon: '/icon-192.png',
    badge: '/icon-192.png',
    tag: d.tag || 'deadground',
    renotify: true,
    data: { url: d.url || '/' }
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || '/';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    for (const c of list) { if (new URL(c.url).origin === self.location.origin && 'focus' in c) return c.focus(); }
    return self.clients.openWindow(url);
  }));
});
