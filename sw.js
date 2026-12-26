const V="fa-6.53-1734999";
/* Kurulum, dosyalardan biri bile indirilemezse başarısız olur: eski çalışan sürüm ve önbelleği yerinde kalır. Yalnızca bu oyunun (fa-) önbellekleri silinir. */
/* Bu dosya tools/surum.py ile üretilir, elle düzenleme. */
const PRE=["./", "index.html", "manifest.webmanifest", "icon-192.png", "apple-touch-icon.png", "data/bank.js?v=f2229b44de", "data/ferman.js?v=b6aedee7fc", "data/gir.js?v=16e7b56eb4", "data/giris.js?v=328d6b15c6", "data/img.js?v=881c37c57e", "data/img2.js?v=9743866133", "data/img3.js?v=fd3d224543", "data/img4.js?v=5a9744a006", "data/kart.js?v=2d2d0f0aa7", "data/mac_fetih.js?v=d0437e0de9", "data/mac_genisleme.js?v=391b8d76af", "data/mac_izleme.js?v=4dad1d7a73", "data/mac_son.js?v=ecc5abd214", "data/map22.js?v=779993b9bd", "data/menu.js?v=45088f98d2", "data/mus.js?v=e6f8412e0a", "data/plak.js?v=b9adde80fa", "data/snd.js?v=4061fdc685", "data/ter.js?v=a5b6a551f2", "data/yikik.js?v=b1b9de3a77", "data/yuz.js?v=e9c9110ae4", "vendor/supabase/supabase.js?v=8596965fe9", "css/oyun.css?v=c667568c2b", "js/cevrimici.js?v=73c84c81c7", "js/egitim.js?v=6159d9d930", "js/oyun.js?v=e184f32ae4", "js/rakip.js?v=9b24496f9c", "js/simgeler.js?v=937d443360", "js/sunucu.js?v=bfce7e5c01", "vendor/supabase/591.supabase.js"];
const isAsset=u=>/[?&]v=/.test(u.search)&&/\/(data|vendor|js|css)\//.test(u.pathname),KOK=new URL("./",location).pathname;
/* Adresteki ?v= dosyanın sha256 özetinin ilk 10 hanesidir: yarım ya da bozuk inen dosya önbelleğe alınmaz. */
const saglam=async(u,res)=>{const v=new URL(u).searchParams.get("v");if(!res||res.status!==200)return false;if(!v||!self.crypto||!crypto.subtle)return true;const h=new Uint8Array(await crypto.subtle.digest("SHA-256",await res.clone().arrayBuffer()));return Array.from(h,b=>b.toString(16).padStart(2,"0")).join("").startsWith(v)};
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>Promise.all(PRE.map(async p=>{
  const r=new Request(p,{cache:p==="./"||p==="index.html"?"no-cache":"default"}),as=isAsset(new URL(r.url));
  let res=as?await caches.match(r):null;if(res&&!await saglam(r.url,res))res=null;
  if(!res){res=await fetch(r);if(as&&!await saglam(r.url,res))res=await fetch(new Request(p,{cache:"reload"}))}
  if(!res||!res.ok||as&&!await saglam(r.url,res))throw new Error("sw:"+p);
  return c.put(r,res)}))).catch(err=>caches.delete(V).then(()=>{throw err})))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith("fa-")).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const put=(ad,res)=>{if(ad&&res&&res.status===200&&!res.redirected){const cp=res.clone(),u=new URL(ad.url||ad,location);(isAsset(u)?saglam(u,cp):Promise.resolve(true)).then(ok=>ok&&caches.open(V).then(c=>c.put(ad,cp))).catch(()=>{})}return res};
self.addEventListener("fetch",e=>{const r=e.request,u=new URL(r.url);
  if(r.method!=="GET"||u.origin!==location.origin||u.pathname.endsWith("/version.json"))return;
  if(isAsset(u)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>put(r,res))));return}
  /* Oyunun sayfası adresindeki sorguya bakılmadan tek kayıtta tutulur. Sorgulu başka adresler önbelleğe hiç yazılmaz. */
  const ana=u.pathname===KOK||u.pathname===KOK+"index.html",nav=ana||r.mode==="navigate",ad=ana?"index.html":u.search?null:r;
  e.respondWith(new Promise(ok=>{let d=0;const use=x=>{if(!d&&x){d=1;ok(x)}};
    const fb=()=>caches.match(ad||r).then(m=>m||(nav?caches.match("index.html"):null));
    const net=fetch(r,{cache:"no-cache"}).then(res=>{put(ad,res);use(res)}).catch(()=>fb().then(m=>{if(m)use(m);else if(!d){d=1;ok(Response.error())}}).catch(()=>{}));
    setTimeout(()=>{if(!d)fb().then(use).catch(()=>{})},3500);
    e.waitUntil(net)}))});
