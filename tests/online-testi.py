#!/usr/bin/env python3
"""Online oyun isim testi: iki sekme (ev sahibi + misafir) sahte bir odada oynar.

Gerçek Supabase kullanılmaz: sunucu ve kanallar MOCK içinde sahtelenir, oyunun kendi oda kodu çalışır. Denetlenen: düello başlığında aynı ismin iki tarafta görünmesi,
ekranda "undefined" yazısı ve sayfa hataları.

Kullanım: python3 -I tests/online-testi.py [--hızlı] [--kopma: yalnızca bağlantı kopması senaryoları]
"""
import os, sys, threading, functools, re
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HATA = []

MOCK = r"""([UID,NICK,USERS])=>{
 /* Sahte sunucu: supabase-v310.sql'deki oda işlemlerinin ve kanal izinlerinin aynısı. Bütün sekmeler tek kaydı (IndexedDB) paylaşır, kanallar BroadcastChannel'dır,
    bağlı olan sekme kanalın kilidini tutar (sekme kapanınca karşı taraf ayrıldığını görür). Oyunun oda kodu (js/sunucu.js) olduğu gibi çalışır.
    __cut: internet kesik. __gec: oda ve sıra isteklerine gecikme. __left(): __seen'deki üyeler için "bağlantı koptu", 9 sn beklemeden. */
 const OD=window.FA_SRV.__oda,now=()=>performance.timeOrigin+new Event("x").timeStamp,rid=()=>Math.random().toString(36).slice(2,10),bek=ms=>new Promise(r=>setTimeout(r,ms));
 const idb=new Promise((r,j)=>{const q=indexedDB.open("fa-sahte",1);q.onupgradeneeded=()=>q.result.createObjectStore("k");q.onsuccess=()=>r(q.result);q.onerror=()=>j(q.error)});
 const is=async f=>{const d=await idb;return new Promise((res,rej)=>{const t=d.transaction("k","readwrite"),o=t.objectStore("k"),g=o.get("s");let y;g.onsuccess=()=>{const s=g.result||{oda:{},sira:{},davet:{}};try{y=f(s);o.put(s,"s")}catch(e){rej(e);t.abort()}};t.oncomplete=()=>res(y)})};
 const say=(konu,ev,pl)=>{const b=new BroadcastChannel("k-"+konu);b.postMessage({ev,pl});b.close()};
 const hal=o=>({id:o.id,kod:o.kod,mod:o.mod,oto:o.oto,durum:o.durum,sahip:o.sahip,ep:o.ep,sifreli:!!o.sifre,uye:o.uye.map(u=>({n:u.n,u:u.u,ad:USERS[u.u]||"Oyuncu",d:u.d,t:u.tes||0}))});
 const ISL=S=>{const n=now(),duy=[],ben=o=>o.uye.find(u=>u.u===UID),d=o=>duy.push(o.id),odam=id=>S.oda[id],
   sira=o=>{const L=o.uye.filter(u=>u.d=="var").sort((a,b)=>(b.nb>n-12e3)-(a.nb>n-12e3)||a.n-b.n);return L.length?L[0].n:0},
   cik=(o,u)=>{u.d="cikti";const y=sira(o);if(!y||o.durum=="lobi"&&o.sahip==u.n)o.durum="bitti";else if(o.sahip==u.n){o.sahip=y;o.ep++}d(o)},
   ayril=(uid,h)=>Object.values(S.oda).forEach(o=>{const u=o.uye.find(x=>x.u===uid&&x.d=="var");if(u&&o.durum!="bitti"&&o.id!==h)cik(o,u)}),
   kur=(uid,mod,sur,sif,oto)=>{const o={id:crypto.randomUUID(),kod:rid().replace(/[^a-z2-9]|[ilo]/g,"a").padEnd(5,"k").slice(0,5),mod,surum:sur,sifre:sif,oto,durum:"lobi",sahip:1,ep:1,uye:[{n:1,u:uid,d:"var",nb:n}]};S.oda[o.id]=o;return o};
  return{duy,
   oda_ac(a){delete S.sira[UID];ayril(UID);return{...hal(kur(UID,a.p_mod,a.p_surum,a.p_sifre||"",false)),ben:1}},
   oda_gir(a){const o=Object.values(S.oda).find(o=>o.kod===String(a.p_kod).toLowerCase()&&o.durum!="bitti");if(!o)return{hata:"yok"};if(o.surum!==a.p_surum)return{hata:"surum",surum:o.surum};let u=ben(o);
    if(u){if(u.d=="atildi")return{hata:"atildi"};if(u.tes)return{hata:"teslim"};if(u.d=="cikti"&&o.durum=="lobi"&&o.uye.filter(x=>x.d=="var").length>=o.mod)return{hata:"dolu"};
     if(o.durum=="oyun"&&o.sahip==u.n){const y=o.uye.find(x=>x.n!=u.n&&x.d=="var"&&x.nb>n-12e3);if(!y){o.durum="bitti";return{hata:"yok"}}o.sahip=y.n;o.ep++}u.d="var";u.nb=n}
    else{if(o.durum!="lobi")return{hata:"basladi"};if(o.oto)return{hata:"yok"};if(o.sifre&&!S.davet[o.id+UID]){if(!a.p_sifre)return{hata:"sifre_gerek"};if(a.p_sifre!==o.sifre)return{hata:"sifre"}}
     o.uye.forEach(x=>{if(x.d=="var"&&x.n!=o.sahip&&x.nb<n-2e4)x.d="cikti"});if(o.uye.filter(x=>x.d=="var").length>=o.mod)return{hata:"dolu"};u={n:Math.max(...o.uye.map(x=>x.n))+1,u:UID,d:"var",nb:n};o.uye.push(u)}
    delete S.sira[UID];ayril(UID,o.id);d(o);return{...hal(o),ben:u.n}},
   oda_nabiz(a){const o=odam(a.p_oda),u=o&&ben(o);if(!u||u.d!="var")return{hata:u?u.d:"yok"};u.nb=n;return{...hal(o),ben:u.n}},
   oda_cik(a){const o=odam(a.p_oda),u=o&&ben(o);if(u&&u.d=="var")cik(o,u);return null},
   oda_teslim(a){const o=odam(a.p_oda),u=o&&ben(o);if(!u)return false;if(u.tes)return true;if(o.durum!="oyun"||u.d!="var")return false;u.tes=a.p_erken?2:1;cik(o,u);return true},
   oda_basla(a){const o=odam(a.p_oda),u=o&&ben(o);if(!u||o.durum!="lobi"||o.sahip!=u.n||u.d!="var")return false;o.durum="oyun";d(o);return true},
   oda_devral(a){const o=odam(a.p_oda),u=o&&ben(o);if(!u||u.d!="var"||o.durum!="oyun")return{hata:"yok"};const s=o.uye.find(x=>x.n==o.sahip);if(o.ep===a.p_ep&&o.sahip!=u.n&&(s.d!="var"||s.nb<n-9e3)){o.sahip=u.n;o.ep++;u.nb=n;d(o)}return{...hal(o),ben:u.n}},
   es_ara(a){const s=S.sira[UID];if(s&&s.oda){delete S.sira[UID];const o=odam(s.oda),u=o&&ben(o);if(u&&u.d=="var"&&o.durum!="bitti"&&s.mod==a.p_mod&&s.nb>n-3e4)return{...hal(o),ben:u.n}}
    const e=S.sira[UID];S.sira[UID]={u:UID,mod:a.p_mod,surum:a.p_surum,ok:!!a.p_onay,nb:n,g:!e||e.nb<n-1e4||e.mod!=a.p_mod?n:e.g};
    const g=Object.values(S.sira).filter(x=>x.mod==a.p_mod&&x.surum===a.p_surum&&!x.oda&&x.nb>n-7e3).sort((x,y)=>x.g-y.g).slice(0,a.p_mod),k=g.length,var_=g.some(x=>x.u===UID);
    if(var_&&(k==a.p_mod||k>=2&&g.every(x=>x.ok))){g.forEach(x=>ayril(x.u));const o=kur(g[0].u,a.p_mod==4?4:k==3?3:2,a.p_surum,"",true);g.slice(1).forEach((x,i)=>o.uye.push({n:i+2,u:x.u,d:"var",nb:n}));g.forEach(x=>{if(x.u===UID)delete S.sira[UID];else{x.oda=o.id;x.nb=n}});return{...hal(o),ben:g.findIndex(x=>x.u===UID)+1}}
    if(k<2)S.sira[UID].ok=false;return{bekle:(var_?g:[S.sira[UID]]).map(x=>({u:x.u,ad:USERS[x.u],ok:x.ok,y:Math.round(n-x.g)}))}},
   es_cik(){delete S.sira[UID];return null},
   davet_gonder(a){S.davet[a.p_oda+a.p_kime]=UID;const o=odam(a.p_oda);duy.push(["kisi:"+a.p_kime,"k",{t:"inv",by:UID,nick:NICK,oda:o.id,code:o.kod}]);return true},
   davet_yanit(a){const g=S.davet[a.p_oda+UID];if(g)duy.push(["kisi:"+g,"k",{t:"invr",by:UID,nick:NICK,ok:!!a.p_kabul,why:a.p_neden||""}]);return null},
   arkadas_haber(){return null},
   izin(a){const m=/^oda:(.+):(\d+):(\d+)$/.exec(a.konu);if(a.konu==="kisi:"+UID)return{oku:1,yaz:0};if(!m)return{oku:0,yaz:0};const o=odam(m[1]),u=o&&ben(o);if(!u||u.d!="var"||o.durum=="bitti")return{oku:0,yaz:0};return{oku:u.n==m[2]||u.n==m[3]||m[2]+m[3]=="00",yaz:u.n==m[2]&&m[3]!="0"&&m[2]!=m[3]}}}};
 const cag=async(f,a)=>{const[y,duy]=await is(S=>{const h=ISL(S);if(!h[f])throw new Error("bilinmeyen işlem "+f);const y=h[f](a||{}),L=h.duy.map(x=>Array.isArray(x)?x:["oda:"+x+":0:0","d",{ep:S.oda[x].ep,durum:S.oda[x].durum}]);return[y,L]});duy.forEach(x=>say(...x));if(y&&y.ben&&f!="oda_nabiz")window.__me=String(y.ben);return y};
 window.__seen=new Set();const KN=window.__kn=new Set();window.__left=()=>KN.forEach(k=>{if(k.o.var&&__seen.has(k.g))k.o.var(k.g,-1,0)});
 OD.uid=async()=>UID;OD.rpc=async(f,a)=>{if(window.__cut)throw new TypeError("Failed to fetch");if(window.__gec&&/es_ara|oda_gir|oda_ac/.test(f))await bek(__gec);return cag(f,a)};OD.son=(f,a)=>{window.__cut||cag(f,a).catch(()=>{})};
 OD.kanal=async(konu,o)=>{if(window.__cut)throw new Error("ag");const iz=await cag("izin",{konu});if(!iz.oku)throw new Error("izin yok: "+konu);const bc=new BroadcastChannel("k-"+konu),g=konu.split(":")[2],k={o,g,konu};KN.add(k);if(o.var)__seen.add(g);let bit=0,birak=null;
  const bakan=new Set(),izle=ad=>{if(bakan.has(ad))return;bakan.add(ad);o.var(g,1);navigator.locks.request(ad,()=>{if(!bit&&!window.__cut)o.var(g,-1)})},kilit="v-"+konu+"-"+rid();
  bc.onmessage=e=>{if(bit||window.__cut)return;const p=e.data;if(p.ev=="?"){if(o.iz)bc.postMessage({ev:"+",pl:kilit})}else if(p.ev=="+"){if(o.var)izle(p.pl)}else o.al&&o.al(p.ev,p.pl)};
  if(o.iz)await new Promise(r=>navigator.locks.request(kilit,()=>{r();return new Promise(b=>birak=b)}));if(o.iz)bc.postMessage({ev:"+",pl:kilit});if(o.var)bc.postMessage({ev:"?"});setTimeout(()=>o.ac&&o.ac(),0);
  return{hazir:()=>true,yolla(ev,pl){if(!window.__cut&&iz.yaz){(window.__gid=window.__gid||[]).push([konu,pl]);if(__gid.length>4e3)__gid.shift();bc.postMessage({ev,pl})}},kapat(){if(bit)return;bit=1;KN.delete(k);birak&&birak();bc.close()}}};
 const D={"settings/main":{open:true,need:false}};
 Object.keys(USERS).forEach(u=>{D["players/"+u]={nick:USERS[u]};D["approved/"+u]={ok:true,nick:USERS[u]}});
 const snap=(id,d)=>({id,exists:d!=null,data:()=>d});
 const db={doc(p){return{async get(){return snap(p,D[p])},async set(d){D[p]=d},async update(d){D[p]=d},async delete(){delete D[p]},onSnapshot(cb){cb(snap(p,D[p]));return()=>{}}}},
  collection(){return{async get(){return{docs:[]}},onSnapshot(){return()=>{}}}}};
 const user={async id(){return UID},async me(){return{name:NICK,isOwner:false}},async profiles(){return{}}};
 const US=window.FA_SRV.use;window.FA_SRV.use=async n=>n=="db"?db:n=="user"?user:US(n);
 window.FA_SRV.__supa.session=async()=>({user:{id:UID,email:"x@x"}});
 const S=window.FA_SRV.__supa;window.__mj=[];window.__rp=[];S.matchJoin=async(mid,ids)=>{__mj.push([mid,ids]);return true};
 S.reportMatch=S.reportMatch4=async(mid,ids,gone)=>{__rp.push([mid,ids,gone]);return{applied:false}};S.matchResult=async()=>null;S.matchOpen=async()=>false;S.matchClose=async()=>null;
 try{localStorage.setItem("fa_nick",NICK);localStorage.setItem("sb-test-auth-token","0123456789")}catch(e){}}"""

