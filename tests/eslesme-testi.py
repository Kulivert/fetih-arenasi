#!/usr/bin/env python3
"""Hızlı eşleşme, odadan çıkış ve "Oturuma Devam Et" testi (sahte oda, gerçek Supabase kullanılmaz).

Her sekme ayrı telefon gibidir: kendi oturum kaydı ve kendi saati vardır.
Kullanım: python3 -I tests/eslesme-testi.py [senaryo numaraları] [--kok KLASÖR]
"""
import os, re, sys
A = sys.argv[1:]; KOK2 = None
if "--kok" in A:
    i = A.index("--kok"); KOK2 = A[i + 1]; del A[i:i + 2]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "online-testi.py")
exec(open(F, encoding="utf-8").read().split("def oyun(")[0].replace("__file__", repr(F)))
if KOK2: KOK = KOK2
SEC = [int(x) for x in A if x.isdigit()] or list(range(1, 13))
AYRI = """k=>{const s=window.__kay={},g=Storage.prototype.getItem,p=Storage.prototype.setItem,r=Storage.prototype.removeItem;
 Storage.prototype.getItem=function(a){return a=='fa_sess'?(s[a]??null):g.call(this,a)};Storage.prototype.setItem=function(a,v){a=='fa_sess'?s[a]=String(v):p.call(this,a,v)};Storage.prototype.removeItem=function(a){a=='fa_sess'?delete s[a]:r.call(this,a)};
 const d=Date.now.bind(Date);Date.now=()=>d()+k}"""
U = {"u-a": "Ali", "u-b": "Berk", "u-c": "Cem", "u-d": "Deniz"}


def ac(b, n, sapma=(0, 0, 0, 0)):
    ctx = b.new_context(viewport={"width": 900, "height": 430}); P = []
    ctx.add_init_script("try{localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')}catch(e){}")
    for (uid, nick), k in list(zip(U.items(), sapma))[:n]:
        p = ctx.new_page()
        p.on("pageerror", lambda e, a=nick: 'accounts.google.com' in (e.stack or '') or bad("%s sayfa hatası: %s" % (a, e)))
        p.goto(URL, wait_until="load"); p.wait_for_function("()=>window.FA_SRV&&typeof OLH!='undefined'&&document.getElementById('menu')", timeout=20000); p.wait_for_timeout(700)
        p.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo,#gir').forEach(e=>e.remove())}")
        p.evaluate(MOCK, [uid, nick, U]); p.evaluate(AYRI, k); P.append(p)
    return ctx, P


D = """()=>{const q=document.querySelector('#qcd'),m=document.getElementById('menu');return{ad:[...document.querySelectorAll('.san-r .san:not(.bos) b')].map(x=>x.textContent),sn:q&&q.querySelector('.qn')?+q.querySelector('.qn').textContent:null,
 bas:(document.querySelector('#menu h1,#menu h2,#menu .wt b')||{}).textContent||'',yazi:m.style.display=='none'?'':m.innerText,mac:document.body.classList.contains('ing')&&m.style.display=='none',on:!!OL.on,g:!!OL.g,ph:typeof ph=='undefined'?'':ph,dev:!!document.querySelector('#menu [data-k="res"]'),gst:!!document.querySelector('.cfm.gst')}}"""
d = lambda p: p.evaluate(D)


def sira(p, m4=False):
    p.evaluate("()=>{OLH.open()}"); p.wait_for_selector('#menu [data-a="q3"]', timeout=9000)
    p.evaluate("k=>document.querySelector('#menu [data-a=\"'+k+'\"]').click()", "q4" if m4 else "q3")


def bekle(p, kosul, ms, ad):
    """koşul sağlanana dek bekler, geçen süreyi yazar; süre dolarsa hata"""
    t = 0
    while t <= ms:
        x = d(p)
        if kosul(x): print("   %s: %d ms" % (ad, t)); return x
        p.wait_for_timeout(100); t += 100
    bad("%s: %d ms içinde olmadı | %s" % (ad, ms, {k: v for k, v in d(p).items() if k != "yazi"})); return None


