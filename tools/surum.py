#!/usr/bin/env python3
"""Sürüm hazırlama aracı.

Kullanım:
  python3 -I tools/surum.py 4.78 "Yeni|… eklendi." "Düzeltme|… sorunu düzeltildi."
  python3 -I tools/surum.py --kontrol      (yalnızca denetim, dosya yazmaz)

Yaptıkları:
  1. index.html başlığındaki sürümü yazar (Fetih Arenası – vX.YY Beta).
  2. Notlar verildiyse RELN listesinin en üstüne ekler (js/oyun.js içinde; yoksa var olanı ister).
  3. data/*.js ve vendor/ dosyalarının içerik özetini (?v=) index.html ve js/*.js içinde, js/*.js ve css/*.css
     dosyalarının özetini index.html'de günceller.
  4. sw.js'i baştan üretir (önbellek adı + önceden yüklenecek dosya listesi).
  5. version.json'daki "v" alanını yazar ("apk" alanına dokunmaz).
  6. JSON olmayan <script> bloklarını, js/*.js ve data/*.js dosyalarını node --check ile, js/*.js dosyalarını ayrıca
     ESLint ile (tanımsız ad, tekrar eden anahtar vb. hata türleri) denetler. İlk çalıştırmada araç `npm install` ile kurulur.
  7. jtest_tmp.html varsa siler.
Commit ve push yapmaz.
"""
import hashlib, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")
SW = os.path.join(ROOT, "sw.js")
VJ = os.path.join(ROOT, "version.json")
STATIC = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "apple-touch-icon.png"]
ASSET_RX = re.compile(r"((?:data|vendor/supabase)/[\w.\-]+\.js)\?v=[0-9a-f]+")
LOCAL_RX = re.compile(r"((?:js|css)/[\w.\-]+\.(?:js|css))\?v=[0-9a-f]+")
JSDIR = os.path.join(ROOT, "js")
CSSDIR = os.path.join(ROOT, "css")


def local_files():
    out = []
    for d, ext in ((CSSDIR, ".css"), (JSDIR, ".js")):
        if os.path.isdir(d):
            out += [os.path.basename(d) + "/" + f for f in sorted(os.listdir(d)) if f.endswith(ext)]
    return out


def h10(path):
    return hashlib.sha256(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:10]


def die(msg):
    print("HATA:", msg)
    sys.exit(1)


def update_assets(s, js):
    seen = set()

    def sub(m):
        p = m.group(1)
        if not os.path.exists(os.path.join(ROOT, p)):
            die("index.html şu dosyaya bağlı ama dosya yok: " + p)
        seen.add(p)
        return "%s?v=%s" % (p, h10(p))
    s = ASSET_RX.sub(sub, s)
    for k in js:
        js[k] = ASSET_RX.sub(sub, js[k])
    for f in sorted(os.listdir(os.path.join(ROOT, "data"))):
        if f.endswith(".js") and "data/" + f not in seen:
            die("data/%s index.html ya da js/ altında kullanılmıyor" % f)
    return s, js, sorted(seen)


def update_local(s):
    def sub(m):
        p = m.group(1)
        if not os.path.exists(os.path.join(ROOT, p)):
            die("index.html şu dosyaya bağlı ama dosya yok: " + p)
        return "%s?v=%s" % (p, h10(p))
    return LOCAL_RX.sub(sub, s)


def syntax_check(s, js):
    blocks = []
    for m in re.finditer(r"<script([^>]*)>(.*?)</script>", s, re.S):
        attrs, body = m.group(1), m.group(2)
        if "src=" in attrs or "json" in attrs:
            continue
        blocks.append(body)
    data = [os.path.join(ROOT, "data", f) for f in sorted(os.listdir(os.path.join(ROOT, "data"))) if f.endswith(".js")]
    files = list(data)
    with tempfile.TemporaryDirectory() as d:
        for k, t in sorted(js.items()):
            p = os.path.join(d, k.replace("/", "_"))
            open(p, "w", encoding="utf-8").write(t)
            files.append(p)
        for i, b in enumerate(blocks):
            p = os.path.join(d, "b%d.js" % i)
            open(p, "w", encoding="utf-8").write(b)
            files.append(p)
        bad = 0
        for p in files:
            r = subprocess.run(["node", "--check", p], capture_output=True, text=True)
            if r.returncode:
                bad += 1
                print("Sözdizimi hatası:", os.path.basename(p), r.stderr.strip()[:400])
    print("Sözdizimi: %d satır içi betik + %d js dosyası + %d veri dosyası, %d hata" % (len(blocks), len(js), len(data), bad))
    return bad == 0


