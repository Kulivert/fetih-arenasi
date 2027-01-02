#!/usr/bin/env python3
"""Sürüm hazırlama aracı.

Kullanım:
  python3 -I tools/surum.py 4.78 "Yeni|… eklendi." "Düzeltme|… sorunu düzeltildi."
  python3 -I tools/surum.py --kontrol      (yalnızca denetim, dosya yazmaz)

Yaptıkları:
  1. index.html başlığındaki sürümü yazar (Fetih Arenası – vX.YY).
  2. Notlar verildiyse RELN listesinin en üstüne ekler (js/oyun.js içinde; yoksa var olanı ister).
  3. data/*.js ve vendor/ dosyalarının içerik özetini (?v=) index.html ve js/*.js içinde, js/*.js ve css/*.css
     dosyalarının özetini index.html'de günceller.
  4. sw.js'i baştan üretir (önbellek adı + önceden yüklenecek dosya listesi).
  5. version.json'daki "v" alanını ve yapı kodunu ("y", index.html'deki data-y) yazar ("apk" alanına dokunmaz).
     index.html'deki içerik güvenliği kuralını (CSP) satır içi betiklerin özetiyle yeniler.
  6. JSON olmayan <script> bloklarını, js/*.js ve data/*.js dosyalarını node --check ile, js/*.js dosyalarını ayrıca
     ESLint ile (tanımsız ad, tekrar eden anahtar vb. hata türleri) denetler. İlk çalıştırmada araç `npm install` ile kurulur.
  7. jtest_tmp.html varsa siler.
Commit ve push yapmaz.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile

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


def inline_blocks(s):
    out = []
    for m in re.finditer(r"<script([^>]*)>(.*?)</script>", s, re.S):
        attrs, body = m.group(1), m.group(2)
        if "src=" in attrs or "json" in attrs:
            continue
        out.append(body)
    return out


CSP_RX = re.compile(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">')


def csp(s, js):
    """İçerik güvenliği kuralı: yalnızca kendi dosyalarımız, özeti yazılı satır içi betikler, Supabase ve Google girişi çalışır.
    Sayfaya bir yolla HTML sızsa bile içindeki betik çalışmaz. Yeni bir dış adres gerekirse buraya eklenir."""
    db = re.search(r"https://([a-z0-9]+\.supabase\.co)", js["js/sunucu.js"]).group(1)
    oz = " ".join("'sha256-%s'" % base64.b64encode(hashlib.sha256(b.encode("utf-8")).digest()).decode() for b in inline_blocks(s))
    k = ["default-src 'none'", "script-src 'self' %s https://accounts.google.com/gsi/client" % oz,
         "style-src 'self' 'unsafe-inline' https://accounts.google.com/gsi/style",
         "img-src 'self' data: blob: https://*.googleusercontent.com", "font-src 'self' data:", "media-src 'self' data: blob:",
         "connect-src 'self' https://%s wss://%s https://accounts.google.com/gsi/" % (db, db),
         "worker-src 'self' blob:", "frame-src 'self' https://accounts.google.com/gsi/", "manifest-src 'self'",
         "object-src 'none'", "base-uri 'none'", "form-action 'none'"]
    if len(CSP_RX.findall(s)) != 1:
        die("index.html'de tam bir Content-Security-Policy satırı olmalı")
    return CSP_RX.sub(lambda m: '<meta http-equiv="Content-Security-Policy" content="%s">' % ";".join(k), s)


def syntax_check(s, js):
    blocks = inline_blocks(s)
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


# gerektiğinde inen dosyalar önceden yüklenmez: giriş filmi yalnızca giriş yapana, zafer müziği yalnızca onu takana lazım
TEMBEL = {"data/" + f for f in os.listdir(os.path.join(ROOT, "data")) if f.startswith(("mu_", "gk_", "mac_gece", "mac_aksam", "mac_isik"))}


def write_sw(ver, size, assets, y):
    pre = STATIC + [a + "?v=" + h10(a) for a in assets + local_files() if a not in TEMBEL]
    body = SW_TEMPLATE.replace("__V__", "fa-%s-%d-%s" % (ver, size, y)).replace("__PRE__", json.dumps(pre, ensure_ascii=False))
    open(SW, "w", encoding="utf-8").write(body)


SW_TEMPLATE = r'''const V="__V__";
/* Kurulum, dosyalardan biri bile indirilemezse başarısız olur: eski çalışan sürüm ve önbelleği yerinde kalır. Yalnızca bu oyunun (fa-) önbellekleri silinir. */
/* Bu dosya tools/surum.py ile üretilir, elle düzenleme. */
const PRE=__PRE__;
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
'''


# Yapı kodu: sayfanın ve bağlı bütün dosyaların özetinden çıkar. Sürüm numarası aynı kalsa da oyun yeni yapıyı bundan anlar.
YAPI_RX = re.compile(r'<html lang="tr" data-y="([0-9a-f]*)">')


def yapi(s):
    bos = YAPI_RX.sub('<html lang="tr" data-y="">', s)
    if not YAPI_RX.search(bos):
        die('index.html başında <html lang="tr" data-y=""> yok')
    return YAPI_RX.sub('<html lang="tr" data-y="%s">' % hashlib.sha256(bos.encode("utf-8")).hexdigest()[:10], bos)


def main():
    args = sys.argv[1:]
    check_only = args[:1] == ["--kontrol"]
    s = open(IDX, encoding="utf-8").read()
    js = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in local_files() if f.endswith(".js")}
    rk = [f for f, t in js.items() if "RELN={" in t]
    if len(rk) != 1:
        die("RELN listesi tam bir js dosyasında olmalı (bulunan: %d)" % len(rk))
    rk = rk[0]
    cur = re.search(r"Fetih Arenası – v(\d+\.\d+)(?: Beta)?", s)
    if not cur:
        die("başlıkta sürüm bulunamadı")
    if check_only:
        ver = cur.group(1)
    else:
        if not args or not re.fullmatch(r"\d+\.\d+", args[0]):
            die("sürüm numarası ver: tools/surum.py 4.78 \"Yeni|…\"")
        ver = args[0]
        notes = args[1:]
        s = s.replace(cur.group(0), "Fetih Arenası – v%s" % ver)
        # 1.0 sonrası notlar 10101 (v1.01) gibi yazılır; 60-730 arası numaralar eski beta sürümlerinindir.
        key = "10" if ver == "1.0" else str(10000 + int(ver.split(".")[0]) * 100 + int(ver.split(".")[1]))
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
        if csp(s, js) != s:
            print("HATA: içerik güvenliği kuralı (CSP) güncel değil, sürüm aracını çalıştır")
            ok = False
        if yapi(s) != s or json.load(open(VJ, encoding="utf-8")).get("y") != YAPI_RX.search(s).group(1):
            print("HATA: yapı kodu (data-y) güncel değil, sürüm aracını çalıştır")
            ok = False
        print("Sürüm v%s, %d veri/kitaplık dosyası, index.html %d bayt" % (ver, len(assets), len(s.encode("utf-8"))))
        sys.exit(0 if ok else 1)
    if not ok:
        die("sözdizimi hatası var, hiçbir dosya yazılmadı")
    for f, t in js.items():
        open(os.path.join(ROOT, f), "w", encoding="utf-8").write(t)
    s = csp(update_local(s), js)
    s = yapi(s)
    open(IDX, "w", encoding="utf-8").write(s)
    size = os.path.getsize(IDX) + sum(os.path.getsize(os.path.join(ROOT, f)) for f in local_files())
    write_sw(ver, size, assets, YAPI_RX.search(s).group(1))
    vj = json.load(open(VJ, encoding="utf-8"))
    vj["v"] = ver
    vj["y"] = YAPI_RX.search(s).group(1)
    open(VJ, "w", encoding="utf-8").write(json.dumps(vj, ensure_ascii=False, separators=(",", ":")))
    jt = os.path.join(ROOT, "jtest_tmp.html")
    if os.path.exists(jt):
        os.remove(jt)
    print("Hazır: v%s · toplam %d bayt (index.html + js + css) · sw.js %d dosya önbelleğe alır · version.json %s" % (
        ver, size, len(STATIC) + len([a for a in assets if a not in TEMBEL]) + len(local_files()), json.dumps(vj, ensure_ascii=False)))


if __name__ == "__main__":
    main()
