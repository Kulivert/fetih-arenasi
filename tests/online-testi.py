#!/usr/bin/env python3
"""Online oyun isim testi: iki sekme (ev sahibi + misafir) sahte bir odada oynar.

Gerçek Supabase kullanılmaz. Oda, veritabanı ve kullanıcı, BroadcastChannel ile
sahtelenir. Denetlenen: düello başlığında aynı ismin iki tarafta görünmesi,
ekranda "undefined" yazısı ve sayfa hataları.

Kullanım: python3 -I tests/online-testi.py [--hızlı] [--kopma: yalnızca bağlantı kopması senaryoları]
"""
import os, sys, threading, functools, re
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HATA = []

MOCK = r"""([UID,NICK,USERS])=>{
 const rid=()=>Math.random().toString(36).slice(2,10);
 const room={async join(name){const peer=rid(),H=[],P=[],bc=new BroadcastChannel("r-"+name);window.__seen=new Set();window.__me=peer;
  window.__left=()=>[...__seen].filter(x=>x!==peer).forEach(x=>P.forEach(f=>{try{f({left:[{peer:x}],joined:[]})}catch(e){console.error(e)}}));
  bc.onmessage=e=>{if(window.__cut)return;const p=e.data;__seen.add(p.peer);const ns=x=>window.netSafe?netSafe(x):x;H.forEach(f=>{try{f({data:ns(p.data),peer:ns(p.peer),by:ns(p.by),isMe:false,sameTab:false})}catch(x){console.error(x)}})};
  return{peer,async emit(t,data){if(!window.__cut)bc.postMessage({data,peer,by:UID});const d2=window.netSafe?netSafe(data):data;H.forEach(f=>{try{f({data:d2,peer,by:UID,isMe:true,sameTab:true})}catch(x){console.error(x)}})},
   on(t,fn){H.push(fn);return()=>{const i=H.indexOf(fn);if(i>=0)H.splice(i,1)}},onPeers(fn){P.push(fn);return()=>{const i=P.indexOf(fn);if(i>=0)P.splice(i,1)}},presence(){},leave(){bc.close()}}}};
 const D={"settings/main":{open:true,need:false}};
 Object.keys(USERS).forEach(u=>{D["players/"+u]={nick:USERS[u]};D["approved/"+u]={ok:true,nick:USERS[u]}});
 const snap=(id,d)=>({id,exists:d!=null,data:()=>d});
 const db={doc(p){return{async get(){return snap(p,D[p])},async set(d){D[p]=d},async update(d){D[p]=d},async delete(){delete D[p]},onSnapshot(cb){cb(snap(p,D[p]));return()=>{}}}},
  collection(){return{async get(){return{docs:[]}},onSnapshot(){return()=>{}}}}};
 const user={async id(){return UID},async me(){return{name:NICK,isOwner:false}},async profiles(){return{}}};
 window.FA_SRV.use=async n=>n=="db"?db:n=="user"?user:n=="room"?room:null;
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
        p.on("pageerror", lambda e, n=nick: bad("%s sayfa hatası: %s" % (n, e)))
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
