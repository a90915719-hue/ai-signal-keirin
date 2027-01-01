const CACHE_NAME='ai-signal-keirin-v20270102a';
const CACHE=CACHE_NAME;
const SHELL=['./','./index.html','./manifest.json','./icon-192.png','./icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(()=>self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url=new URL(e.request.url);
  if(e.request.method!=='GET') return;
  // 결과 파일은 항상 네트워크 전용(캐시 우회) — 옛날 결과가 보이지 않게
  if(url.pathname.endsWith('results.json') || url.pathname.endsWith('upset_races.json')){
    e.respondWith(fetch(e.request,{cache:'no-store'}));
    return;
  }
  // 페이지는 네트워크 우선, 실패 시 캐시
  if(e.request.mode==='navigate'){
    e.respondWith(fetch(e.request).then(r=>{caches.open(CACHE).then(c=>c.put('./index.html', r.clone())); return r;})
      .catch(()=>caches.match('./index.html')));
    return;
  }
  e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));
});
