# Mağaza dengesi

`tools/magaza-denge.py` üretir, elle düzenleme. Ölçümler `tools/denge-olcum.js` (yüz binlerce benzetim maçı) ve ekran görüntülerinden.

- Düzenli oyuncu (günde 5 maç) günde yaklaşık 282 altın ve 404 TP kazanır: seviye 10 yaklaşık 7, seviye 20 yaklaşık 26 gün.
- **Joker puanı** = kazanma oranına katkının yarısı + maç puanına katkının yarısı (27 puan = 1). Fiyat = 300 + 190 x puan.
- **Görsel puanı** = 0,3 x görünürlük + 0,4 x ölçülen etki + 0,3 x tema. Fiyat puanla katlanarak artar.
- **Seviye:** ürünün fiyatının 1 katı (Sıradan), 2 katı (Nadir), 2,5 katı (Destansı) ya da 3,5 katı (Efsanevi) altını kazanana kadar ulaşılan seviye.
- Sezon koleksiyonunun bütün ürünleri Efsanevi sayılır (kullanıcı kuralı). Fiyat ve seviyeleri yine puandan gelir.
- Görünürlük ve tema puanları yargıdır, ölçüm değildir. Etki, kazanma oranı, gelir ölçülmüştür.

## Jokerler

| Ürün | Kazanmaya katkı | Maç puanı | Puan | Nadirlik | Fiyat | Seviye |
|---|---|---|---|---|---|---|
| Tam Cevap | +%5,4 | +147 | 5,4 | Efsanevi | 1350 | 18 |
| Çifte Saldırı | +%5,3 | +120 | 4,9 | Efsanevi | 1200 | 16 |
| Doğru Cevap | +%4,4 | +128 | 4,6 | Efsanevi | 1150 | 15 |
| Tahmin Joker Slotu | +%4,6 | +83 | 3,8 | Destansı | 1050 | - |
| Kalkan | +%2,3 | +120 | 3,4 | Destansı | 950 | 11 |
| Harita Joker Slotu | +%4,5 | +52 | 3,2 | Destansı | 900 | - |
| Sabotaj | +%3,0 | +80 | 3,0 | Destansı | 850 | 9 |
| Köprü | +%0,7 | +101 | 2,2 | Nadir | 700 | 6 |
| Casus | +%2,1 | +60 | 2,2 | Nadir | 700 | 6 |
| Soru Değiştir | +%1,9 | +59 | 2,0 | Nadir | 700 | 6 |
| İki Deneme | +%2,0 | +51 | 1,9 | Nadir | 650 | 5 |
| Şıklı Joker Slotu | +%2,7 | +20 | 1,7 | Nadir | 650 | - |
| Kategori | +%0,9 | +28 | 1,0 | Sıradan | 500 | 2 |

## Görsel ürünler

