#!/usr/bin/env python3
"""Maç içi tepki yüzlerini (data/yuz.js) üretir.

Kullanım: python3 -I tools/yuz.py KAYNAK_KLASÖRÜ
Kaynak: github.com/microsoft/fluentui-emoji, assets/<Ad>/3D/<ad>_3d.png (256 px, MIT lisansı). Dosya adındaki "_3d" eki atılır.
Anahtarlar oyundaki tepki numaralarıdır (e0-e5 ücretsiz, f0-f4 Havalı Yüzler, f10-f14 Muzip Yüzler), sırası değişmez.
"""
import base64, io, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter

K = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "yuz.js")
Y = {"e0": None, "e1": None, "e2": "smiling_face_with_heart-eyes", "e3": None,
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


def damla(boy):
    """Kendi çizimimiz: sivri uçlu, camsı gözyaşı."""
    import math
    B = 8
    w, h = boy * B, round(boy * 1.45) * B
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    r = w * 0.46
    cy = h - r - 2 * B
    N = []
    for i in range(181):  # alt yarım daire, sonra iki yandan uca içbükey kavis
        a = math.radians(i)
        N.append((w / 2 + r * math.cos(a), cy + r * math.sin(a)))
    U = []
    for i in range(1, 41):
        t = i / 40
        U.append((r * (1 - t) ** 1.25 * (1 + 0.55 * t), cy - t * (cy - 2 * B)))
    N += [(w / 2 - x, y) for x, y in U] + [(w / 2 + x, y) for x, y in U[::-1]]
    d.polygon(N, fill=255)
    g = Image.new("RGBA", (1, h))
    for y in range(h):
        t = y / h
        g.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip((205, 240, 255), (28, 132, 240))) + (255,))
    z = g.resize((w, h))
    ic = ImageChops.subtract(m, ImageChops.offset(m, -round(w * .09), -round(h * .05))).filter(ImageFilter.GaussianBlur(w * .05))
    z = Image.composite(Image.new("RGBA", (w, h), (12, 84, 190, 255)), z, ic.point(lambda v: v * 0.75))
    p = Image.new("L", (w, h), 0)
    ImageDraw.Draw(p).ellipse((w * .24, h * .50, w * .44, h * .74), fill=235)
    z = Image.composite(Image.new("RGBA", (w, h), (255, 255, 255, 255)), z, p.filter(ImageFilter.GaussianBlur(w * .03)))
    z.putalpha(m)
    return z.resize((w // B, h // B), Image.LANCZOS)


def yuz(k):
    if Y[k]:
        z = Image.new("RGBA", (256, 256))
        im = ac(Y[k])
        z.alpha_composite(im)
        return z
    z = Image.new("RGBA", (256, 256))
    if k == "e0":  # gülmekten ağlama: gülen yüz + yanlara savrulan iki gözyaşı
        z.alpha_composite(ac("grinning_face_with_smiling_eyes"))
        koy(z, damla(44), 44, 6, 88, -38, 3)
        koy(z, damla(44), 44, 180, 88, 38, 3)
    elif k == "e1":  # ağlama: parlak gözlü üzgün yüz + iki gözyaşı (hazır setteki mavi şeritli yüz beğenilmedi)
        z.alpha_composite(ac("pleading_face"))
        koy(z, damla(46), 46, 30, 132, 0, 3)
        koy(z, damla(38), 38, 184, 140, 0, 3)
    elif k == "f1":  # kral: yüz + taç
        koy(z, ac("slightly_smiling_face"), 192, 32, 64)
        koy(z, ac("crown"), 118, 69, 0, 0, 6)
    else:  # beğeni: yüz + başparmak
        koy(z, ac("smiling_face_with_smiling_eyes"), 216, 8, 12)
        koy(z, ac("thumbs_up"), 108, 134, 104, -8, 7)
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
