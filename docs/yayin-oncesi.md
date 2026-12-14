# Yayın Öncesi Yapılacaklar – Fetih Arenası

Bu adımları yalnızca kullanıcı yapabilir. Hepsi gerçek cihaz, hesap ya da Supabase erişimi gerektirir.

## 1. Supabase

- SQL dosyaları `supabase/sql/` klasöründe. Sırayla, Supabase panelindeki SQL Editor'de çalıştırılır.
- `supabase-v280.sql` (seviye kilidi, fx fiyatları, `jks3`) ve `supabase-v281.sql` (sunucuda kullanıcı adı kuralı) 14 Aralık 2026'da hatasız çalıştırıldı.
- Yetki denetimi 14 Aralık 2026'da yapıldı: yönetici işlemleri sunucuda `is_admin()` ile korunuyor. Ayrıntısı `CLAUDE.md` > Supabase bölümünde.
- **Tam şema yedeği (tek dosya):** Depoda yalnızca sonradan eklenen parçalar var. `profiles` tablosu ve temel fonksiyonların ilk hâli depoda yok. Tam şemayı almak için:
  1. Bilgisayara Supabase CLI kurulur.
  2. `supabase login`, ardından `supabase link --project-ref <proje-kimliği>`.
  3. `supabase db dump --schema public -f supabase/sema.sql`
  
  Veritabanı şifresini CLI kendisi sorar. Şifre sohbete ya da depoya yazılmaz. Çıkan `sema.sql` depoya konursa, sonraki oturumlarda sunucu kodu doğrudan incelenebilir.

## 2. Gerçek cihazda performans ölçümü

Masaüstü simülasyonunda (işlemci 4 kat yavaşlatılmış): kare hızı ortalama 60, en düşük 44-53 fps. Bellek 10-20 MB'ta sabit kaldı. Gerçek telefonda ölçülmedi.

- **iPhone:** iPhone'da Ayarlar > Safari > Gelişmiş > Web Denetçisi açılır. Kabloyla bir Mac'e bağlanır. Mac'teki Safari'de Geliştir menüsünden sayfa seçilir. Zaman Çizelgesi sekmesinde bir oyun kaydedilir. Uzun kareler ve "Layout & Rendering" süreleri not edilir.
- **Android:** Telefonda Geliştirici seçenekleri > USB hata ayıklama açılır. Bilgisayardaki Chrome'da `chrome://inspect` sayfasından WebView seçilir. Performance sekmesinde bir oyun kaydedilir.
- Ölçülecekler: oyun başlangıcı, harita animasyonları, soru açılışı, oyun sonu ekranı. Takılma olan anın kaydı paylaşılırsa nedeni bulunabilir.

## 3. Hata raporları

Oyun, beklenmeyen hataları Supabase'deki `feedback` tablosuna `[Otomatik]` etiketiyle yazıyor. v4.78'den beri raporda "Yutulan:" bölümü de var. Bu bölüm, oyunun sessizce geçtiği son hataları gösterir. Panelde `feedback` tablosuna bakmak yeterli. Ayrı bir araç (ör. Sentry) istenirse hesap açmak gerekir ve bu kullanıcının kararıdır.

## 4. Kapalı beta ve kademeli yayın

1. Play Console'da "Kapalı test" kanalına 20-50 kişi eklenir.
2. En az bir hafta boyunca `feedback` tablosu izlenir.
3. Üretime kademeli yayın yapılır: önce %10, sorun yoksa %50, sonra %100.
4. Her aşamada çökme ve ANR oranı Play Console'da kontrol edilir.
