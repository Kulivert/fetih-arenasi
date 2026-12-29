#!/usr/bin/env python3
"""Tanıtım sitesinin açılış sahnelerini oyunun canlı sahnesinden çeker: gorsel/vakit-AD.webp (1920x1000) ve vakit-AD-dik.webp (860x1000).

  python3 -I tools/site-sahne.py              on vaktin hepsi (~70 sn)
  python3 -I tools/site-sahne.py gunduz gece  yalnız bunlar
"""
import functools, io, os, re, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(os.path.dirname(ROOT), "fetiharenasi-site", "gorsel")
# güneşin yüksekliği, öğleden önce mi
V = {"gece": (-28, 0), "seher": (-10, 1), "safak": (-4, 1), "dogus": (3, 1), "kusluk": (12, 1), "gunduz": (99, 1),
     "ikindi": (12, 0), "batim": (3.5, 0), "alaca": (-5, 0), "aksam": (-9.5, 0)}


class H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
# Sitede harita oyundakinden biraz aşağıda durur: üstte logoya yer kalır. Daha aşağısı gökyüzü resminin dışına taşar.
gok = open(os.path.join(ROOT, "js/gok.js"), encoding="utf-8").read()
assert gok.count("oy=-.115*h") == 1, "js/gok.js: sahne konumu değişmiş, bu betiği güncelle"
gok = gok.replace("oy=-.115*h", "oy=0*h")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    c = b.new_context(viewport={"width": 1920, "height": 1000}, service_workers="block")
    c.route(re.compile("^https://"), lambda r: r.abort())
    c.route(re.compile(r"/js/gok\.js"), lambda r: r.fulfill(body=gok, content_type="application/javascript; charset=utf-8"))
    c.add_init_script("window.__gkZor=1")
    g = c.new_page()
    g.on("pageerror", lambda e: print("HATA", str(e)[:200]))
    g.goto("http://127.0.0.1:%d/index.html" % srv.server_address[1])
    g.wait_for_function("()=>window.FA_D&&document.querySelector('#gir .anm-c')&&GOK.hz", timeout=40000)
    g.add_style_tag(content=".gr-l,.gr-a,.mver,#vsp,.gr-d{display:none!important}")
    for ad in sys.argv[1:] or V:
        r = g.evaluate("""([al,sb])=>{const n=gkGun(Date.now()),og=(n.d+n.s)/2;let e=1e9,h=0;
          for(let m=0;m<1440;m++){const sa=m/60;if((sa<og)!=!!sb)continue;const d=Math.abs(gunY(n.b+m*6e4)-al);if(d<e){e=d;h=sa}}
          if(al<-25)h=22.5;GKS=n.b+h*36e5-Date.now();return gkAn().yk}""", list(V[ad]))
        assert r == ad, (r, ad)
        g.wait_for_timeout(5000)
        im = Image.open(io.BytesIO(g.screenshot(timeout=60000))).convert("RGB")
        im.save(os.path.join(D, "vakit-%s.webp" % ad), quality=80, method=6)
        im.crop((530, 0, 1390, 1000)).save(os.path.join(D, "vakit-%s-dik.webp" % ad), quality=78, method=6)
        print(ad, flush=True)
    b.close()
srv.shutdown()