| Ürün | Tür | Görünürlük | Etki | Tema | Puan | Nadirlik | Fiyat | Seviye |
|---|---|---|---|---|---|---|---|---|
| Anka (Sezon 1) | Avatar | 9,0 | 10,0 | 10,0 | 9,7 | Efsanevi | 2450 | 20 |
| Anka Kanatları (Sezon 1) | Çerçeve | 10,0 | 8,3 | 10,0 | 9,3 | Efsanevi | 2100 | 18 |
| Cihan Hakimi | Unvan | 9,0 | 9,0 | 10,0 | 9,3 | Efsanevi | 2100 | 18 |
| Küllerinden Doğan (Sezon 1) | Unvan | 9,0 | 9,0 | 10,0 | 9,3 | Efsanevi | 2100 | 18 |
| Fatih | Unvan | 9,0 | 9,0 | 9,5 | 9,2 | Efsanevi | 1950 | 18 |
| Arenanın Efendisi | Unvan | 9,0 | 9,0 | 9,0 | 9,0 | Efsanevi | 1850 | 17 |
| Kor Halkası | Çerçeve | 10,0 | 8,1 | 9,0 | 9,0 | Efsanevi | 1800 | 17 |
| Büyük Fetih Çerçevesi | Çerçeve | 10,0 | 8,2 | 8,5 | 8,8 | Efsanevi | 1700 | 16 |
| Anka Yükselişi (Sezon 1) | Efekt | 6,0 | 9,7 | 10,0 | 8,7 | Efsanevi | 1600 | 13 |
| Elmas Çerçeve | Çerçeve | 10,0 | 7,0 | 9,5 | 8,7 | Destansı | 1600 | 13 |
| Altın Taç | Çerçeve | 10,0 | 8,0 | 8,0 | 8,6 | Destansı | 1550 | 13 |
| Firavun Tacı | Çerçeve | 10,0 | 7,7 | 8,0 | 8,5 | Destansı | 1450 | 12 |
| Kutup Tacı | Çerçeve | 10,0 | 7,6 | 8,0 | 8,4 | Destansı | 1450 | 12 |
| Ejder Çerçevesi | Çerçeve | 10,0 | 7,1 | 8,5 | 8,4 | Destansı | 1450 | 12 |
| Aslan Kral | Avatar | 9,0 | 7,9 | 8,5 | 8,4 | Destansı | 1450 | 12 |
| Okyanus Tacı | Çerçeve | 10,0 | 7,8 | 7,5 | 8,4 | Destansı | 1400 | 12 |
| Fırtına Kanatları | Çerçeve | 10,0 | 7,3 | 8,0 | 8,3 | Destansı | 1400 | 12 |
| Ay Tacı | Çerçeve | 10,0 | 7,2 | 8,0 | 8,3 | Destansı | 1350 | 12 |
| Arena Boynuzları | Çerçeve | 10,0 | 7,6 | 7,0 | 8,2 | Destansı | 1300 | 11 |
| Gölge Çerçevesi | Çerçeve | 10,0 | 6,9 | 7,5 | 8,0 | Destansı | 1200 | 11 |
| Ejderha | Avatar | 9,0 | 6,4 | 9,0 | 8,0 | Destansı | 1200 | 11 |
| Yıldırım Çerçevesi | Çerçeve | 10,0 | 7,1 | 7,0 | 7,9 | Destansı | 1200 | 11 |
| Serdar | Unvan | 9,0 | 7,0 | 8,0 | 7,9 | Destansı | 1150 | 11 |
| Kum Çerçevesi | Çerçeve | 10,0 | 7,1 | 6,5 | 7,8 | Destansı | 1100 | 10 |
| Çöl Hükümdarı | Unvan | 9,0 | 7,0 | 7,5 | 7,8 | Destansı | 1100 | 10 |
| Ejder Süvarisi | Unvan | 9,0 | 7,0 | 7,5 | 7,8 | Destansı | 1100 | 10 |
| Dalga Çerçevesi | Çerçeve | 10,0 | 7,0 | 6,0 | 7,6 | Destansı | 1050 | 10 |
| Gölge Avcısı | Unvan | 9,0 | 7,0 | 7,0 | 7,6 | Destansı | 1050 | 10 |
| Mehter Marşı | Müzik | 3,0 | 9,8 | 9,0 | 7,5 | Destansı | 1000 | 10 |
| Kaplan | Avatar | 9,0 | 7,5 | 6,0 | 7,5 | Destansı | 1000 | 10 |
| Altın | Takım rengi | 10,0 | 6,0 | 7,0 | 7,5 | Destansı | 1000 | 10 |
| Gece | Takım rengi | 10,0 | 6,0 | 7,0 | 7,5 | Destansı | 1000 | 10 |
| Sarsılmaz | Unvan | 9,0 | 7,0 | 6,5 | 7,5 | Destansı | 950 | 10 |
| Strateji Ustası | Unvan | 9,0 | 7,0 | 6,5 | 7,5 | Destansı | 950 | 10 |
| Kobra | Avatar | 9,0 | 6,5 | 7,0 | 7,4 | Destansı | 950 | 10 |
| Buz Patlaması | Efekt | 6,0 | 8,3 | 7,5 | 7,4 | Destansı | 950 | 10 |
| Demir Çerçeve | Çerçeve | 10,0 | 6,3 | 6,0 | 7,3 | Destansı | 900 | 9 |
| Kum Fırtınası | Efekt | 6,0 | 8,2 | 6,5 | 7,0 | Destansı | 800 | 9 |
| Küllerden Doğuş (Sezon 1) | Müzik | 3,0 | 7,8 | 10,0 | 7,0 | Efsanevi | 800 | 9 |
| Gölge Pençesi | Efekt | 6,0 | 6,6 | 8,5 | 7,0 | Destansı | 800 | 9 |
| Gökkuşağı Çerçeve | Çerçeve | 10,0 | 5,7 | 5,5 | 6,9 | Nadir | 750 | 7 |
| Dev Dalga | Efekt | 6,0 | 7,5 | 7,0 | 6,9 | Nadir | 750 | 7 |
| Ateş Çerçevesi | Çerçeve | 10,0 | 5,1 | 6,0 | 6,8 | Nadir | 750 | 7 |
| Çelik Çerçeve | Çerçeve | 10,0 | 5,7 | 5,0 | 6,8 | Nadir | 750 | 7 |
| Şahin | Avatar | 9,0 | 5,0 | 7,0 | 6,8 | Nadir | 750 | 7 |
| Deprem | Efekt | 6,0 | 6,3 | 8,0 | 6,7 | Nadir | 700 | 7 |
| Savaş Davulları | Müzik | 3,0 | 8,5 | 8,0 | 6,7 | Nadir | 700 | 7 |
| Deniz Kurdu | Unvan | 9,0 | 5,0 | 6,5 | 6,6 | Nadir | 700 | 7 |
| Köpek Balığı | Avatar | 9,0 | 4,3 | 7,0 | 6,5 | Nadir | 650 | 6 |
| Fırtına Habercisi | Unvan | 9,0 | 5,0 | 6,0 | 6,5 | Nadir | 650 | 6 |
| Kuzey Bekçisi | Unvan | 9,0 | 5,0 | 6,0 | 6,5 | Nadir | 650 | 6 |
| Altın Yağmuru | Efekt | 6,0 | 7,0 | 6,0 | 6,4 | Nadir | 600 | 6 |
| Kılıç Darbesi | Efekt | 6,0 | 5,5 | 8,0 | 6,4 | Nadir | 600 | 6 |
| Çöl Rüzgârı | Müzik | 3,0 | 8,5 | 7,0 | 6,4 | Nadir | 600 | 6 |
| Hazinedar | Unvan | 9,0 | 5,0 | 5,5 | 6,3 | Nadir | 600 | 6 |
| Panter | Avatar | 9,0 | 3,2 | 7,5 | 6,2 | Nadir | 600 | 6 |
| Bilge | Unvan | 9,0 | 5,0 | 5,0 | 6,2 | Nadir | 550 | 6 |
| Ejder Kükreyişi | Müzik | 3,0 | 7,1 | 8,0 | 6,2 | Nadir | 550 | 6 |
| Kaptanın Zaferi | Müzik | 3,0 | 7,7 | 7,0 | 6,1 | Nadir | 550 | 6 |
| Sancaktar | Unvan | 9,0 | 5,0 | 4,0 | 5,9 | Nadir | 500 | 5 |
| Altın Çerçeve | Çerçeve | 10,0 | 4,2 | 4,0 | 5,9 | Nadir | 500 | 5 |
| Mor | Takım rengi | 10,0 | 4,0 | 4,0 | 5,8 | Nadir | 500 | 5 |
| Turuncu | Takım rengi | 10,0 | 4,0 | 4,0 | 5,8 | Nadir | 500 | 5 |
| Turkuaz | Takım rengi | 10,0 | 4,0 | 4,0 | 5,8 | Nadir | 500 | 5 |
| Pembe | Takım rengi | 10,0 | 4,0 | 4,0 | 5,8 | Nadir | 500 | 5 |
| Fırtına Marşı | Müzik | 3,0 | 6,9 | 7,0 | 5,8 | Nadir | 500 | 5 |
| Kurt | Avatar | 9,0 | 2,3 | 7,0 | 5,7 | Nadir | 450 | 5 |
| Havalı Yüzler | Emoji | 5,0 | 6,0 | 6,0 | 5,7 | Nadir | 450 | 5 |
| Muzip Yüzler | Emoji | 5,0 | 6,0 | 6,0 | 5,7 | Nadir | 450 | 5 |
| Şimşek | Efekt | 6,0 | 3,8 | 7,0 | 5,4 | Nadir | 400 | 5 |
| Boğa | Avatar | 9,0 | 2,9 | 5,0 | 5,4 | Nadir | 400 | 5 |
| Epik Fanfar | Müzik | 3,0 | 5,9 | 7,0 | 5,4 | Nadir | 400 | 5 |
| Alev Fethi | Efekt | 6,0 | 4,1 | 6,0 | 5,2 | Nadir | 400 | 5 |
| Yıldız Yağmuru | Efekt | 6,0 | 4,7 | 5,0 | 5,2 | Nadir | 350 | 5 |
| Muhafız | Unvan | 9,0 | 3,0 | 3,0 | 4,8 | Sıradan | 320 | 2 |
| Gölge Adımları | Müzik | 3,0 | 4,8 | 6,5 | 4,8 | Sıradan | 320 | 2 |
| Zafer Çanları | Müzik | 3,0 | 5,9 | 5,0 | 4,7 | Sıradan | 310 | 2 |
| Akıncı | Unvan | 9,0 | 3,0 | 2,0 | 4,5 | Sıradan | 280 | 2 |
| Zafer Nidaları | Konuşma | 4,0 | 3,0 | 7,0 | 4,5 | Sıradan | 280 | 2 |
| Konfeti | Efekt | 6,0 | 4,3 | 3,0 | 4,4 | Sıradan | 270 | 2 |
| Gümüş Çerçeve | Çerçeve | 10,0 | 1,8 | 2,0 | 4,3 | Sıradan | 260 | 2 |
| Neşeli Kutlama | Müzik | 3,0 | 4,8 | 4,0 | 4,0 | Sıradan | 230 | 2 |
| Rekabet | Konuşma | 4,0 | 3,0 | 5,0 | 3,9 | Sıradan | 220 | 2 |
| Esprili | Konuşma | 4,0 | 3,0 | 5,0 | 3,9 | Sıradan | 220 | 2 |
| Stratejist | Konuşma | 4,0 | 3,0 | 5,0 | 3,9 | Sıradan | 220 | 2 |
| Nazik Oyuncu | Konuşma | 4,0 | 3,0 | 3,0 | 3,3 | Sıradan | 170 | 1 |
| Dostluk | Konuşma | 4,0 | 3,0 | 3,0 | 3,3 | Sıradan | 170 | 1 |

Jokerlerin toplamı 11350, satıştaki görsellerin toplamı 71820 altın.
