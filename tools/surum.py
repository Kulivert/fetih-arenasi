#!/usr/bin/env python3
"""Sürüm hazırlama aracı.

Kullanım:
  python3 -I tools/surum.py 4.78 "Yeni|… eklendi." "Düzeltme|… sorunu düzeltildi."
  python3 -I tools/surum.py --kontrol      (yalnızca denetim, dosya yazmaz)

Yaptıkları:
  1. index.html başlığındaki sürümü yazar (Fetih Arenası – vX.YY Beta).
  2. Notlar verildiyse RELN listesinin en üstüne ekler (yoksa var olanı ister).
  3. data/*.js ve vendor/ dosyalarının içerik özetini (?v=) index.html'de günceller.
  4. sw.js'i baştan üretir (önbellek adı + önceden yüklenecek dosya listesi).
  5. version.json'daki "v" alanını yazar ("apk" alanına dokunmaz).
  6. JSON olmayan <script> bloklarını ve data/*.js dosyalarını node --check ile denetler.
  7. jtest_tmp.html varsa siler.
Commit ve push yapmaz.
"""
import hashlib, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")
SW = os.path.join(ROOT, "sw.js")
VJ = os.path.join(ROOT, "version.json")
STATIC = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png",
          "icon-maskable.png", "apple-touch-icon.png"]
ASSET_RX = re.compile(r"((?:data|vendor/supabase)/[\w.\-]+\.js)\?v=[0-9a-f]+")


def h10(path):
    return hashlib.sha256(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:10]


def die(msg):
    print("HATA:", msg)
    sys.exit(1)


def update_assets(s):
    seen = set()

    def sub(m):
        p = m.group(1)
        if not os.path.exists(os.path.join(ROOT, p)):
            die("index.html şu dosyaya bağlı ama dosya yok: " + p)
        seen.add(p)
        return "%s?v=%s" % (p, h10(p))
    s = ASSET_RX.sub(sub, s)
    for f in sorted(os.listdir(os.path.join(ROOT, "data"))):
        if f.endswith(".js") and "data/" + f not in seen:
            die("data/%s index.html'de kullanılmıyor" % f)
    return s, sorted(seen)


def syntax_check(s):
    blocks = []
    for m in re.finditer(r"<script([^>]*)>(.*?)</script>", s, re.S):
        attrs, body = m.group(1), m.group(2)
        if "src=" in attrs or "json" in attrs:
            continue
        blocks.append(body)
    files = [os.path.join(ROOT, "data", f) for f in sorted(os.listdir(os.path.join(ROOT, "data"))) if f.endswith(".js")]
    with tempfile.TemporaryDirectory() as d:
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
    print("Sözdizimi: %d betik bloğu + %d veri dosyası, %d hata" % (len(blocks), len(files) - len(blocks), bad))
    return bad == 0


def write_sw(ver, size, assets):
    pre = STATIC + [a + "?v=" + h10(a) for a in assets]
    lazy_chunk = "vendor/supabase/591.supabase.js"
    if os.path.exists(os.path.join(ROOT, lazy_chunk)):
        pre.append(lazy_chunk)
    body = SW_TEMPLATE.replace("__V__", "fa-%s-%d" % (ver, size)).replace("__PRE__", json.dumps(pre, ensure_ascii=False))
    open(SW, "w", encoding="utf-8").write(body)


SW_TEMPLATE = r'''const V="__V__";
/* Bu dosya tools/surum.py ile üretilir, elle düzenleme. */
const PRE=__PRE__;
const isAsset=u=>/[?&]v=/.test(u.search)&&/\/(data|vendor)\//.test(u.pathname);
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>Promise.all(PRE.map(p=>{
  const r=new Request(p,{cache:p==="./"||p==="index.html"?"no-cache":"default"});
  return (isAsset(new URL(r.url))?caches.match(r):Promise.resolve(null)).then(m=>m||fetch(r)).then(res=>{if(res&&res.ok)return c.put(r,res)}).catch(()=>{})}))))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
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
        has = re.search(r"\n\s*%s:\[" % key, s)
        if notes:
            for n in notes:
                if not re.match(r"^(Yeni|İyileştirme|Düzeltme)\|", n):
                    die("not biçimi 'Yeni|…', 'İyileştirme|…' ya da 'Düzeltme|…' olmalı: " + n)
            if has:
                die("RELN'de %s zaten var" % key)
            m = re.search(r"RELN=\{\n?", s)
            if not m:
                die("RELN listesi bulunamadı")
            line = "  %s:[%s],\n" % (key, ",".join(json.dumps(n, ensure_ascii=False) for n in notes))
            s = s[:m.end()] + line + s[m.end():]
        elif not has:
            die("RELN'de %s notu yok; notları komuta ekle" % key)
    s, assets = update_assets(s)
    ok = syntax_check(s)
    if check_only:
        print("Sürüm v%s, %d veri/kitaplık dosyası, index.html %d bayt" % (ver, len(assets), len(s.encode("utf-8"))))
        sys.exit(0 if ok else 1)
    if not ok:
        die("sözdizimi hatası var, hiçbir dosya yazılmadı")
    open(IDX, "w", encoding="utf-8").write(s)
    size = os.path.getsize(IDX)
    write_sw(ver, size, assets)
    vj = json.load(open(VJ, encoding="utf-8"))
    vj["v"] = ver
    open(VJ, "w", encoding="utf-8").write(json.dumps(vj, ensure_ascii=False, separators=(",", ":")))
    jt = os.path.join(ROOT, "jtest_tmp.html")
    if os.path.exists(jt):
        os.remove(jt)
    print("Hazır: v%s · index.html %d bayt · sw.js %d dosya önbelleğe alır · version.json %s" % (
        ver, size, len(STATIC) + len(assets), json.dumps(vj, ensure_ascii=False)))


if __name__ == "__main__":
    main()
