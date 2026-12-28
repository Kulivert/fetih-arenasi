#!/usr/bin/env python3
"""Oyun testi: soru bankası denetimi + botlu oyun duman testi + çevrimdışı açılış + Android geri tuşu.
Kullanım: python3 -I tests/oyun-testi.py [--hızlı]
Masaüstü Chromium'da çalışır. Gerçek telefon ve online sunucu yerine geçmez.
"""
import functools, http.server, json, os, re, socket, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAST = "--hızlı" in sys.argv
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
SURE = 45 if FAST else 120  # botlu oyun başına saniye
HATA = []


def bad(msg):
    HATA.append(msg)
    print("  HATA:", msg)


def ok(msg):
    print("  tamam:", msg)


# ---------- 1. Soru bankası ----------
def load_data(name):
    t = open(os.path.join(ROOT, "data", name + ".js"), encoding="utf-8").read()
    pre = "(self.FA_D=self.FA_D||{})." + name + "="
    if not t.startswith(pre):
        raise ValueError(name + ".js beklenen biçimde başlamıyor")
    return json.loads(t[len(pre):].rstrip().rstrip(";"))


def bank_test():
    print("1. Soru bankası")
    b = load_data("bank")
    mc, num = b["mc"], b["num"]
    ids = [x["i"] for x in mc + num]
    if len(ids) != len(set(ids)):
        bad("tekrarlanan soru kimliği var: %d" % (len(ids) - len(set(ids))))
    for x in mc:
        w = x.get("w") or []
        if not x.get("q") or not str(x.get("a", "")).strip():
            bad("şıklı %s: soru ya da cevap boş" % x["i"])
        if len(w) != 3:
            bad("şıklı %s: %d yanlış şık (3 olmalı)" % (x["i"], len(w)))
        opts = [str(x["a"]).strip().casefold()] + [str(o).strip().casefold() for o in w]
        if len(set(opts)) != len(opts):
            bad("şıklı %s: aynı şık iki kez var" % x["i"])
        if x.get("d", 1) not in (1, 2, 3):
            bad("şıklı %s: geçersiz zorluk %r" % (x["i"], x.get("d")))
        if "(" in str(x["a"]) and not any("(" in str(o) for o in w):
            bad("şıklı %s: parantez yalnızca doğru cevapta, ipucu veriyor" % x["i"])
    for x in num:
        if not x.get("q") or not isinstance(x.get("a"), (int, float)):
            bad("sayı %s: soru boş ya da cevap sayı değil" % x["i"])
        if x.get("d", 1) not in (1, 2, 3):
            bad("sayı %s: geçersiz zorluk %r" % (x["i"], x.get("d")))
    if "'" in json.dumps(b, ensure_ascii=False):
        n = json.dumps(b, ensure_ascii=False).count("'")
        print("  bilgi: düz kesme işareti (') %d yerde geçiyor, kural ’" % n)
    ok("%d şıklı + %d sayı sorusu denetlendi" % (len(mc), len(num)))