def lint():
    """js/*.js için ESLint (eslint.config.mjs). Araç kurulamazsa uyarır, atlar; hata bulursa False döner."""
    if not os.path.isdir(os.path.join(ROOT, "node_modules", "eslint")):
        r = subprocess.run(["npm", "install", "--no-audit", "--no-fund", "--silent"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            print("UYARI: kod denetim aracı kurulamadı, denetim atlandı:", (r.stderr or r.stdout)[-200:].strip())
            return True
    r = subprocess.run(["npx", "--no-install", "eslint", "js"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        print((r.stdout or r.stderr)[-4000:])
        print("Kod denetimi: HATA bulundu")
        return False
    print("Kod denetimi: temiz")
    return True


# gerektiğinde inen büyük dosya önceden yüklenmez: giriş filmi yalnızca giriş yapana lazım
TEMBEL = {"data/gecis.js"}


def write_sw(ver, size, assets):
    pre = STATIC + [a + "?v=" + h10(a) for a in assets + local_files() if a not in TEMBEL]
    lazy_chunk = "vendor/supabase/591.supabase.js"
    if os.path.exists(os.path.join(ROOT, lazy_chunk)):
        pre.append(lazy_chunk)
    body = SW_TEMPLATE.replace("__V__", "fa-%s-%d" % (ver, size)).replace("__PRE__", json.dumps(pre, ensure_ascii=False))
    open(SW, "w", encoding="utf-8").write(body)


SW_TEMPLATE = r'''const V="__V__";
/* Kurulum, dosyalardan biri bile indirilemezse başarısız olur: eski çalışan sürüm ve önbelleği yerinde kalır. Yalnızca bu oyunun (fa-) önbellekleri silinir. */
/* Bu dosya tools/surum.py ile üretilir, elle düzenleme. */
const PRE=__PRE__;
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
'''


def main():
    args = sys.argv[1:]
    check_only = args[:1] == ["--kontrol"]
    s = open(IDX, encoding="utf-8").read()
    js = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in local_files() if f.endswith(".js")}
    rk = [f for f, t in js.items() if "RELN={" in t]
    if len(rk) != 1:
        die("RELN listesi tam bir js dosyasında olmalı (bulunan: %d)" % len(rk))
    rk = rk[0]
    cur = re.search(r"Fetih Arenası – v(\d+\.\d+) Beta", s)
    if not cur:
        die("başlıkta sürüm bulunamadı")
    if check_only:
        ver = cur.group(1)
    else:
        if not args or not re.fullmatch(r"\d+\.\d+", args[0]):
            die("sürüm numarası ver: tools/surum.py 4.78 \"Yeni|…\"")
        ver = args[0]
        notes = args[1:]
        s = s.replace(cur.group(0), "Fetih Arenası – v%s Beta" % ver)
        key = ver.replace(".", "")
        has = re.search(r"\n\s*%s:\[" % key, js[rk])
        if notes:
            for n in notes:
                if not re.match(r"^(Yeni|İyileştirme|Düzeltme)\|", n):
                    die("not biçimi 'Yeni|…', 'İyileştirme|…' ya da 'Düzeltme|…' olmalı: " + n)
            if has:
                die("RELN'de %s zaten var" % key)
            m = re.search(r"RELN=\{\n?", js[rk])
            if not m:
                die("RELN listesi bulunamadı")
            line = "  %s:[%s],\n" % (key, ",".join(json.dumps(n, ensure_ascii=False) for n in notes))
            js[rk] = js[rk][:m.end()] + line + js[rk][m.end():]
        elif not has:
            die("RELN'de %s notu yok; notları komuta ekle" % key)
    s, js, assets = update_assets(s, js)
    ok = syntax_check(s, js)
    ok = lint() and ok
    if check_only:
        print("Sürüm v%s, %d veri/kitaplık dosyası, index.html %d bayt" % (ver, len(assets), len(s.encode("utf-8"))))
        sys.exit(0 if ok else 1)
    if not ok:
        die("sözdizimi hatası var, hiçbir dosya yazılmadı")
    for f, t in js.items():
        open(os.path.join(ROOT, f), "w", encoding="utf-8").write(t)
    s = update_local(s)
    open(IDX, "w", encoding="utf-8").write(s)
    size = os.path.getsize(IDX) + sum(os.path.getsize(os.path.join(ROOT, f)) for f in local_files())
    write_sw(ver, size, assets)
    vj = json.load(open(VJ, encoding="utf-8"))
    vj["v"] = ver
    open(VJ, "w", encoding="utf-8").write(json.dumps(vj, ensure_ascii=False, separators=(",", ":")))
    jt = os.path.join(ROOT, "jtest_tmp.html")
    if os.path.exists(jt):
        os.remove(jt)
    print("Hazır: v%s · toplam %d bayt (index.html + js + css) · sw.js %d dosya önbelleğe alır · version.json %s" % (
        ver, size, len(STATIC) + len([a for a in assets if a not in TEMBEL]) + len(local_files()), json.dumps(vj, ensure_ascii=False)))


if __name__ == "__main__":
    main()
