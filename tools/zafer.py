#!/usr/bin/env python3
"""Zafer müziklerini data/zafer.js içine yazar.

Kaynaklar Freesound'daki kısa ve kendi bitişi olan parçalardır (lisanslar docs/zafer-muzikleri.md'de).
Parça kesilmez: yalnızca baştaki sessizlik ve bitiş notasının duyulmayan kuyruğu gider, ses düzeyi -16 LUFS'a eşitlenir.
Seçilenler henüz oyunda değil: durum ve ekleme adımları docs/zafer-muzikleri.md'de.
Çalıştırma: python3 -I tools/zafer.py   (sonra tools/surum.py)
"""
import base64, json, os, re, subprocess, tempfile
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# mağaza kodu -> Freesound numarası, istenirse alınacak aralık (saniye)
SES = {
    "mu_epik": (404025, None),  # kullanıcı seçti: Epik Fanfar 1
    "mu_nese": (456969, (4.0, 10.35)),  # kullanıcı seçti: 4-9 arası; son nota 9,0'da, sönmesi bırakıldı
}
SR = 44100


def coz(yol):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(ham, "f4").reshape(-1, 2)


def indir(no, yol):
    h = subprocess.run(["curl", "-sS", "-m", "30", "-L", f"https://freesound.org/s/{no}/"], capture_output=True, text=True, check=True).stdout
    u = re.search(r'data-mp3="([^"]+)"', h)[1].replace("-lq", "-hq")
    subprocess.run(["curl", "-sS", "-m", "60", "-o", yol, u], check=True)


def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])


def hazirla(no, aralik, tmp):
    yol = os.path.join(tmp, f"{no}.mp3")
    indir(no, yol)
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
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-b:a", "96k", "-map_metadata", "-1", out], input=y.astype("f4").tobytes(), check=True)
    print(no, round(len(y) / SR, 2), "sn", os.path.getsize(out) // 1024, "KB")
    return base64.b64encode(open(out, "rb").read()).decode()


with tempfile.TemporaryDirectory() as t:
    d = {k: hazirla(no, a, t) for k, (no, a) in SES.items()}
open(os.path.join(KOK, "data", "zafer.js"), "w", encoding="utf-8").write("(self.FA_D=self.FA_D||{}).zafer=" + json.dumps(d, separators=(",", ":")) + ";\n")