# Rastgele oynayan tıklayıcı + gözlemci: düello başlıkları ve görünür "undefined" yazıları
OYNA = r"""()=>{window.__vs=new Set();window.__und=new Set();
 new MutationObserver(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(!n.nodeValue.includes('undefined'))continue;const e=n.parentElement;if(!e||/SCRIPT|STYLE/.test(e.tagName)||!e.checkVisibility())continue;__und.add(e.outerHTML.replace(/<svg.*?<\/svg>/g,'').slice(0,160))}}).observe(document.body,{subtree:true,childList:true,characterData:true});
 setInterval(()=>{const vis=e=>e.offsetParent&&e.getBoundingClientRect().width>0;
  {const a=[...document.querySelectorAll('.arp button:not(.al)')];if(a.length&&!document.querySelector('.arp button.on'))a[Math.random()*a.length|0].click()}
  ['jrnd','jgo'].forEach(i=>{const e=document.getElementById(i);e&&vis(e)&&e.click()});
  const q=document.querySelector('#q');if(q&&q.style.display!='none'){const c=q.querySelector('.sq-fz'),v=[...q.querySelectorAll('.vs .vn')].map(x=>x.textContent.trim());if(v.length)__vs.add(JSON.stringify([c?c.textContent.trim():'',v]))}
  const o=[...document.querySelectorAll('#q button')].filter(vis).filter(b=>!b.disabled);if(o.length){o[Math.floor(Math.random()*o.length)].click();return}
  let r=[...document.querySelectorAll('svg path.can')];if(!r.length)r=[...document.querySelectorAll('svg path[data-i], svg [data-r]')];
  if(r.length)r[Math.floor(Math.random()*r.length)].dispatchEvent(new MouseEvent('click',{bubbles:true}))},700)}"""


