#!/usr/bin/env python3
"""data/*.js veri dosyalarını okuma/yazma yardımcısı.

Örnek (yeni soru ekleme):
  import sys; sys.path.insert(0, "tools"); import veri
  b = veri.oku("bank")
  yeni = max(x["i"] for x in b["mc"] + b["num"]) + 1
  b["mc"].append({"i": yeni, "c": "Tarih", "q": "…", "a": "…", "w": ["…", "…", "…"], "d": 2})
  veri.yaz("bank", b)
Sonra: python3 -I tools/surum.py X.YY "Yeni|… eklendi."
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _yol(ad):
    return os.path.join(ROOT, "data", ad + ".js")


def _on(ad):
    return "(self.FA_D=self.FA_D||{})." + ad + "="


def oku(ad):
    t = open(_yol(ad), encoding="utf-8").read()
    if not t.startswith(_on(ad)):
        raise ValueError(ad + ".js beklenen biçimde başlamıyor")
    return json.loads(t[len(_on(ad)):].rstrip().rstrip(";"))


def yaz(ad, veri):
    j = json.dumps(veri, ensure_ascii=False, separators=(",", ":"))
    j = j.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    open(_yol(ad), "w", encoding="utf-8").write(_on(ad) + j + ";\n")
