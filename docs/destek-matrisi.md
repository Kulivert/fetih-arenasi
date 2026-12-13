# Destek Matrisi – Fetih Arenası

Oyun tek sayfa HTML; GitHub Pages + Android WebView (APK). Arayüz yatay çalışır, dikey cihazda CSS ile 90° döndürülür.

## Otomatik ekran testi (her sürümde)

`python3 -I tests/ekran-testi.py /tmp/matrix` (hızlı: `--hızlı`, 5 boyut)

15 ekran boyutu × 7 sahne (menü, ayarlar, joker kataloğu, joker seçimi, harita, şıklı soru, tahmin sorusu).

| Yön | Boyutlar |
|---|---|
| Yatay | 568x320, 640x360, 667x375, 740x360, 844x390, 915x412, 932x430, 1024x768, 1280x800 |
| Dikey | 320x568, 360x640, 375x667, 390x844, 412x915, 768x1024 |

Denetlenenler: ekran dışına taşma, 22 px altı dokunma alanı, kesilen yazı, üst üste binen butonlar, JS hatası. Çıktı: `rapor.json` + ekran görüntüleri.

Kapsam dışı (elle/gerçek cihaz): çevrimiçi/arkadaş ekranları, Supabase, ses, performans.

## Oyun testi (her sürümde)

`python3 -I tests/oyun-testi.py` (hızlı: `--hızlı`)

Soru bankası denetimi, 3 kişilik ve 2v2 botlu oyunda sayfa hatası, kare hızı ve bellek ölçümü, service worker ile çevrimdışı açılış. Gerçek cihaz ölçümü için `docs/yayin-oncesi.md`.

## Bilinen kurallar

- Dikey modda `vh/vw` birimleri döndürülmüş ekranla uyuşmaz; bu yüzden CSS'te `calc(N*var(--vh))` / `var(--vw)` kullanılır (dikeyde yer değiştirir). Yeni CSS'te çıplak `vh/vw` kullanma.
- Dokunma hedefleri en az ~30 px; görsel olarak küçük butonlarda dikey padding + negatif margin kullan.

## Sonraki aşama (hesap/test kullanıcısı gerekir)

1. Gerçek cihaz çiftliği (Firebase Test Lab / BrowserStack)
2. Minimum Android sürümü ve eski WebView denetimi
3. 20–50 kişilik kapalı beta, Play Console'da kademeli yayın