def bad(m):
    HATA.append(m); print("  HATA:", m)


def yavas(M):
    """MOCK'un bağlantısı bozulabilen hali. Sayfada: __GEC tek yön gecikme (ms, sıra bozulmaz), __KAY kayıp olasılığı, __cut tam kopma, __SAY giden ileti türleri"""
    a = "yolla(ev,pl){if(!window.__cut&&iz.yaz){"; assert M.count(a) == 1
    M = M.replace(a, "yolla(ev,pl){if(window.__SAY)__SAY.push(pl&&pl.t);if(window.__KAY&&!window.__ic&&Math.random()<__KAY)return;if(window.__GEC&&!window.__ic){const t=Math.max(window.__ot||0,Date.now()+__GEC);window.__ot=t;setTimeout(()=>{window.__ic=1;try{this.yolla(ev,pl)}finally{window.__ic=0}},t-Date.now());return}if(!window.__cut&&iz.yaz){")
    a = "bc.onmessage=e=>{if(bit||window.__cut)return;const p=e.data;"; assert M.count(a) == 1
    M = M.replace(a, "const G=e=>{if(bit||window.__cut)return;const p=e.data;"); i = M.index("const G=e=>"); s = "o.al&&o.al(p.ev,p.pl)};"; j = M.index(s, i) + len(s)
    return M[:j] + "bc.onmessage=e=>{const oz=e.data.ev!='?'&&e.data.ev!='+';if(oz&&window.__KAY&&Math.random()<__KAY)return;if(!window.__GEC||!oz)return G(e);const t=Math.max(window.__it||0,Date.now()+__GEC);window.__it=t;setTimeout(()=>G(e),t-Date.now())};" + M[j:]


