# Fetih Arenası – Çalışma Kuralları

Tek dosyalık Türkçe bilgi yarışması ve bölge fethi oyunu. Kaynak: `index.html` (içinde soru bankası var, ~5 MB). Site GitHub Pages'te, Android uygulaması WebView kabuğu. Online taraf Supabase.

## İletişim
- Cevaplar kısa ve Türkçe. Öneriler "istersen" diye sunulur.
- Neyin test edildiğini ve edilmediğini açıkça söyle. Testler masaüstü Chrome simülasyonunda yapılır. Gerçek telefon ve gerçek online backend ile test edilmedi, bunu doğrulanmış gibi anlatma.
- Kullanıcı onay vermeden oyuna yeni özellik ya da yorum ekleme. "Arkadaşla asenkron düello" istenene kadar yapılmaz.

## Oyun arayüzü kuralları
- Oyunda hiçbir yerde emoji kullanılmaz. Kendi çizdiğimiz SVG simgeler kullanılır.
- Düz/sade mesaj kutusu olmaz. Bildirimler animasyonlu kart olarak gösterilir.
- Amatör, uzun açıklama metinleri eklenmez. Arayüz metni kısa ve resmî olur.
- "Triviador" ve "Bil ve Fethet" adları oyunda geçmez.

## Her değişiklikte yapılacaklar (main'e gider)
1. `index.html` başlığındaki sürümü artır: `Fetih Arenası – vX.YY Beta`.
2. Güncelleme notunu (RELN) listenin en üstüne ekle: `  NNN:["Yeni|metin","İyileştirme|metin","Düzeltme|metin"],`. NNN, sürümün noktasız hâli (4.77 → 477). Resmî dil: "… eklendi.", "… sorunu düzeltildi."
3. `sw.js` ilk satırı: `const V="fa-X.YY-<index.html bayt sayısı>";`. Sayıyı index.html'deki SON düzenlemeden sonra hesapla. `sw.js`'i önce oku, sonra yaz. Dosyayı okumadan `open('sw.js','w')` ile açma, dosya boşalır.
4. `version.json`: `{"v":"X.YY","apk":4}` (apk numarasını artırmadan önce aynı imzalı APK siteye konmalı).
5. Sözdizimi kontrolü: JSON olmayan `<script>` bloklarını çıkarıp `node --check` ile çalıştır (şu an 9 blok).
6. `jtest_tmp.html` varsa sil.
7. `git add -A`, commit, `git push origin main`.

Sürüm artmazsa oyunculara "Güncelle" çıkmaz. Farklı sürümdeki oyuncular online eşleşmez.

## Dikkat
- `index.html` içinde 4 MB'lık base64/JSON satırları var. Bunların üstünde grep/regex çalıştırma, python ile dilimle.
- Soru bankası `<script type="application/json" id="bank">` içinde: `{mc:[...],num:[...]}`. Kimlikler benzersiz, yeni kimlik = en büyük + 1. Kesme işareti olarak ’ kullanılır. Zorluk `d` (yoksa kolay, 2 orta, 3 zor).
- Ana betiğin üst düzey sembolleri global, ama online/mağaza/profil kodu (OLH) kapalı bir blok içinde. Dışarıdan erişim gerekirse `window`'a aç.
- Takım Savaşı (2v2) değişkenleri: `M4`, `B4[]`, `M4P[]`. Botlar 2v2'de her zaman Orta zorlukta ve joker kullanır.
- Her oyuncu çevrimiçi oyunda kendi menüdeki "sonraki oyun" renklerini görür. Renkler online'a taşınmaz.

## Supabase ve gizlilik
- SQL dosyalarını (`supabase-vNNN.sql`) kullanıcı kendi Supabase'inde çalıştırır. Asla kendin çalıştırma. Son dosya: `supabase-v280.sql` (çalıştırıldığı doğrulanmadı).
- Service-role anahtarı, şifre ya da keystore bilgisi sohbette istenmez, depoya yazılmaz. Depo public.
- Ücretli bir şey açılmaz. Kart istenirse durup kullanıcıya sorulur.
- Hukuki/vergi konularında mali müşavire ya da avukata yönlendir.

## Test
- Yerel sunucu: `python3 -m http.server 8765` (aynı komutta başlat, kabuk dizini sıfırlanır).
- Depodaki test: `tests/ekran-testi.py`. Botlu oyun duman testi depoda yok, gerekirse playwright ile sayfayı açıp botlu oyun başlatıp sayfa hatası olup olmadığına bak. Proxy'nin accounts.google.com ve cdn.jsdelivr.net için verdiği 403'ler zararsızdır.
