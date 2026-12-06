#!/usr/bin/env python3
"""Génère index.html (page complète, installable sur iPhone) et sw.js à partir de deutschkurs.html.

Usage : python3 tools/build.py
deutschkurs.html reste la seule source à modifier.
"""
import hashlib
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'deutschkurs.html').read_text(encoding='utf-8')

marker = '<div class="wrap">'
i = src.index(marker)
head, body = src[:i], src[i:]
head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')

index = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Deutsch">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#F3F6FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E1424" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" href="icons/icon-192.png" type="image/png">
{head}</head>
<body>
{body.rstrip()}
<script>
if ('serviceWorker' in navigator && location.protocol.startsWith('http')) {{
  window.addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {{}}));
}}
</script>
</body>
</html>
'''
(root / 'index.html').write_text(index, encoding='utf-8')

version = hashlib.sha1(index.encode('utf-8')).hexdigest()[:10]
sw = f'''/* Généré par tools/build.py : ne pas modifier à la main. */
const CACHE = 'deutschkurs-{version}';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-180.png', 'icons/icon-192.png', 'icons/icon-512.png'];

self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
}});
self.addEventListener('activate', e => {{
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
}});
/* Réponse immédiate depuis le cache, puis mise à jour en arrière-plan (polices Google comprises). */
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.open(CACHE).then(async c => {{
    const hit = await c.match(e.request, {{ ignoreSearch: true }});
    const net = fetch(e.request).then(r => {{ if (r && (r.ok || r.type === 'opaque')) c.put(e.request, r.clone()); return r; }}).catch(() => hit);
    return hit || net;
  }}));
}});
'''
(root / 'sw.js').write_text(sw, encoding='utf-8')
print('index.html', len(index), 'octets ; sw.js version', version)
