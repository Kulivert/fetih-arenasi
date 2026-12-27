#!/usr/bin/env python3
"""Zafer müziklerini data/mu_<ad>.js dosyalarına, standart zafer müziğini data/snd.js içindeki "zafer" sesine yazar.

Kaynaklar docs/zafer-muzikleri.md'de. Parça kesilmez: yalnızca baştaki sessizlik ve bitiş notasının duyulmayan
kuyruğu gider, ses düzeyi -16 LUFS'a eşitlenir. Her müzik ayrı dosyadır, telefon yalnızca kullanılanı indirir.
Çalıştırma: python3 -I tools/zafer.py KAYIT DUZEN [mu_ad ...]   (sonra tools/surum.py; ad verilirse yalnızca o müzikler yazılır)
  KAYIT: <Freesound no>.mp3 dosyalarının klasörü, DUZEN: tools/zafer-duzen.py çıktısının klasörü
"""
import base64, json, os, re, subprocess, sys, tempfile
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# mağaza kodu -> Freesound numarası ya da düzenleme adı, istenirse alınacak aralık (saniye). Hepsini kullanıcı seçti.
SES = {
    "mu_epik": ("404025", None),
    "mu_nese": ("415504", None),
    "mu_ejder": ("883076", None),
    "mu_col": ("638362", None),
    "mu_anka": ("anka-otus", None),  # 456968 + sonda tek Anka ötüşü (gir_anka ile aynı kayıt)
    "mu_mehter": ("524848", None),
    "mu_canlar": ("canlar-7", None),
    "mu_firtina": ("firtina-7", None),
    "mu_savas": ("savas-7", None),
    "mu_deniz": ("kaptan-10", None),
    "mu_golge": ("golge-9", None),
}
STANDART = "standart-1"
SR = 44100


def coz(yol):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(ham, "f4").reshape(-1, 2)


def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])


def hazirla(no, aralik, tmp, tek=False):
    yol = os.path.join(sys.argv[1] if no.isdigit() else sys.argv[2], f"{no}.mp3")
    x = coz(yol)
    if aralik:
        x = x[int(aralik[0] * SR) : int(aralik[1] * SR)]
    n = len(x) // 441
    e = np.sqrt((x[: n * 441].reshape(n, 441, 2) ** 2).mean((1, 2)) + 1e-12)
    db = 20 * np.log10(e / e.max())
    bas, son = np.where(db > -52)[0][0], np.where(db > -38)[0][-1]
    y = x[max(0, bas * 441 - 441) : min(len(x), son * 441 + SR // 4)].copy()
    m = min(int(SR * 0.9), len(y) // 6)
    y[-m:] *= np.linspace(1, 0, m)[:, None] ** 1.5
    y[: SR // 25] *= np.linspace(0, 1, SR // 25)[:, None]
    g = 10 ** ((-16 - lufs(y)) / 20)
    y *= min(g, 0.84 / np.abs(y).max())
    out = os.path.join(tmp, f"{no}-son.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-ac", "1" if tek else "2", "-b:a", "80k" if tek else "96k", "-map_metadata", "-1", out], input=y.astype("f4").tobytes(), check=True)
    print(no, round(len(y) / SR, 2), "sn", os.path.getsize(out) // 1024, "KB")
    return base64.b64encode(open(out, "rb").read()).decode()


with tempfile.TemporaryDirectory() as t:
    YAL = sys.argv[3:]
    for k, (no, a) in SES.items():
        if YAL and k not in YAL:
            continue
        open(os.path.join(KOK, "data", k + ".js"), "w", encoding="utf-8").write("(self.FA_D=self.FA_D||{}).%s=%s;\n" % (k, json.dumps({k: hazirla(no, a, t)}, separators=(",", ":"))))
    if YAL:
        sys.exit()
    p = os.path.join(KOK, "data", "snd.js")
    m = re.fullmatch(r"(.*?\.snd=)(\{.*\})(;?\s*)", open(p, encoding="utf-8").read(), re.S)
    d = json.loads(m[2])
    d["zafer"] = hazirla(STANDART, None, t, True)
    open(p, "w", encoding="utf-8").write(m[1] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m[3])