def dogru(k, ad):
    print("   " + ad + ": " + ("evet" if k else "HAYIR"))
    if not k: bad(ad)


iptal = lambda p: menu_hizli(p, "İptal")
def menu_hizli(p, t):
    if not p.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')));x&&x.click();return!!x}", t): bad("düğme yok: " + t)


def mac(P):
    """iki kişi eşleşir, ikisi de Hızlı Başla der; (oda sahibi, konuk) döner"""
    for p in P: sira(p)
    for p in P: bekle(p, lambda x: len(x["ad"]) == 2, 5000, "eşleşme görünür")
    for p in P: p.evaluate("()=>document.querySelector('#qok .hzb').click()")
    for p in P: p.wait_for_function("()=>document.body.classList.contains('ing')&&document.getElementById('menu').style.display=='none'&&OL.on&&(OL.g?OL.st:1)", timeout=25000)
    P[0].wait_for_timeout(1500)
    for p in P: p.evaluate("()=>{document.querySelectorAll('.jsel').forEach(e=>e.remove());window.jsRet=null;try{jsClose()}catch(e){}}")
    h = [p for p in P if not d(p)["g"]]
    dogru(len(h) == 1, "tek oda sahibi var"); h = h[0]
    P[0].wait_for_timeout(2500)
    return h, [p for p in P if p is not h][0]


