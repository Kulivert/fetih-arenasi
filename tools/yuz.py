#!/usr/bin/env python3
"""Maç içi tepki yüzlerini (data/yuz.js) üretir.

Kullanım: python3 -I tools/yuz.py KAYNAK_KLASÖRÜ
Kaynak: github.com/microsoft/fluentui-emoji, assets/<Ad>/3D/<ad>_3d.png (256 px, MIT lisansı). Dosya adındaki "_3d" eki atılır.
Anahtarlar oyundaki tepki numaralarıdır (e0-e5 ücretsiz, f0-f4 Havalı Yüzler, f10-f14 Muzip Yüzler), sırası değişmez.
"""
import base64, io, os, sys
from PIL import Image, ImageFilter

K = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "yuz.js")
Y = {"e0": "face_with_tears_of_joy", "e1": "loudly_crying_face", "e2": "smiling_face_with_heart-eyes", "e3": None,
     "e4": "astonished_face", "e5": "pouting_face", "f0": "smiling_face_with_sunglasses", "f1": None, "f2": "sleeping_face",
     "f3": "winking_face", "f4": "squinting_face_with_tongue", "f10": "star-struck", "f11": "thinking_face", "f12": "cold_face",
     "f13": "fearful_face", "f14": "smiling_face_with_horns"}


def ac(ad):
    return Image.open(os.path.join(K, ad + ".png")).convert("RGBA")


def koy(zemin, im, boy, x, y, aci=0, golge=0):
    im = im.crop(im.getbbox())
    im = im.resize((boy, round(im.height * boy / im.width)), Image.LANCZOS)
    if aci:
        im = im.rotate(aci, Image.BICUBIC, expand=True)
    if golge:  # üstteki parçanın yüze düşen yumuşak gölgesi (yalnız yüzün içinde)
        g = Image.new("L", zemin.size, 0)
        g.paste(im.getchannel("A").point(lambda v: v * 0.55), (x, y + golge))
        g = g.filter(ImageFilter.GaussianBlur(golge))
        a = zemin.getchannel("A")
        zemin.paste(Image.new("RGBA", zemin.size, "#8a3a10"), (0, 0), Image.composite(g, Image.new("L", zemin.size, 0), a))
        zemin.putalpha(a)
    zemin.alpha_composite(im, (x, y))


def yuz(k):
    if Y[k]:
        z = Image.new("RGBA", (256, 256))
        im = ac(Y[k])
        z.alpha_composite(im)
        return z
    z = Image.new("RGBA", (256, 256))
    if k == "f1":  # kral: yüz + taç
        koy(z, ac("slightly_smiling_face"), 192, 32, 64)
        koy(z, ac("crown"), 118, 69, 0, 0, 6)
    else:  # beğeni: yüz + başparmak
        koy(z, ac("smiling_face_with_smiling_eyes"), 216, 8, 12)
        koy(z, ac("thumbs_up"), 116, 134, 112, -8, 7)
    return z


T = 192
D = {}
for k in Y:
    im = yuz(k).resize((T - 12, T - 12), Image.LANCZOS)
    z = Image.new("RGBA", (T, T))
    a = Image.new("L", (T, T), 0)
    a.paste(im.getchannel("A").point(lambda v: v * 0.5), (6, 11))
    z.paste(Image.new("RGBA", (T, T), "#04101e"), (0, 0), a.filter(ImageFilter.GaussianBlur(4)))
    z.alpha_composite(im, (6, 4))
    b = io.BytesIO()
    z.save(b, "WEBP", quality=88, method=6, alpha_quality=90)
    D[k] = base64.b64encode(b.getvalue()).decode()
with open(OUT, "w", encoding="utf-8") as f:
    f.write("// maç içi tepki yüzleri (webp, 192 px): tools/yuz.py. Fluent Emoji, Copyright (c) Microsoft Corporation, MIT lisansı\nFA_D.yuz={"
            + ",".join('"%s":"%s"' % x for x in D.items()) + "};\n")
print(OUT, os.path.getsize(OUT))