def serve():
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    s = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=KOK))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def menu_tikla(p, metin):
    ok = p.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')));if(x){x.click();return true}return false}", metin)
    if not ok:
        bad("düğme bulunamadı: " + metin)
    p.wait_for_timeout(1200)


def oyun(b, url, m4, sure, kopan=None):
    ad = ("2v2" if m4 else "3 kişilik") + (", %s bağlantısı kopuyor" % kopan if kopan else "")
    print("[%s online, %d sn]" % (ad, sure))
    ctx = b.new_context(viewport={"width": 900, "height": 700})
    U = {"u-ev": "Ali", "u-mis": "Emre"}
    sayfalar = []
    for uid, nick in U.items():
        p = ctx.new_page()
        p.on("pageerror", lambda e, n=nick: 'accounts.google.com' in (e.stack or '') or bad("%s sayfa hatası: %s" % (n, e)))
        p.goto(url); p.wait_for_timeout(2500)
        p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove())")
        p.evaluate(MOCK, [uid, nick, U])
        p.evaluate("()=>OLH.open()"); p.wait_for_timeout(1500)
        sayfalar.append(p)
    h, g = sayfalar
    menu_tikla(h, "Oda Kur"); menu_tikla(h, "Takım Savaşı" if m4 else "3 Kişilik"); menu_tikla(h, "Odayı Aç")
    h.wait_for_timeout(1000)
    kod = h.evaluate("()=>{const e=document.querySelector('#menu .code');return e?e.textContent.trim().toLowerCase():''}")
    if not re.fullmatch(r"[a-z0-9]{5}", kod or ""):
        bad("oda kodu okunamadı"); ctx.close(); return
    g.evaluate("c=>OLH.join(c,'')", kod); g.wait_for_timeout(4000)
    menu_tikla(h, "Oyunu Başlat")
    h.evaluate("()=>{const b=document.querySelector('#tmbq button');b&&b.click()}")
    h.wait_for_timeout(3000)
    for p in sayfalar:
        p.evaluate(OYNA)
    if kopan:
        # Ortada 15 sn bağlantı kesilir; diğer taraf onu "ayrıldı" görür
        h.wait_for_timeout(sure * 400)
        # Bütün jokerler kullanılmış sayılır; kopmadan sonra geri gelmemeli
        h.evaluate("()=>{JK.forEach(a=>a.fill(0));OLH.snap()}"); h.wait_for_timeout(5000)
        k, o = (h, g) if kopan == "ev sahibi" else (g, h)
        k.evaluate("()=>window.__cut=true"); o.evaluate("()=>__left()")
        k.wait_for_timeout(15000)
        k.evaluate("()=>window.__cut=false")
        h.wait_for_timeout(sure * 600)
        DURUM = "()=>({on:OL.on,g:OL.g,ph,round,ad:NM.map(String),bot:BOT.slice(),jk:OL.g?Object.values(GMJ).reduce((a,b)=>a+(+b||0),0):JK.slice(0,4).reduce((a,x)=>a+x.reduce((u,v)=>u+(+v||0),0),0)})"
        d = [p.evaluate(DURUM) for p in sayfalar]
        if (d[0]["ph"], d[0]["round"]) != (d[1]["ph"], d[1]["round"]):
            # Savaş aşaması tam bu anda başlamış olabilir: misafir yeni aşamayı "Savaş başlıyor" duyurusundan sonra (~3 sn) öğrenir
            h.wait_for_timeout(6000)
            d = [p.evaluate(DURUM) for p in sayfalar]
        print("  kopma sonrası:", d)
        if sum(1 for x in d if x["on"] and not x["g"]) != 1 or sum(1 for x in d if x["on"] and x["g"]) != 1:
            bad("kopmadan sonra tek ev sahibi + tek misafir yok: %s" % d)
        for x, diger in ((d[0], "Emre"), (d[1], "Ali")):
            if diger not in x["ad"] or x["bot"][x["ad"].index(diger)]:
                bad("kopmadan sonra %s oyuncu olarak geri gelmedi: %s" % (diger, x))
        for x, kim in zip(d, ("Ali", "Emre")):
            if x["jk"]:
                bad("kopmadan sonra %s ekranında kullanılmış jokerler geri geldi (%d)" % (kim, x["jk"]))
        if (d[0]["ph"], d[0]["round"]) != (d[1]["ph"], d[1]["round"]):
            bad("kopmadan sonra iki ekran farklı oyunda: %s" % d)
    else:
        h.wait_for_timeout(sure * 1000)
    for p, kim in ((h, "ev sahibi"), (g, "misafir")):
        st = p.evaluate("()=>({ph,round,vs:[...__vs].map(x=>JSON.parse(x)),und:[...__und]})")
        if st["ph"] not in ("setup", "war", "end"):
            bad("%s: oyun başlamadı (ph=%r)" % (kim, st["ph"]))
        for u in st["und"]:
            bad("%s: ekranda undefined: %s" % (kim, u))
        for v in st["vs"]:
            if len(v[1]) != len(set(v[1])):
                bad("%s: soru başlığında aynı isim birden çok kez: %s" % (kim, v))
        print("  %s: %d farklı soru başlığı, tur %s, %s" % (kim, len(st["vs"]), st["round"], st["ph"]))
    # Maç kimliği: iki ekran da maç başında aynı kimlikle tek katılım kaydı bırakmalı
    mj = [p.evaluate("()=>__mj") for p in sayfalar]
    mids = {x[0] for k in mj for x in k}
    print("  maç kimliği:", mids, "katılım kaydı:", [len(k) for k in mj])
    if len(mids) != 1 or any(len(k) != 1 for k in mj):
        bad("maç kimliği iki ekranda tek ve aynı değil: %s" % mj)
    for k, kim in zip(mj, ("ev sahibi", "misafir")):
        if k and {x for x in k[0][1] if x} != set(U):
            bad("%s: katılım listesi yanlış: %s" % (kim, k[0][1]))
    if not m4 and not kopan and len(mids) == 1:
        # maç yarıda kesilir, oyundaki gibi önde olan kazanır. Konukta sonuç ekranı açıksa bitiş onun kapanmasını bekler (harAc, en çok 5 sn)
        h.evaluate("()=>{const sc=[0,1,2].map(SC),m=Math.max(...sc);showEnd(sc.indexOf(m),m,false)}")
        for _ in range(48):
            h.wait_for_timeout(250)
            if all(p.evaluate("()=>__rp.length") for p in sayfalar):
                break
        rp = [p.evaluate("()=>__rp") for p in sayfalar]
        print("  maç sonu raporu:", [k[0][0] if k else None for k in rp])
        for k, kim in zip(rp, ("ev sahibi", "misafir")):
            if not k or k[0][0] not in mids or {x for x in k[0][1] if x} != set(U):
                bad("%s: maç sonu raporu katılım kimliğiyle eşleşmiyor: %s" % (kim, k))
    ctx.close()


def main():
    sure = 120 if "--hızlı" in sys.argv else 240
    srv = serve()
    url = "http://127.0.0.1:%d/index.html" % srv.server_address[1]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else pw.chromium.launch()
        for m4 in ((False, True) if "--kopma" not in sys.argv else ()):
            oyun(b, url, m4, sure)
        for m4 in (True, False):
            for kopan in ("ev sahibi", "misafir"):
                oyun(b, url, m4, sure, kopan)
        b.close()
    srv.shutdown()
    print("SONUÇ:", "BAŞARISIZ (%d)" % len(HATA) if HATA else "TAMAM")
    sys.exit(1 if HATA else 0)


if __name__ == "__main__":
    main()
