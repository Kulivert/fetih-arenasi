# İki haritayı illerden kurar: Takım Savaşı (2v2, 20 bölge) → data/map20.js, 3 kişilik (18 bölge) → js/oyun.js (RG, BRD, RBS, RN)
#   python3 -I tools/harita/bol.py      (sonra tools/harita/orta.py: kale yerleri; en son tools/surum.py)
# Bölünme burada değiştirilir: her bölge derli toplu olsun, büyüklükler birbirine yakın kalsın, haritanın ortasında üst üste küçük parça olmasın (kullanıcı isteği, 24 Aralık 2026).
import collections, json, math, os, re

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# 20 bölge: dört kaleden sonra kalan 16 bölge dörder dörder dağıtılır, sona artık kalmaz (kullanıcı isteği, 27 Aralık 2026).
BOLGE = {
    "Trakya": "Edirne,Kırklareli,Tekirdağ,İstanbul,Gelibolu",
    "B.Karadeniz": "İstanbul Anadolu,Kocaeli,Sakarya,Düzce,Zonguldak,Bartın,Karabük,Kastamonu,Çankırı",
    "G.Marmara": "Çanakkale,Balıkesir,Bursa,Yalova,Bilecik",
    "K.Ege": "İzmir,Manisa,Uşak,Kütahya",
    "G.Ege": "Aydın,Muğla,Denizli,Burdur",
    "Eskişehir": "Eskişehir,Afyonkarahisar,Isparta",
    "Akdeniz": "Antalya,Karaman,Mersin",
    "Ankara": "Ankara,Bolu,Kırıkkale",
    "Konya": "Konya",
    "Kapadokya": "Aksaray,Nevşehir,Kırşehir,Yozgat",
    "Çukurova": "Adana,Niğde,Kayseri",
    "O.Karadeniz": "Samsun,Sinop,Çorum,Amasya",
    "Sivas": "Ordu,Tokat,Sivas",
    "Hatay": "Hatay,Osmaniye,Kahramanmaraş,Gaziantep,Kilis,Malatya",
    "D.Karadeniz": "Artvin,Rize,Trabzon,Giresun,Gümüşhane,Bayburt",
    "Elazığ": "Erzincan,Tunceli,Elazığ,Bingöl",
    "Şanlıurfa": "Şanlıurfa,Adıyaman,Diyarbakır",
    "Erzurum": "Erzurum,Ardahan,Kars",
    "Mardin": "Şırnak,Mardin,Batman,Siirt,Bitlis,Muş",
    "Van": "Van,Hakkari,Ağrı,Iğdır",
}
# 3 kişilik (klasik) harita, 18 bölge (v7.00, kullanıcı istedi). Sıra önemli: eğitim maçı 11, 16 ve 2 numaralı bölgelere başkent kurar, hazineyi 5'e koyar.
BOLGE18 = {
    "Trakya": "Edirne,Kırklareli,Tekirdağ,İstanbul,Gelibolu",
    "B.Karadeniz": "İstanbul Anadolu,Kocaeli,Sakarya,Düzce,Zonguldak,Bartın,Karabük,Kastamonu,Çankırı",
    "G.Marmara": "Çanakkale,Balıkesir,Bursa,Yalova",
    "Eskişehir": "Bilecik,Eskişehir,Afyonkarahisar,Isparta",
    "Sivas": "Ordu,Tokat,Sivas",
    "O.Karadeniz": "Samsun,Sinop,Çorum,Amasya,Yozgat",
    "D.Karadeniz": "Trabzon,Giresun,Gümüşhane,Bayburt,Erzincan,Tunceli",
    "K.Ege": "İzmir,Manisa,Uşak,Kütahya",
    "G.Ege": "Aydın,Muğla,Denizli,Burdur",
    "Akdeniz": "Antalya,Karaman,Mersin",
    "Çukurova": "Adana,Hatay,Niğde,Nevşehir,Kayseri",
    "Ankara": "Ankara,Bolu,Kırıkkale,Kırşehir",
    "Konya": "Konya,Aksaray",
    "Elazığ": "Malatya,Elazığ,Bingöl,Diyarbakır",
    "Şanlıurfa": "Şanlıurfa,Gaziantep,Kilis,Kahramanmaraş,Osmaniye,Adıyaman",
    "Mardin": "Şırnak,Mardin,Batman,Siirt,Bitlis,Muş",
    "Van": "Kars,Iğdır,Ağrı,Van,Hakkari",
    "Erzurum": "Ardahan,Artvin,Rize,Erzurum",
}
BOGAZ = [("Trakya", "B.Karadeniz"), ("Trakya", "G.Marmara")]  # boğazların iki yakası komşudur
EN_KISA = 10  # bundan kısa ortak sınır (harita birimi) komşuluk sayılmaz: haritada görünmez
B36 = "0123456789abcdefghijklmnopqrstuvwxyz"


