const V="fa-6.34-1692394";
/* Kurulum, dosyalardan biri bile indirilemezse başarısız olur: eski çalışan sürüm ve önbelleği yerinde kalır. Yalnızca bu oyunun (fa-) önbellekleri silinir. */
/* Bu dosya tools/surum.py ile üretilir, elle düzenleme. */
const PRE=["./", "index.html", "manifest.webmanifest", "icon-192.png", "apple-touch-icon.png", "data/bank.js?v=f2229b44de", "data/ferman.js?v=91bc1cd614", "data/gir.js?v=16e7b56eb4", "data/giris.js?v=328d6b15c6", "data/img.js?v=881c37c57e", "data/img2.js?v=9743866133", "data/img3.js?v=f840d09fd1", "data/img4.js?v=42291dbbe0", "data/map22.js?v=779993b9bd", "data/menu.js?v=45088f98d2", "data/mus.js?v=3a9725afec", "data/plak.js?v=b9adde80fa", "data/snd.js?v=ce93be2338", "data/ter.js?v=a5b6a551f2", "vendor/supabase/supabase.js?v=8596965fe9", "css/oyun.css?v=2b975c7d79", "js/cevrimici.js?v=a432557a77", "js/egitim.js?v=80d019c949", "js/oyun.js?v=6816b93316", "js/rakip.js?v=87d14cd1fd", "js/simgeler.js?v=af5bb0c6c0", "js/sunucu.js?v=0559102421", "vendor/supabase/591.supabase.js"];
const isAsset=u=>/[?&]v=/.test(u.search)&&/\/(data|vendor|js|css)\//.test(u.pathname);
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>Promise.all(PRE.map(p=>{
  const r=new Request(p,{cache:p==="./"||p==="index.html"?"no-cache":"default"});
  return (isAsset(new URL(r.url))?caches.match(r):Promise.resolve(null)).then(m=>m||fetch(r)).then(res=>{if(!res||!res.ok)throw new Error("sw:"+p);return c.put(r,res)})}))).catch(err=>caches.delete(V).then(()=>{throw err})))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith("fa-")).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const put=(r,res)=>{if(res&&res.status===200){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp)).catch(()=>{})}return res};
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);
  if(r.method!=="GET"||u.origin!==location.origin||u.pathname.endsWith("/version.json"))return;
  if(isAsset(u)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>put(r,res))));return}
  const nav=r.mode==="navigate"||/\/(index\.html)?$/.test(u.pathname);
  e.respondWith(new Promise(ok=>{let d=0;const use=x=>{if(!d&&x){d=1;ok(x)}};
    const fb=()=>caches.match(r,{ignoreSearch:nav}).then(m=>m||(nav?caches.match("index.html"):null));
    const net=fetch(r,{cache:"no-cache"}).then(res=>{put(r,res);use(res)}).catch(()=>fb().then(m=>{if(m)use(m);else if(!d){d=1;ok(Response.error())}}).catch(()=>{}));
    setTimeout(()=>{if(!d)fb().then(use).catch(()=>{})},3500);
    e.waitUntil(net)}))});