# ---------- yerel sunucu ----------
def serve():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(Q, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, "http://127.0.0.1:%d/" % port


INIT = ("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');"
        "localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');")
# İnsan oyuncunun yerine rastgele seçim yapan basit tıklayıcı
CLICKER = r"""()=>{window.__fr=[];let n=0,t0=performance.now();(function L(t){n++;if(t-t0>=1000){__fr.push(n);n=0;t0=t}requestAnimationFrame(L)})(t0);
 window.__phs=new Set();window.__own=0;setInterval(()=>{try{__phs.add(ph+"/"+round);__own=Math.max(__own,RG.filter(r=>r.o>=0).length)}catch(e){}},500);
 setInterval(()=>{const vis=e=>e.offsetParent&&e.getBoundingClientRect().width>0;
  const o=[...document.querySelectorAll('#q button')].filter(vis);if(o.length){o[Math.floor(Math.random()*o.length)].click();return}
  const r=[...document.querySelectorAll('svg path[data-i], svg [data-r]')];if(r.length){r[Math.floor(Math.random()*r.length)].dispatchEvent(new MouseEvent('click',{bubbles:true}))}},1100)}"""


def start_js(m4):
    return ("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());"
            "M4REQ=%s;document.getElementById('menu').style.display='none';start();"
            "setTimeout(()=>{const a=document.querySelector('.arp button:not(.al)');a&&a.click();const r=document.getElementById('jrnd');r&&r.click();"
            "setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}") % ("true" if m4 else "false")


def game_test(b, url, m4):
    ad = "Takım Savaşı (2v2)" if m4 else "3 kişilik"
    print("2. Botlu oyun: %s, %d sn" % (ad, SURE))
    ctx = b.new_context(viewport={"width": 851, "height": 393}, has_touch=True)
    p = ctx.new_page(); errs = []
    p.on("pageerror", lambda e: 'accounts.google.com' in (e.stack or '') or errs.append(str(e)[:200]))
    p.add_init_script(INIT)
    p.goto(url); p.wait_for_timeout(2500)
    p.evaluate(start_js(m4)); p.wait_for_timeout(1500)
    if p.evaluate("()=>M4") != m4:
        bad("%s: mod açılmadı" % ad)
    p.evaluate(CLICKER)
    heap0 = p.evaluate("()=>performance.memory?performance.memory.usedJSHeapSize:0")
    p.wait_for_timeout(SURE * 1000)
    # İlk soru berabere biterse tahmin düellosu ~25 sn sürer: ilerleme yoksa 30 sn daha bekle (takılan oyun yine hata verir)
    try:
        p.wait_for_function("n=>__own>=n||[...__phs].some(x=>/^(war|over)/.test(x))", arg=max(3, SURE // 20), timeout=30000)
    except Exception:
        pass
    st = p.evaluate("()=>({own:__own,nrg:RG.length,ph:[...__phs],fr:__fr.slice().sort((a,b)=>a-b),heap:performance.memory?performance.memory.usedJSHeapSize:0,ce:(window.__ce&&__ce.a||[]).map(x=>x.m)})")
    ctx.close()
    for e in sorted(set(errs)):
        bad("%s: sayfa hatası: %s" % (ad, e))
    phases = {x.split("/")[0] for x in st["ph"]}
    if st["own"] < max(3, SURE // 20) and not ({"war", "over"} & phases):
        bad("%s: oyun ilerlemedi (%d bölge sahiplenildi, fazlar %s)" % (ad, st["own"], ", ".join(st["ph"])))
    fr = st["fr"]
    med = fr[len(fr) // 2] if fr else 0
    print("  bilgi: %d/%d bölge sahiplenildi · fazlar %s · kare/sn medyan %d, en düşük %d · bellek %d→%d MB" % (
        st["own"], st["nrg"], " ".join(sorted(st["ph"])[:8]), med, fr[0] if fr else 0, heap0 // 2**20, st["heap"] // 2**20))
    if st["ce"]:
        print("  bilgi: yutulan hatalar:", " | ".join(sorted(set(st["ce"])))[:300])
    if not errs:
        ok("%s sayfa hatası olmadan oynandı" % ad)


def offline_test(b, url):
    print("3. Çevrimdışı açılış")
    ctx = b.new_context(viewport={"width": 851, "height": 393})
    p = ctx.new_page(); errs = []
    p.on("pageerror", lambda e: 'accounts.google.com' in (e.stack or '') or errs.append(str(e)[:200]))
    p.add_init_script(INIT)
    p.goto(url); p.wait_for_timeout(2500)
    p.evaluate("()=>navigator.serviceWorker.ready"); p.wait_for_timeout(2500)
    n = p.evaluate("async()=>{const k=await caches.keys();let n=0;for(const x of k)n+=(await (await caches.open(x)).keys()).length;return n}")
    ctx.set_offline(True)
    try:
        p.reload(); p.wait_for_timeout(2500)
        menu = p.evaluate("()=>getComputedStyle(document.getElementById('menu')).display")
        snd = p.evaluate("()=>Object.keys(SB).length")
        if menu != "flex":
            bad("çevrimdışı açılışta menü görünmedi")
        elif snd == 0:
            bad("çevrimdışı açılışta sesler yüklenmedi")
        else:
            ok("önbellekte %d dosya, çevrimdışı menü ve sesler açıldı" % n)
    except Exception as e:
        bad("çevrimdışı açılış başarısız: %s" % str(e)[:150])
    for e in sorted(set(errs)):
        bad("çevrimdışı: sayfa hatası: %s" % e)
    ctx.close()


# Android kabuğundaki geri tuşu betiğini aynen çalıştırır: sayfa ve pencereler kapanmalı, ana menüde ve maçta 0 dönmeli (uygulama arkaya gider)
def back_test(b, url):
    print("4. Android geri tuşu")
    java = open(os.path.join(ROOT, "android/app/src/main/java/com/kulivert/fetiharenasi/MainActivity.java"), encoding="utf-8").read()
    back = re.search(r'evaluateJavascript\("(\(function\(\)\{try\{var b=.*?\)\(\))"', java)[1]
    ctx = b.new_context(viewport={"width": 851, "height": 393}, has_touch=True, service_workers="block")
    p = ctx.new_page(); errs = []
    p.on("pageerror", lambda e: 'accounts.google.com' in (e.stack or '') or errs.append(str(e)[:200]))
    p.route(re.compile("^https://"), lambda r: r.abort())  # dış ağdaki betiklerin hatası sonucu bozmasın
    p.add_init_script(INIT)
    p.goto(url); p.wait_for_timeout(2500)
    clear = "()=>document.querySelectorAll('.cfm,.ovl,.updo,#gacv').forEach(e=>e.remove())"
    where = "()=>{const m=document.getElementById('menu');return document.querySelector('.cfm')?'onay':document.querySelector('.ovl.dl')?'görevler':document.querySelector('.jsel')?'joker':getComputedStyle(m).display=='none'?'maç':m.classList.contains('mm')?'menü':'sayfa'}"
    steps = [("ana menü", "0", "menü", 0, "menü")] + [(n, f, "sayfa", 1, "menü") for n, f in (("ayarlar", "showSettings()"), ("jokerler", "jkCat()"))]
    steps += [("görevler", "dlShow()", "görevler", 1, "menü"), ("sayfa üstünde onay penceresi", "showSettings();askExit()", "onay", 1, "sayfa"),
              ("joker seçimi", "M4REQ=false;offGo()", "joker", 1, "menü")]
    # oturumu olan oyuncunun bağlantısı yokken mağaza açılmaz, giriş ekranı da çıkmaz: menüde kalır
    steps += [("bağlantısız mağaza", "shopScreen()", "menü", 0, "menü")]
    n = 0
    for name, js, before, want, after in steps:
        p.evaluate("()=>{showMenu()}"); p.wait_for_timeout(250); p.evaluate(clear)
        p.evaluate("()=>{%s}" % js); p.wait_for_timeout(2800 if before == "joker" else 700)
        if before != "onay":
            p.evaluate("()=>document.querySelectorAll('.cfm,.updo,#gacv').forEach(e=>e.remove())")
        a = p.evaluate(where); r = p.evaluate(back); p.wait_for_timeout(700); z = p.evaluate(where)
        if (a, r, z) == (before, want, after):
            n += 1
        else:
            bad("geri tuşu, %s: beklenen %s, olan %s" % (name, (before, want, after), (a, r, z)))
    ctx.close()
    for e in sorted(set(errs)):
        bad("geri tuşu: sayfa hatası: %s" % e)
    if n == len(steps):
        ok("%d ekranda geri tuşu doğru çalıştı" % n)


def main():
    bank_test()
    srv, url = serve()
    with sync_playwright() as pw:
        kw = {"args": ["--no-sandbox"]}
        if os.path.exists(CHROME):
            kw["executable_path"] = CHROME
        b = pw.chromium.launch(**kw)
        game_test(b, url, False)
        game_test(b, url, True)
        offline_test(b, url)
        back_test(b, url)
        b.close()
    srv.shutdown()
    print("\nSONUÇ:", "BAŞARILI" if not HATA else "%d HATA" % len(HATA))
    sys.exit(1 if HATA else 0)


if __name__ == "__main__":
    main()