def halkalar(d):
    """svg yolu -> kapalı halkalar (0,1 duyarlıkta mutlak noktalar)"""
    o, c, x, y, sx, sy = [], [], 0.0, 0.0, 0.0, 0.0
    for m in re.finditer(r"([MmLlz])([^MmLlz]*)", d):
        t, v, k = m[1], [float(q) for q in re.findall(r"-?\d*\.?\d+", m[2])], 0
        if t == "z":
            o.append(c)
            c, x, y = [], sx, sy
            continue
        if t in "Mm":
            x, y = (v[0], v[1]) if t == "M" else (x + v[0], y + v[1])
            sx, sy, c, k, t = x, y, [(round(x, 1), round(y, 1))], 2, "L" if t == "M" else "l"
        while k < len(v):
            x, y = (v[k], v[k + 1]) if t == "L" else (x + v[k], y + v[k + 1])
            c.append((round(x, 1), round(y, 1)))
            k += 2
    return [c for c in o if len(c) > 2]


def iller():
    s = open(os.path.join(KOK, "js", "oyun.js"), encoding="utf-8").read()
    i = s.index("const P=[")
    return re.findall(r'n:"([^"]+)",d:"([^"]+)"', s[i : s.index("\n", i)])


def kur(BOLGE, NB, BOGAZ):
    P, ad = iller(), list(BOLGE)
    B = {x: k for k, v in enumerate(BOLGE.values()) for x in v.split(",")}
    assert len(ad) == NB and sorted(B) == sorted(n for n, _ in P), sorted(set(B) ^ {n for n, _ in P})
    K = collections.OrderedDict()  # kenar -> [(bölge, yönlü kenar)], yön: bölge çizginin sağında (y aşağı)
    for n, d in P:
        for c in halkalar(d):
            cift = list(zip(c, c[1:] + c[:1]))
            ters = sum(a[0] * b[1] - b[0] * a[1] for a, b in cift) < 0
            for a, b in cift:
                if a != b:
                    K.setdefault((min(a, b), max(a, b)), []).append((B[n], (b, a) if ters else (a, b)))
    say = lambda v: str(int(v)) if v == int(v) else str(v)
    brd, sd, sinir = [], [], collections.Counter()
    for k, v in K.items():
        r = {q for q, _ in v}
        if len(v) > 1 and len(r) < 2:
            continue
        a, yon = v[0]
        b = next((q for q, _ in v if q != a), -1)
        brd.append("M%s %sL%s %s" % tuple(say(q) for p in yon for q in p))
        sd.append(B36[a + 1] + B36[b + 1])
        if b >= 0:
            sinir[tuple(sorted((a, b)))] += math.dist(*k)
    # İstanbul Boğazı haritada görünmeyecek kadar dar: iki bölge tek parça gibi durmasın diye boğazın ortasına sınır çizilir (kuzeyden güneye, Trakya çizginin sağında)
    kiyi = lambda ad: [p for n, d in P if n == ad for c in halkalar(d) for p in c]
    dogu = kiyi("İstanbul Anadolu")
    orta = []
    for p in sorted(kiyi("İstanbul"), key=lambda p: p[1]):
        q = min(dogu, key=lambda q: math.dist(p, q))
        if p[0] > 200 and math.dist(p, q) < 3 and (not orta or (p[1] + q[1]) / 2 - orta[-1][1] > 1.1):
            orta.append((round((p[0] + q[0]) / 2, 1), round((p[1] + q[1]) / 2, 1)))
    for p, q in zip(orta, orta[1:]):
        brd.append("M%s %sL%s %s" % tuple(say(v) for v in p + q))
        sd.append(B36[ad.index("Trakya") + 1] + B36[B["İstanbul Anadolu"] + 1])
    print("boğaz çizgisi:", orta)
    for a, b in BOGAZ:
        sinir[tuple(sorted((ad.index(a), ad.index(b))))] += 1000
    RN = [sorted({b if a == q else a for (a, b), u in sinir.items() if q in (a, b) and u >= EN_KISA}) for q in range(NB)]
    print("çok kısa olduğu için komşuluk sayılmayan:", [(ad[a], ad[b], round(u, 1)) for (a, b), u in sinir.items() if u < EN_KISA])
    for q, r in enumerate(RN):
        print("  ", ad[q], "→", ", ".join(ad[j] for j in r))
    return ad, RN, "".join(brd), "".join(sd)


if __name__ == "__main__":
    ad, RN, BRD, SD = kur(BOLGE, 20, BOGAZ)
    p = os.path.join(KOK, "data", "map20.js")
    V = {"names": ad, "lists": list(BOLGE.values()), "RN": RN, "LP": [[0, 0]] * 20, "LR": [0] * 20, "BRD": BRD, "SD": SD}
    open(p, "w", encoding="utf-8").write("(self.FA_D=self.FA_D||{}).map20=" + json.dumps(V, ensure_ascii=False) + ";\n")
    ad, RN, BRD, SD = kur(BOLGE18, 18, BOGAZ)
    p = os.path.join(KOK, "js", "oyun.js")
    s = open(p, encoding="utf-8").read()
    for kalip, yaz in (
        (r"const RG=\[\[.*?\]\]\.map", "const RG=" + json.dumps(list(BOLGE18.items()), ensure_ascii=False, separators=(",", ":")) + ".map"),
        (r'const BRD=mk\("path",\{d:"[^"]*"', 'const BRD=mk("path",{d:"' + BRD + '"'),
        (r'return E\}\)\("[0-9a-z]*"', 'return E})("' + SD + '"'),
        (r"const RN=\[\[.*?\]\]\.map", "const RN=" + json.dumps(RN) + ".map"),
    ):
        s, a = re.subn(kalip, lambda _: yaz, s)
        assert a == 1, kalip
    open(p, "w", encoding="utf-8").write(s)