def s1(b):
    "telefon saatleri farklıyken iki ekranda süre birlikte azalır"
    for k in (15000, -40000):
        ctx, P = ac(b, 2, (0, k)); [sira(p) for p in P]
        [bekle(p, lambda x: x["sn"] is not None, 5000, "süre başlar") for p in P]
        P[0].wait_for_timeout(4000); x = [d(p)["sn"] for p in P]; P[0].wait_for_timeout(3000); y = [d(p)["sn"] for p in P]
        print("   saat farkı %d sn, süreler: %s sonra %s" % (k // 1000, x, y))
        dogru(None not in x + y and abs(x[0] - x[1]) <= 1 and abs(y[0] - y[1]) <= 1 and all(2 <= x[i] - y[i] <= 4 for i in (0, 1)), "süreler eşit ve ikisinde de azalıyor"); ctx.close()


def s2(b):
    "sıradan çıkan hemen silinir, yeniden girince hemen görünür ve süre baştan başlar"
    ctx, P = ac(b, 2); a, c = P; [sira(p) for p in P]; bekle(a, lambda x: len(x["ad"]) == 2, 5000, "ikisi görünür"); a.wait_for_timeout(6000)
    iptal(c); bekle(a, lambda x: len(x["ad"]) == 1 and x["sn"] is None, 2200, "çıkan silinir"); a.wait_for_timeout(2500)
    sira(c); bekle(a, lambda x: len(x["ad"]) == 2, 3000, "yeniden giren görünür"); a.wait_for_timeout(300); x = [d(p)["sn"] for p in P]; print("   süreler", x)
    dogru(None not in x and min(x) >= 17 and abs(x[0] - x[1]) <= 1, "süre ikisinde de baştan başladı")
    c.close(run_before_unload=False); bekle(a, lambda x: len(x["ad"]) == 1, 7000, "sayfasını kapatan silinir"); ctx.close()


def s3(b):
    "bağlanırken iptal eden sırada hayalet kalmaz"
    ctx, P = ac(b, 2); a, c = P; sira(a); c.evaluate("()=>{window.__gec=1500}"); sira(c); c.wait_for_timeout(400); iptal(c); g = 0
    for i in range(50): a.wait_for_timeout(100); g += len(d(a)["ad"]) > 1
    dogru(g == 0, "iptal eden karşı ekranda hiç görünmedi"); c.evaluate("()=>{window.__gec=0}"); sira(c); bekle(a, lambda x: len(x["ad"]) == 2, 3000, "sonra giren görünür"); ctx.close()


def s4(b):
    "oda sahibi çıkar: düğme çıkar, oyun hemen devredilir, sahibi geri döner"
    ctx, P = ac(b, 2); h, g = mac(P); yer = h.evaluate("()=>RG.map(r=>r.o).join('')")
    h.evaluate("()=>showMenu()"); dogru(d(h)["dev"], "oda sahibinde Oturuma Devam Et düğmesi var")
    bekle(g, lambda x: x["on"] and not x["g"], 3000, "oyun diğer oyuncuya devredilir"); h.wait_for_timeout(1500)
    h.evaluate("()=>document.querySelector('#menu [data-k=\"res\"]')?.click()"); bekle(h, lambda x: x["mac"] and x["g"], 9000, "oda sahibi oyuna döner"); h.wait_for_timeout(1500)
    dogru(g.evaluate("()=>RS().some(s=>OL.rem[s])"), "yeni oda sahibi döneni tanıdı")
    dogru(g.evaluate("()=>!!JSON.parse(__kay.fa_sess||'null')"), "yeni oda sahibinin oturumu kayıtlı")
    g.evaluate("()=>showMenu()"); dogru(d(g)["dev"], "yeni oda sahibi çıkınca düğme var"); bekle(h, lambda x: x["on"] and not x["g"], 3000, "oyun geri devredilir"); ctx.close()


def s5(b):
    "konuk çıkar ve hemen döner; herkes çıkarsa Google penceresi yerine açık bilgi görünür"
    ctx, P = ac(b, 2); h, g = mac(P); g.evaluate("()=>showMenu()"); dogru(d(g)["dev"], "konukta düğme var")
    h.wait_for_timeout(500); dogru(not h.evaluate("()=>!!JSON.parse(__kay.fa_sess||'null')"), "odada kimse kalmayınca sahibinin kaydı silinir")
    g.evaluate("()=>document.querySelector('#menu [data-k=\"res\"]')?.click()"); bekle(g, lambda x: x["mac"] and x["g"], 6000, "konuk oyuna döner"); h.wait_for_timeout(800)
    dogru(h.evaluate("()=>!!JSON.parse(__kay.fa_sess||'null')"), "konuk dönünce sahibinin kaydı yeniden yazılır")
    for p in (g, h): p.evaluate("()=>{const S=FA_SRV.__supa;S.isGuestEmail=()=>true;S.gHas=()=>false}")
    g.evaluate("()=>showMenu()"); h.wait_for_timeout(600); h.evaluate("()=>showMenu()"); dogru(not d(h)["dev"], "tek kalan sahibinde boş düğme yok")
    g.evaluate("()=>document.querySelector('#menu [data-k=\"res\"]')?.click()"); x = bekle(g, lambda x: "sona ermiş" in x["yazi"] or x["gst"], 26000, "sonuç bildirilir"); dogru(x and not x["gst"], "misafirden Google hesabı istenmedi")
    g.evaluate("()=>{window.__gec=1200;__kay.fa_sess=JSON.stringify({c:'zzzzz',pw:'',t:Date.now()});showMenu()}"); g.evaluate("()=>document.querySelector('#menu [data-k=\"res\"]').click()"); g.wait_for_function("()=>/Odaya bağlanılıyor/.test(document.getElementById('menu').innerText)"); menu_hizli(g, "Vazgeç"); g.wait_for_timeout(2500)
    dogru(not d(g)["on"] and g.evaluate("()=>document.getElementById('menu').classList.contains('mm')"), "bağlanırken Vazgeç ana menüye döndürür"); ctx.close()


def s6(b):
    "eşleşen oyunculardan biri oyun başlamadan ayrılır: kalanlar hemen sıraya döner"
    ctx, P = ac(b, 3)
    P[2].evaluate("()=>{const t=setInterval(()=>{if(OL.g&&OL.G){clearInterval(t);window.__cik=1;showMenu()}},20)}")
    for p in P: sira(p); p.wait_for_timeout(300)
    P[2].wait_for_function("()=>window.__cik", timeout=15000)
    for p in P[:2]: bekle(p, lambda x: len(x["ad"]) == 2 and "Oyuncu Aranıyor".lower() in x["yazi"].lower() and not x["on"], 4000, "kalan oyuncu sırada")
    P[0].wait_for_timeout(2500); [dogru(len(d(p)["ad"]) == 2, "kalan iki oyuncu birbirini görüyor") for p in P[:2]]; P[0].wait_for_timeout(20000); [dogru(not d(p)["on"] and len(d(p)["ad"]) == 2, "20 sn sonra da sırada") for p in P[:2]]; ctx.close()


def s10(b):
    "eşleşen biri ayrılırken odaya geç bağlanan oyuncu da birkaç saniyede sıraya döner"
    for m4, gec in ((0, 600), (0, 2000), (1, 1200)):
        n = 4 if m4 else 3; ctx, P = ac(b, n); c = P[-1]
        c.evaluate("()=>{const t=setInterval(()=>{if(OL.g&&OL.G){clearInterval(t);window.__cik=1;showMenu()}},20)}")
        for p in P[:-1]: sira(p, m4); p.wait_for_timeout(400)
        for p in P[1:-1]: p.evaluate("k=>{window.__gec=k}", gec)
        sira(c, m4); c.wait_for_function("()=>window.__cik", timeout=15000)
        for p in P[1:-1]: p.evaluate("()=>{window.__gec=0}")
        for p in P[:-1]: bekle(p, lambda x: len(x["ad"]) == n - 1 and not x["on"], 5000, "gecikme %d, kalan oyuncu sırada" % gec)
        P[0].wait_for_timeout(13000); [dogru(not d(p)["on"] and len(d(p)["ad"]) == n - 1, "13 sn sonra da sırada") for p in P[:-1]]; ctx.close()


def s11(b):
    "oda sahibi oyunu kapatır ya da interneti kesilir; yavaş bağlantı oyuncuyu sıraya düşürmez"
    for ad, kod in (("kapattı", None), ("internet kesildi", "()=>{window.__cut=1}")):
        ctx, P = ac(b, 3); h = P[0]
        for p in P[:2]: sira(p); p.wait_for_timeout(400)
        for p in P[1:]: p.evaluate("()=>{window.__gec=1500}")
        sira(P[2]); h.wait_for_function("()=>document.querySelector('#menu').innerText&&!document.querySelector('#qcd')", timeout=9000); h.wait_for_timeout(700)
        h.evaluate(kod) if kod else h.close()
        for p in P[1:]: bekle(p, lambda x: "Sen" in x["ad"] and not x["on"] and len(x["ad"]) == 2, 9000, "%s, kalan oyuncu sırada" % ad)
        ctx.close()
    ctx, P = ac(b, 3); P[0].evaluate("()=>{window.__gec=2500}")
    for p in P: sira(p); p.wait_for_timeout(300)
    [bekle(p, lambda x: x["mac"], 20000, "yavaş bağlantıda maç yine başlar") for p in P]; ctx.close()


def s7(b):
    "özel odada çıkan hemen görünür"
    for m4 in (0, 1):
        ctx, P = ac(b, 3); h, g, k = P; h.evaluate("()=>{OLH.open()}"); h.wait_for_selector('#menu [data-a="mk"]'); menu_hizli(h, "Oda Kur"); h.wait_for_timeout(500); menu_hizli(h, "Takım Savaşı" if m4 else "3 Kişilik"); menu_hizli(h, "Odayı Aç"); h.wait_for_timeout(900)
        kod = h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
        for p in (g, k): p.evaluate("()=>{OLH.open()}"); p.wait_for_selector('#menu [data-a="mk"]')
        for p in (g, k): p.evaluate("c=>OLH.join(c,'')", kod); p.wait_for_function("()=>OL.g&&OL.G>0", timeout=9000)
        h.wait_for_timeout(700); var = lambda n: (lambda x: n in x["yazi"])
        dogru(all("Cem" in d(p)["yazi"] for p in (h, g)), "üçüncü oyuncu herkeste görünüyor"); k.evaluate("()=>showMenu()")
        for p, n in ((h, "sahibinde"), (g, "diğer konukta")): bekle(p, lambda x: "Cem" not in x["yazi"], 1000, "çıkan konuk %s silinir" % n)
        g.close(); bekle(h, lambda x: "Berk" not in x["yazi"], 1500, "sayfasını kapatan konuk silinir")
        k.evaluate("()=>{OLH.open()}"); k.wait_for_selector('#menu [data-a="mk"]')
        k.evaluate("c=>OLH.join(c,'')", kod); k.wait_for_function("()=>OL.g&&OL.G>0", timeout=9000)
        h.evaluate("()=>showMenu()"); bekle(k, lambda x: "ayrıldı" in x["yazi"], 1000, "sahibi çıkınca konuğa bildirilir"); ctx.close()


def s12(b):
    "odadan çıkıp hemen aynı odaya dönen oyuncu odada kalır (çıkış isteği yavaş giderken de)"
    for g in (0, 1200):
        ctx, P = ac(b, 2); h, k = P; h.evaluate("()=>{OLH.open()}"); h.wait_for_selector('#menu [data-a="mk"]'); menu_hizli(h, "Oda Kur"); h.wait_for_timeout(500); menu_hizli(h, "3 Kişilik"); menu_hizli(h, "Odayı Aç"); h.wait_for_timeout(900)
        kod = h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
        k.evaluate("()=>{OLH.open()}"); k.wait_for_selector('#menu [data-a="mk"]'); k.evaluate("c=>OLH.join(c,'')", kod); k.wait_for_function("()=>OL.g&&OL.G>0", timeout=9000); k.wait_for_timeout(600)
        k.evaluate("([g,c])=>{const O=FA_SRV.__oda,r=O.rpc;O.rpc=async(f,a)=>{if(f=='oda_cik')await new Promise(z=>window.setTimeout(z,g));return r(f,a)};showMenu();OLH.join(c,'')}", [g, kod])
        k.wait_for_timeout(8000); x = d(k)
        dogru(k.evaluate("()=>OL.on&&OL.g&&OL.G>0") and "Kapandı" not in x["yazi"], "çıkış %d ms gecikirken dönen oyuncu 8 sn sonra odada" % g); dogru("Berk" in d(h)["yazi"], "oda sahibi onu görüyor"); ctx.close()


def s8(b):
    "takım savaşı sırasında çıkan hemen silinir"
    ctx, P = ac(b, 3, (0, 9000, -9000)); [sira(p, True) for p in P]; [bekle(p, lambda x: len(x["ad"]) == 3, 5000, "üç oyuncu görünür") for p in P]
    x = [d(p)["sn"] for p in P]; print("   süreler", x); dogru(None not in x and max(x) - min(x) <= 1, "süre üçünde de aynı")
    iptal(P[0]); [bekle(p, lambda x: len(x["ad"]) == 2, 2200, "çıkan silinir") for p in P[1:]]; ctx.close()


def s9(b):
    "maç sürerken ad ya da bağlama penceresi açılmaz"
    ctx, P = ac(b, 2); h, g = mac(P); h.evaluate("()=>{const S=FA_SRV.__supa;S.gHas=()=>true;S.guestOwn=()=>false;S.googleBonus=async()=>null;S.session=async()=>({user:{id:'yok',email:'y@y',user_metadata:{}}});acChk()}"); h.wait_for_timeout(1500)
    dogru(not h.evaluate("()=>!!document.querySelector('#gir,#gacv')") and d(h)["mac"], "maç ekranı yerinde kaldı"); h.evaluate("()=>showMenu()"); h.wait_for_timeout(4500)
    dogru(h.evaluate("()=>!!document.querySelector('#gacv')"), "pencere menüde açıldı"); ctx.close()


s = serve(); URL = "http://127.0.0.1:%d/index.html" % s.server_address[1]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium" if os.path.isfile("/opt/pw-browsers/chromium") else None, args=["--no-sandbox"])
    for n in SEC:
        f = globals()["s%d" % n]; print("[%d] %s" % (n, f.__doc__))
        try: f(b)
        except Exception as e: bad("senaryo %d durdu: %s" % (n, str(e).split("\n")[0][:200]))
    b.close()
s.shutdown(); print("SONUÇ:", "TAMAM" if not HATA else "%d HATA" % len(HATA)); sys.exit(bool(HATA))
