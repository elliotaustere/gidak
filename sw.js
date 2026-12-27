// internetsiz çalışma: önce ağdan taze sürüm, olmazsa kayıtlı kopya
const AD='gidak-1',DOSYA=["./", "manifest.webmanifest", "simge-180.png", "simge-192.png", "simge-512.png", "baloo-latin-1.woff2", "baloo-latin-ext-0.woff2"];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(AD).then(c=>c.addAll(DOSYA)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(a=>a.startsWith('gidak-')&&a!==AD).map(a=>caches.delete(a)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  const ara=()=>caches.match(e.request,{ignoreSearch:true});
  const ag=fetch(e.request).then(r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(AD).then(c=>c.put(e.request,k)))}return r});
  // ağ yavaşsa 3 saniye sonra kayıtlı kopyayı aç
  const bekle=new Promise(t=>setTimeout(t,3000)).then(ara).then(r=>r||ag);
  e.respondWith(Promise.race([ag,bekle]).catch(ara).then(r=>r||Response.error()))});
