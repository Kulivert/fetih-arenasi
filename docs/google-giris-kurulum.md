# Google ile giriş: senin yapacağın kurulum

Bu adımlar oyunu hemen değiştirmez. Google düğmesi, ben açana kadar oyunda görünmez.
Sıra önemli: önce Play Console'dan iki parmak izini al, sonra Google Cloud, en son Supabase.

**Anahtar kuralı:** Sohbete yalnızca **Web istemci kimliğini** (Client ID, `….apps.googleusercontent.com` ile biter) yaz.
**İstemci gizli anahtarını (Client secret) asla sohbete yazma**, yalnızca Supabase'e gir.

---

## 1. Play Console: iki SHA-1 parmak izi
1. Play Console → Fetih Arenası → **Test edin ve yayınlayın → Uygulama bütünlüğü**.
2. **Play uygulama imzalama** bölümünde **Ayarlar**'ı aç.
3. İki sertifika göreceksin. İkisinin de **SHA-1** satırını bir yere kopyala:
   - **Uygulama imzalama anahtarı sertifikası** (Play'den indirilen uygulama bununla imzalı)
   - **Yükleme anahtarı sertifikası** (sitedeki APK ve bizim derlememiz bununla imzalı)

## 2. Google Cloud: proje ve giriş ekranı
1. https://console.cloud.google.com adresine gir. Üstteki proje seçiciden **Yeni proje** → ad: `Fetih Arenasi` → **Oluştur**. Projenin seçili olduğundan emin ol.
2. https://console.cloud.google.com/auth/overview → **Başlayın (Get started)**:
   - Uygulama adı: `Fetih Arenası`
   - Kullanıcı destek e-postası: kendi e-postan
   - Kitle (Audience): **Harici (External)**
   - İletişim e-postası: kendi e-postan → kabul et → **Oluştur**.
3. **Markalama (Branding)**: https://console.cloud.google.com/auth/branding
   - Uygulama ana sayfası: `https://kulivert.github.io/fetih-arenasi/`
   - Gizlilik politikası: `https://kulivert.github.io/fetih-arenasi/gizlilik.html`
   - Logo şimdilik boş kalsın (logo eklemek doğrulama ister, aşağıda isteğe bağlı adım var). **Kaydet**.
4. **Kitle (Audience)**: https://console.cloud.google.com/auth/audience → Yayınlama durumu **Test** yazıyorsa **Uygulamayı yayınla (Publish app)** → onayla. ("Üretimde" olmalı, yoksa yalnızca elle eklenen test kullanıcıları girebilir.)
5. **Veri erişimi (Data Access)**: https://console.cloud.google.com/auth/scopes → **Kapsam ekle veya kaldır** → şu üçünü işaretle: `.../auth/userinfo.email`, `.../auth/userinfo.profile`, `openid` → **Güncelle** → **Kaydet**. Başka kapsam ekleme.

## 3. Google Cloud: üç istemci (Client)
Sayfa: https://console.cloud.google.com/auth/clients → **İstemci oluştur (Create client)**.

**a) Web uygulaması**
- Uygulama türü: **Web uygulaması**, ad: `Fetih Web`
- Yetkili JavaScript kaynakları: `https://kulivert.github.io`
- Yetkili yönlendirme URI'leri: `https://qggjowbuskkzjghblkwh.supabase.co/auth/v1/callback`
- **Oluştur** → çıkan pencerede **İstemci kimliği** ve **İstemci gizli anahtarı** var. İkisini de not al (gizli anahtar yalnızca Supabase'e gidecek).

**b) Android (Play)**
- Uygulama türü: **Android**, ad: `Fetih Android Play`
- Paket adı: `com.kulivert.fetiharenasi`
- SHA-1: 1. adımdaki **uygulama imzalama anahtarı** SHA-1'i → **Oluştur**.

