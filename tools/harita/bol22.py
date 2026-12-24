# Takım Savaşı (2v2) haritasının 22 bölgesini illerden kurar ve data/map22.js dosyasını yazar
#   python3 -I tools/harita/bol22.py      (sonra tools/harita/orta.py: kale yerleri; en son tools/surum.py)
# Bölünme burada değiştirilir: her bölge derli toplu olsun, büyüklükler birbirine yakın kalsın, haritanın ortasında üst üste küçük parça olmasın (kullanıcı isteği, 24 Aralık 2026).
import collections, json, math, os, re

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOLGE = {
    "Trakya": "Edirne,Kırklareli,Tekirdağ,İstanbul,Gelibolu",
    "İstanbul": "İstanbul Anadolu,Kocaeli,Sakarya,Düzce,Bolu,Zonguldak,Bartın,Karabük",
    "G.Marmara": "Çanakkale,Balıkesir,Bursa,Yalova",
    "K.Ege": "İzmir,Manisa,Uşak",
    "G.Ege": "Aydın,Muğla,Denizli",
    "Eskişehir": "Kütahya,Bilecik,Eskişehir,Afyonkarahisar",
    "B.Akdeniz": "Antalya,Burdur,Isparta",
    "Kastamonu": "Kastamonu,Sinop,Çankırı",
    "Ankara": "Ankara,Kırıkkale,Kırşehir",
    "Konya": "Konya",
    "Mersin": "Mersin,Karaman",
    "O.Karadeniz": "Samsun,Amasya,Çorum,Yozgat",
    "Kayseri": "Kayseri,Nevşehir,Niğde,Aksaray",
    "D.Akdeniz": "Adana,Osmaniye,Hatay,Kahramanmaraş,Gaziantep,Kilis",
    "Sivas": "Ordu,Tokat,Sivas",
    "D.Karadeniz": "Trabzon,Giresun,Gümüşhane,Bayburt,Erzincan",
    "Şanlıurfa": "Şanlıurfa,Adıyaman,Malatya",
    "Elazığ": "Tunceli,Elazığ,Bingöl,Diyarbakır",
    "Erzurum": "Artvin,Rize,Erzurum",
    "Mardin": "Şırnak,Mardin,Batman,Siirt,Bitlis,Muş",
    "Kars": "Ardahan,Kars,Iğdır,Ağrı",
    "Van": "Van,Hakkari",
}
BOGAZ = [("Trakya", "İstanbul"), ("Trakya", "G.Marmara")]  # boğazların iki yakası komşudur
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


if __name__ == "__main__":
    P, ad = iller(), list(BOLGE)
    B = {x: k for k, v in enumerate(BOLGE.values()) for x in v.split(",")}
    assert len(ad) == 22 and sorted(B) == sorted(n for n, _ in P), sorted(set(B) ^ {n for n, _ in P})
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
        sd.append(B36[ad.index("Trakya") + 1] + B36[ad.index("İstanbul") + 1])
    print("boğaz çizgisi:", orta)
    for a, b in BOGAZ:
        sinir[tuple(sorted((ad.index(a), ad.index(b))))] += 1000
    RN = [sorted({b if a == q else a for (a, b), u in sinir.items() if q in (a, b) and u >= EN_KISA}) for q in range(22)]
    print("çok kısa olduğu için komşuluk sayılmayan:", [(ad[a], ad[b], round(u, 1)) for (a, b), u in sinir.items() if u < EN_KISA])
    for q, r in enumerate(RN):
        print("  ", ad[q], "→", ", ".join(ad[j] for j in r))
    p = os.path.join(KOK, "data", "map22.js")
    V = {"names": ad, "lists": list(BOLGE.values()), "RN": RN, "LP": [[0, 0]] * 22, "LR": [0] * 22, "BRD": "".join(brd), "SD": "".join(sd)}
    open(p, "w", encoding="utf-8").write("(self.FA_D=self.FA_D||{}).map22=" + json.dumps(V, ensure_ascii=False) + ";\n")
    print(len(brd), "sınır parçası,", os.path.getsize(p), "bayt")
