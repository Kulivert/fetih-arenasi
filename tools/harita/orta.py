# Bölgelerin göz ortasını ve sığan kale boyunu hesaplar: js/oyun.js içindeki LPC ile data/map22.js içindeki LP ve LR
#   python3 -I tools/harita/orta.py      (yaklaşık 15 saniye; numpy, pillow, playwright ister; sonra tools/surum.py)
# LP = kale + puan yazısı grubunun ortası (yalnız puan yazan bölgede yazının ortası). LR = kale çarpanı; 0 ise o bölgeye başkent verilmez.
# İl sınırları dikkate alınmaz: kale bölgenin gerçek ortasında durur (kullanıcı isteği, 23 Aralık 2026).
import base64, io, json, os, re, subprocess, sys, time
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = "8947"
EN_BUYUK, EN_KUCUK = 1.0, 0.85  # kale çarpanı aralığı (1 = 52x49,5 harita birimi)
BASKENT_YOK = {"İstanbul", "D.Marmara"}  # kale küçük ya da taşmış görünür (kullanıcı isteği)
MASKE = """n=>{setMap(n);const S=2,c=document.createElement('canvas');c.width=1000*S;c.height=422*S;const x=c.getContext('2d',{willReadFrequently:true}),o=new Uint8Array(c.width*c.height);
 RG.forEach((r,k)=>{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);x.setTransform(S,0,0,S,0,0);P.filter(p=>p.rg==k).forEach(p=>x.fill(new Path2D(p.g.getAttribute('d'))));const a=x.getImageData(0,0,c.width,c.height).data;for(let i=0;i<o.length;i++)if(a[i*4+3]>110)o[i]=k+1});
 const d=x.createImageData(c.width,c.height);for(let i=0;i<o.length;i++){d.data[i*4]=o[i];d.data[i*4+3]=255}x.setTransform(1,0,0,1,0,0);x.putImageData(d,0,0);return[c.toDataURL('image/png').split(',')[1],RG.map(r=>r.n)]}"""


def maskeler():
    s = subprocess.Popen([sys.executable, "-m", "http.server", PORT], cwd=KOK, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.8)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
            g = b.new_page(viewport=dict(width=844, height=390))
            g.goto(f"http://localhost:{PORT}/")
            g.wait_for_timeout(1500)
            r = {n: g.evaluate(MASKE, n) for n in (18, 22)}
            b.close()
    finally:
        s.kill()
    return {n: (np.array(Image.open(io.BytesIO(base64.b64decode(u))).convert("RGB"))[:, :, 0], ad) for n, (u, ad) in r.items()}


def icerde(I, x, y, a, b, c, d):
    """x,y merkezli kutunun (harita birimi) bölge içinde kalan oranı; I iki kat çözünürlükte toplam tablosu"""
    H, W = I.shape[0] - 1, I.shape[1] - 1
    a, b, c, d = (int(round(v * 2)) for v in (a, b, c, d))
    x0, x1, y0, y1 = np.clip(x + a, 0, W), np.clip(x + b, 0, W), np.clip(y + c, 0, H), np.clip(y + d, 0, H)
    return (I[y1, x1] - I[y0, x1] - I[y1, x0] + I[y0, x0]) / ((b - a) * (d - c))


def grup(I, x, y, f):
    """kale (üstü dar, altı geniş) + altındaki '1000' yazısı"""
    w, h = 52 * f, 49.5 * f
    t = -(h + 20) / 2
    k = [(-w * 0.3, w * 0.3, t, t + h * 0.45, 0.6), (-w / 2, w / 2, t + h * 0.45, t + h, 1.3), (-27, 27, t + h + 3, t + h + 20, 1)]
    return sum(q[4] * icerde(I, x, y, *q[:4]) for q in k) / sum(q[4] for q in k)


def bolge(m, ad):
    ys, xs = np.where(m)
    I = np.pad(m.astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    Y, X = (v.ravel() for v in np.mgrid[ys.min() : ys.max() : 2, xs.min() : xs.max() : 2])
    d = np.hypot(X - xs.mean(), Y - ys.mean()) / np.sqrt(len(xs))
    if ad not in BASKENT_YOK:
        for f in np.arange(EN_BUYUK, EN_KUCUK - 0.001, -0.01):
            s = grup(I, X, Y, f)
            j = np.argmax(np.minimum(s, 0.985) - 1.6 * d**1.6)
            if s[j] >= 0.9 or (f <= EN_KUCUK + 0.001 and s[j] >= 0.84):
                return round(X[j] / 2, 1), round(Y[j] / 2, 1), round(float(f), 2), float(s[j]), float(d[j])
    s = icerde(I, X, Y, -21, 21, -9, 9)
    j = np.argmax(s - 1.4 * d**1.3)
    return round(X[j] / 2, 1), round(Y[j] / 2, 1), 0, float(s[j]), float(d[j])


if __name__ == "__main__":
    S = {}
    for n, (m, adlar) in maskeler().items():
        S[n] = [bolge(m == k + 1, ad) for k, ad in enumerate(adlar)]
        print(n, "bölge (ad, x, y, kale çarpanı, içeride kalan oran, merkeze uzaklık)")
        for ad, r in zip(adlar, S[n]):
            print("  ", ad, *r[:3], *(round(v, 2) for v in r[3:]))
    js = lambda v: json.dumps([float(x) if x % 1 else int(x) for x in v], separators=(",", ":"))
    p = os.path.join(KOK, "js", "oyun.js")
    t = open(p, encoding="utf-8").read()
    t, a = re.subn(r"const LPC=\{n:81,c:\[\[.*?\]\]\};", "const LPC={n:81,c:[" + ",".join(js(r[:3]) for r in S[18]) + "]};", t)
    assert a == 1, "LPC bulunamadı"
    open(p, "w", encoding="utf-8").write(t)
    p = os.path.join(KOK, "data", "map22.js")
    t = open(p, encoding="utf-8").read()
    i = t.index("=", t.index(".map22")) + 1
    d = json.loads(t[i:].strip().rstrip(";"))
    d["LP"], d["LR"] = [[float(v) for v in r[:2]] for r in S[22]], [r[2] for r in S[22]]
    open(p, "w", encoding="utf-8").write(t[:i] + json.dumps(d, ensure_ascii=False) + ";" + ("\n" if t.endswith("\n") else ""))