**c) Android (yükleme anahtarı)**
- Uygulama türü: **Android**, ad: `Fetih Android Yukleme`
- Paket adı: `com.kulivert.fetiharenasi`
- SHA-1: 1. adımdaki **yükleme anahtarı** SHA-1'i → **Oluştur**.

Android istemcilerinin gizli anahtarı yoktur. Kimliklerini (Client ID) 4. adımda Supabase'e gireceksin.

## 4. Supabase
1. https://supabase.com/dashboard/project/qggjowbuskkzjghblkwh/auth/providers → **Google**'ı aç:
   - **Enable Sign in with Google**: açık
   - **Client IDs**: üç kimliği virgülle, **web kimliği en başta** olacak şekilde yaz:
     `WEB_KIMLIGI,ANDROID_PLAY_KIMLIGI,ANDROID_YUKLEME_KIMLIGI` (boşluk bırakma)
   - **Client Secret (for OAuth)**: web istemcisinin gizli anahtarı
   - **Skip nonce checks**: **kapalı** kalsın
   - **Allow users without an email**: kapalı kalsın → **Save**.
2. Aynı sayfanın üstündeki kullanıcı kaydı ayarlarında (**User Signups**) **Allow manual linking**'i aç → **Save changes**. (Eski hesabın ve misafir hesabının Google'a bağlanması için gerekli.)
3. https://supabase.com/dashboard/project/qggjowbuskkzjghblkwh/auth/url-configuration
   - **Site URL**: `https://kulivert.github.io/fetih-arenasi/`
   - **Redirect URLs** listesinde `https://kulivert.github.io/fetih-arenasi/**` yoksa **Add URL** ile ekle.

## 5. Salt okunur sorgu
Supabase → **SQL Editor** → `supabase/sql/google-oncesi-kontrol.sql` dosyasının içeriğini yapıştır → **Run**.
Sonucu **Export → CSV** ile ya da tablonun tamamını kopyalayıp bana yapıştır. Bu sorgu hiçbir şeyi değiştirmez.
Yeni Google hesabı açılırken sunucuda çalışan kuralı görmem gerekiyor; gerekirse ona göre yeni SQL dosyası (v289) yazacağım.

## 5b. E-posta çakışması testi (kurulumdan sonra, sen yap)
Supabase bir e-posta adresinin iki hesapta bulunmasını kendiliğinden birleştirebilir ya da hata verebilir. Bunu projendeki gerçek davranışla görmek gerekir (belgelerde kesin yazmıyor):
1. Test için kullanmadığın bir Gmail adresiyle, Supabase **Authentication → Users → Add user** ile **şifreli** bir e-posta hesabı oluştur (ya da mevcut bir e-posta hesabının adresini kullan).
2. Aynı Gmail adresiyle oyunda **Google ile Devam Et**'e bas.
3. Sonucu not et: (a) eski hesaba bağlanıp içeri girdin, (b) "başka bir oyun hesabında kayıtlı" mesajı çıktı, (c) yeni bir hesap açıldı. (c) olursa bana haber ver, önce düzeltmemiz gerekir.

## 6. Bana göndereceklerin
- Web istemci kimliği (`….apps.googleusercontent.com`)
- 5. adımdaki sorgunun sonucu
- Hangi adımda takıldıysan ekran görüntüsü (gizli anahtar görünmesin)

---

## İsteğe bağlı (sonra): marka doğrulaması
Google'ın giriş ekranında oyunun adı ve logosunun görünmesi için. Ücretsizdir, birkaç iş günü sürer.
Markalama sayfasına logoyu (120×120 piksel kare) yükleyip **Doğrulamaya gönder**. Google, `kulivert.github.io` adresinin sana ait olduğunu Search Console ile kanıtlamanı isteyebilir; doğrulama dosyasını bana gönderirsen siteye eklerim.
Doğrulama yapılmazsa telefonda ve bilgisayarda giriş yine çalışır; yalnızca Google ekranında oyunun adı yerine Supabase adresi görünebilir.
