#!/usr/bin/env python3
"""Tanıtım sitesi denemesi (site deposu ../fetiharenasi-site ya da ilk değişken).

  python3 -I tests/site-testi.py [SİTE KLASÖRÜ]

Açılış sahnesi Türkiye'nin o anki güneşine göre mi, oyunla aynı vakti mi seçiyor, tek resim mi iniyor;
/oyna ve /oyun arama sonuçlarına kapalı mı, site haritasında yalnız tanıtım sayfaları mı var.
"""
import functools, os, re, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), "fetiharenasi-site")
hata = 0


def bak(ad, ok, ek=""):
    global hata
    hata += not ok
    print(("TAMAM " if ok else "HATA  ") + ad + ("" if ok else "  → " + str(ek)[:300]), flush=True)


class H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def oku(p):
    return open(os.path.join(SITE, p), encoding="utf-8").read()


ROBOT = re.compile(r'<meta name="robots" content="noindex">')
for p in ("oyna/index.html", "oyun/index.html", "404.html"):
    bak(p + " aramaya kapalı", bool(ROBOT.search(oku(p))))
bak("oyunun kendi sayfası aramaya kapalı", bool(ROBOT.search(open(os.path.join(ROOT, "index.html"), encoding="utf-8").read())))
bak("ana sayfa aramaya açık", "noindex" not in oku("index.html") and 'rel="canonical" href="https://fetiharenasi.com/"' in oku("index.html"))
harita = re.findall(r"<loc>https://fetiharenasi\.com/([^<]*)</loc>", oku("sitemap.xml"))
bak("site haritasında /oyna ve /oyun yok", "" in harita and not [x for x in harita if x.startswith("oy")], harita)
bak("site haritasındaki sayfalar var", all(os.path.isfile(os.path.join(SITE, x or "index.html")) for x in harita), harita)
bak("robots.txt taramayı engellemiyor (noindex görülebilsin)", "Disallow: /" not in oku("robots.txt"))

srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=SITE))
threading.Thread(target=srv.serve_forever, daemon=True).start()
KOK = "http://127.0.0.1:%d/" % srv.server_address[1]
gok = open(os.path.join(ROOT, "js/gok.js"), encoding="utf-8").read()
al = lambda bas: re.search(r"^" + re.escape(bas) + r".*?;$", gok, re.M | re.S).group(0)
OYUN = "\n".join([al("const gunY="), "const GKV={}," + re.search(r"^ GKB=\[\[.*?;$", gok, re.M).group(0).strip(), "const gkK=(q,a,b)=>q<a?a:q>b?b:q;", al("const gkGun=")])
SAAT = ((3, "gece"), (9.6, "kusluk"), (12.8, "gunduz"), (17.1, "batim"), (22, "gece"))  # 29 Aralık, Türkiye saati
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    g = b.new_page()
    g.goto(KOK)
    # bir yıl boyunca 7 dakikada bir: sitedeki vakit, oyundaki vakitle aynı
    r = g.evaluate("""k=>{if(typeof vakit!="function")return{yok:1};
      const f=new Function(k+`;return t=>{const n=gkGun(t),sa=(t-n.b)/36e5,al=gunY(t),K=sa>(n.d+n.s)/2?GKB:GKD;let i=0;while(i<4&&al<K[i+1][0])i++;
        return gkK((K[i][0]-al)/(K[i][0]-K[i+1][0]),0,1)<.5?K[i][1]:K[i+1][1]}`)();
      const t0=Date.UTC(2026,11,29);let n=0,kotu=[];const say={};for(let i=0;i<365*24*60/7;i++){const t=t0+i*42e4,a=vakit(t),o=f(t);n++;say[a]=1+(say[a]||0);if(a!==o)kotu.push([new Date(t+108e5).toISOString(),a,o])}
      return{n,k:kotu.length,ilk:kotu.slice(0,4),c:Object.keys(say).length}}""", OYUN)
    print("     ", r)
    bak("vakit oyunla aynı (yılın her anı)", r.get("n", 0) > 75000 and r["c"] == 10 and r["k"] <= r["n"] * .0005, r)
    g.close()
    for w, h, ad in ((1536, 730, "bilgisayar"), (390, 844, "telefon dik"), (844, 390, "telefon yan"), (820, 1180, "tablet")):
        for sa, vk in SAAT:
            c = b.new_context(viewport={"width": w, "height": h}, timezone_id="America/New_York")  # yer değil, Türkiye saati önemli
            c.add_init_script("Date.now=()=>%d" % (1798502400000 - 108e5 + sa * 36e5))
            g = c.new_page()
            inen, sorun = [], []
            g.on("request", lambda q: inen.append(q.url.split("/")[-1]) if re.search(r"/gorsel/(vakit|sahne)", q.url) else None)
            g.on("response", lambda q: sorun.append(q.url) if q.status >= 400 else None)
            g.on("pageerror", lambda e: sorun.append(str(e)))
            g.goto(KOK, wait_until="load")
            o = g.evaluate("()=>{const i=document.querySelector('.hero picture img');return[i.naturalWidth,document.documentElement.scrollWidth-innerWidth]}")
            bak("%s %s: %s" % (ad, sa, vk), inen == ["vakit-%s%s.webp" % (vk, "-dik" if h > w else "")] and o[0] > 800 and o[1] <= 0 and not sorun, (inen, o, sorun))
            c.close()
    c = b.new_context(java_script_enabled=False)
    g = c.new_page()
    g.goto(KOK, wait_until="load")
    bak("betik kapalıyken de sahne var", g.locator(".hero noscript img, .hero picture img[src]").count() > 0)
    c.close()
    b.close()
srv.shutdown()
print("SONUÇ: " + ("%d HATA" % hata if hata else "hepsi TAMAM"))
sys.exit(1 if hata else 0)
