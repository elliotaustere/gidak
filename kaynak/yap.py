# kaynak/oyun.html dosyasindan kok dizindeki uygulamayi uretir: python3 kaynak/yap.py
import re,json,pathlib
K=pathlib.Path(__file__).resolve().parent;O=str(K.parent)+'/'
out=(K/'yazi.css').read_text();fonts=sorted(set(re.findall(r'url\((baloo[^)]+)\)',out)))
s=(K/'oyun.html').read_text()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
s,k=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]+>','',s);assert k==1
r('user-scalable=no">','''user-scalable=no,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Gıdak!">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#a63224">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="simge-180.png">
<link rel="icon" href="simge-192.png">''')
r('<style>\n','<style>\n'+out)
r('</style>','''/* iPad durum çubuğu ve köşeleri */
#app{padding-top:calc(8px + env(safe-area-inset-top,0px));padding-bottom:calc(12px + env(safe-area-inset-bottom,0px));padding-left:calc(12px + env(safe-area-inset-left,0px));padding-right:calc(12px + env(safe-area-inset-right,0px))}
#logo{margin-top:env(safe-area-inset-top,0px)}#tools{margin-top:env(safe-area-inset-top,0px);margin-right:env(safe-area-inset-right,0px)}#bS{margin-bottom:env(safe-area-inset-bottom,0px)}
</style>''')
r('</body>','<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>\n</body>')
open(O+'index.html','w').write(s)
json.dump({"name":"Gıdak!","short_name":"Gıdak!","lang":"tr","start_url":"./","scope":"./","display":"standalone","background_color":"#8fd0ee","theme_color":"#a63224","icons":[{"src":f"simge-{z}.png","sizes":f"{z}x{z}","type":"image/png"} for z in(192,512)]},open(O+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(O+'sw.js','w').write('''// internetsiz çalışma: önce ağdan taze sürüm, olmazsa kayıtlı kopya
const AD='gidak-1',DOSYA='''+json.dumps(['./','manifest.webmanifest','simge-180.png','simge-192.png','simge-512.png']+fonts)+''';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(AD).then(c=>c.addAll(DOSYA)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(a=>a.startsWith('gidak-')&&a!==AD).map(a=>caches.delete(a)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  const ara=()=>caches.match(e.request,{ignoreSearch:true});
  const ag=fetch(e.request).then(r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(AD).then(c=>c.put(e.request,k)))}return r});
  // ağ yavaşsa 3 saniye sonra kayıtlı kopyayı aç
  const bekle=new Promise(t=>setTimeout(t,3000)).then(ara).then(r=>r||ag);
  e.respondWith(Promise.race([ag,bekle]).catch(ara).then(r=>r||Response.error()))});
''')
open(O+'.nojekyll','w').close()
