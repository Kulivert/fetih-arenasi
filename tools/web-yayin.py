#!/usr/bin/env python3
"""Oyunun fetiharenasi.com/oyun kopyasını günceller.

  python3 -I tools/web-yayin.py            (site deposu ../fetiharenasi-site içinde olmalı)

Yalnızca main'e gönderilmiş (commit edilmiş) dosyaları kopyalar. Site deposunda commit ve push yapmaz.
"""
import io, json, os, shutil, subprocess, sys, tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(os.path.dirname(ROOT), "fetiharenasi-site")
PATHS = ["index.html", "sw.js", "version.json", "manifest.webmanifest", "icon-192.png", "icon-512.png",
         "icon-maskable.png", "apple-touch-icon.png", "gizlilik.html", "hesap-sil.html", "lisanslar.html",
         "js", "css", "data", "vendor"]

if not os.path.isfile(os.path.join(SITE, "CNAME")):
    sys.exit("Site deposu bulunamadı: " + SITE)
if subprocess.run(["git", "status", "--porcelain", "--", *PATHS], cwd=ROOT, capture_output=True, text=True).stdout.strip():
    sys.exit("Commit edilmemiş oyun dosyası var. Önce oyunu yayınla.")
tar = subprocess.run(["git", "archive", "HEAD", "--", *PATHS], cwd=ROOT, capture_output=True, check=True).stdout
dst = os.path.join(SITE, "oyun")
shutil.rmtree(dst, ignore_errors=True)
os.makedirs(dst)
tarfile.open(fileobj=io.BytesIO(tar)).extractall(dst, filter="data")
v = json.load(open(os.path.join(dst, "version.json"), encoding="utf-8"))["v"]
if "– v" + v + "</title>" not in open(os.path.join(dst, "index.html"), encoding="utf-8").read():
    sys.exit("version.json ile index.html sürümü uyuşmuyor")
print("Kopyalandı: v" + v + " → " + dst)
