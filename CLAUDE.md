# Fetih Arenası – Çalışma Kuralları

Türkçe bilgi yarışması ve bölge fethi oyunu. Site GitHub Pages'te. Android uygulaması bir WebView kabuğu: siteyi yükler, Play sürümü internet yokken kendi içindeki kopyayı açar. Online taraf Supabase.

## Dosya yapısı
- `index.html` (~14 KB): sayfa iskeleti, küçük açılış betikleri ve diğer dosyalara bağlantılar (`?v=` özetleriyle).
- `css/oyun.css`: tüm arayüz stili.
- `js/oyun.js`: oyun kodu (harita, sorular, botlar, jokerler, 3 kişilik ve 2v2 oyun, ayarlar). `RELN` (sürüm notları) burada.
- `js/simgeler.js`: SVG simge tablosu. `js/sunucu.js`: Supabase istemcisi (`window.FA_SRV.__supa`). `js/cevrimici.js`: `OLH` bloğu (online oda, mağaza, profil, arkadaşlar, engelleme).
- Bu `js/` dosyaları klasik betiktir ve `index.html`'de bu sırayla yüklenir (`oyun`, `simgeler`, `sunucu`, `cevrimici`). Hepsi aynı genel kapsamı paylaşır. Modül (`import/export`) değildir. Sırayı değiştirme.
- `data/*.js`: soru bankası (`bank`), görseller (`img`, `img2`, `img3`, `img4`), 2v2 haritası (`map22`), sesler (`snd`) ve müzik (`mus`). Her dosya `(self.FA_D=self.FA_D||{}).AD=<JSON>;` biçiminde. Kod bunları `FA_D.AD` olarak okur. `snd` ve `mus` açılıştan sonra `FA_get` ile yüklenir, diğerleri açılışta yüklenir.
- `vendor/supabase/`: Supabase kitaplığı 2.45.4 (yerel kopya, CDN kullanılmıyor).
- `sw.js`: çevrimdışı önbellek. `tools/surum.py` üretir, elle düzenlenmez (`css/`, `js/`, `data/`, `vendor/` dosyalarını `?v=` özetiyle önbelleğe alır).
- `tools/surum.py`: sürüm aracı. `tools/veri.py`: data dosyalarını okuma/yazma.
- `supabase/sql/`: SQL dosyaları. `docs/`: destek matrisi ve yayın öncesi adımlar.

## İletişim
- Cevaplar kısa ve Türkçe. Öneriler "istersen" diye sunulur.
- Uzun süren bir iş bitince (sürüm yayını, test, derleme) kullanıcıya `PushNotification` ile kısa bildirim gönder; kullanıcı istedi (18 Aralık 2026).
- Neyin test edildiğini ve edilmediğini açıkça söyle. Testler masaüstü Chrome simülasyonunda yapılır. Gerçek telefon ve gerçek online backend ile test edilmedi, bunu doğrulanmış gibi anlatma.
- Kullanıcı onay vermeden oyuna yeni özellik ya da yorum ekleme. "Arkadaşla asenkron düello" istenene kadar yapılmaz.

## Kodlama ilkeleri
Kaynak: multica-ai/andrej-karpathy-skills (MIT). Küçük, apaçık işlerde sağduyu kullan.
1. **Kodlamadan önce düşün.** Varsayımlarını açıkça söyle. Emin değilsen sor. İsteğin birden fazla anlamı varsa sessizce birini seçme, seçenekleri sun. Daha basit bir yol varsa söyle, gerekirse itiraz et.
2. **Önce sadelik.** Sorunu çözen en az kodu yaz. İstenmeyen özellik, tek kullanımlık soyutlama, istenmeyen ayar seçeneği ve olamayacak durumlar için hata işleme ekleme. 200 satır 50 olabiliyorsa yeniden yaz.
3. **Cerrahi değişiklik.** Yalnızca gerekeni değiştir. Yanındaki kodu, yorumları ve biçimi "iyileştirme". Bozuk olmayanı yeniden düzenleme, mevcut üsluba uy. İlgisiz ölü kod görürsen söyle ama silme. Kendi değişikliğinin kullanılmaz bıraktığı şeyleri temizle. Değişen her satır doğrudan isteğe bağlanabilmeli.
4. **Hedefe göre çalış.** İşi doğrulanabilir bir hedefe çevir. Hata düzeltirken önce hatayı yeniden üreten bir test yaz. Yeniden düzenlemede testlerin önce ve sonra geçtiğini göster (`tests/oyun-testi.py`, `tests/ekran-testi.py`). Çok adımlı işlerde kısa bir plan yaz: "adım → doğrulama".

Kaynak: obra/superpowers (MIT), yalnızca ilkeler. Dal/worktree, yardımcı ajan ve zorunlu tasarım aşaması kullanılmaz. Değişiklikler main'e gider.
5. **Önce kök neden.** Hatayı düzeltmeden önce kök nedeni bul. Hata mesajını tam oku, hatayı yeniden üret, son değişikliklere bak, veriyi geldiği yere kadar izle. Belirtiyi yamalama. Tek bir varsayım kur ve en küçük denemeyle test et. Üç düzeltme denemesi tutmadıysa dur, yapıyı sorgula ve kullanıcıya söyle.
6. **Kanıt olmadan "bitti" deme.** "Düzeldi", "çalışıyor", "test geçti" demeden önce bunu kanıtlayan komutu o anda baştan çalıştır, çıktısının tamamını oku, sonra söyle. Kanıt yoksa "denemedim" de. Hata düzeltmesinde testin düzeltmeden önce başarısız, sonra başarılı olduğunu gör.
7. **Geri bildirimi doğrula.** İnceleme ya da öneri geldiğinde önce kodla karşılaştır. Bu projede doğruysa uygula, yanlışsa gerekçesiyle itiraz et. Gösteriş için kabul etme. Kullanılmayacak "profesyonel" özellik ekleme (YAGNI). Maddeleri tek tek uygula ve her birini test et.

## Komutlar
- `/grill-me`: Bir plan ya da fikri yapmadan önce kullanıcıyı sorularla netleştirir (`.claude/skills/grill-me`).
- `/handoff`: Sohbeti `docs/devir-notu.md` dosyasına devir notu olarak yazar (`.claude/skills/handoff`).
Kaynak: mattpocock/skills (MIT), Türkçeye uyarlandı.
- `ui-ux-pro-max`: Arayüz rehberi; 141 kullanılabilirlik kuralı, renk, yazı ve hareket verisi. Arayüz işlerinde kendiliğinden devreye girer (`.claude/skills/ui-ux-pro-max`, kaynak nextlevelbuilder/ui-ux-pro-max-skill, MIT). Örnek: `python3 -I .claude/skills/ui-ux-pro-max/scripts/search.py "touch target" --domain ux`.
  Bu projede yalnızca mevcut tasarıma uygun **denetim ve iyileştirme** için kullanılır. Yeni tasarım sistemi, yeni renk paleti ya da yeni yazı tipi önerilerini kullanıcı onaylamadan uygulama; oyunun görsel kimliği korunur. Çakışmada `CLAUDE.md` kuralları geçerlidir (emoji yok, kısa resmî Türkçe metin).

## Oyun arayüzü kuralları
- Oyunda hiçbir yerde emoji kullanılmaz. Kendi çizdiğimiz SVG simgeler kullanılır. Koddaki emojiler, `index.html`'deki eşleme tablosuyla (`const M={"📈":"trend",…}`) çalışma anında SVG'ye çevrilir. Yeni bir emoji kullanılacaksa önce bu tabloya ve `P` simge listesine eklenmeli. Eklenmezse oyuncu emojiyi görür.
- Düz/sade mesaj kutusu olmaz. Bildirimler animasyonlu kart olarak gösterilir.
- Amatör, uzun açıklama metinleri eklenmez. Arayüz metni kısa ve resmî olur.
- "Triviador" ve "Bil ve Fethet" adları oyunda geçmez.

## Web kuralları
Kaynak: affaan-m/everything-claude-code (MIT), yalnızca web kuralları.
- Yeni animasyonlarda yalnızca `transform` ve `opacity` canlandırılır. `box-shadow`, `filter`, `width`, `left`, `background-position` gibi özellikler telefonda her karede yeniden çizim gerektirir. Parlama gerekiyorsa gölgeli bir katmanın `opacity` değeri canlandırılır. Mevcut 8 sonsuz animasyon bu kurala uymuyor: `srd`, `dlpl`, `dsP`, `frbp`, `frbs`, `frfi`, `frgo`, `frdi`.
- Süre çubuğunu (`#tf`, `.trk i`) başlatmak ya da yeniden başlatmak için `tbRun(öğe, süre_ms, geçen_ms)` kullanılır; rengi üstteki iki katmanın saydamlığıyla değişir. Sayaç gibi sık yazılan metinler `setTxt(öğe, değer)` ile yazılır; değer değişmediyse sayfaya dokunulmaz.
- Tekrarlayan zamanlayıcılar (`setInterval`) uygulama arka plandayken iş yapmaz: başına `if(document.hidden)return;` konur. Oda oturumu zaman damgası (`__sk`) bilerek bu kuralın dışında; geri dönüşte odaya yeniden bağlanmayı sağlar. `cevrimici.js`'te tekrarlayan işler için `OLH` bloğunun başındaki `LOOP(f, ms)` kullanılır (sayfa gizliyken çalışmaz).
- Küçük düğmelerde dokunma alanı görünümü değiştirmeden saydam kenarlıkla büyütülür (v5.32): `border` saydam, `background-clip:padding-box`, görünen çizgi `box-shadow:inset 0 0 0 1px …`, kenarlık kadar negatif `margin`. Örnekler: menüdeki `.mfm` düğmeleri, soru kartındaki `#q .qcr .lkb/.skb/.rpt`. Bu düğmelerde `border-color` verme (saydam kenarlık boyanır), rengi `box-shadow` ile değiştir.
- `version.json` yalnızca `verJ()` ile okunur (`oyun.js`). 5 saniye içindeki çağrılar aynı isteği paylaşır; güncelleme kontrolü ve bakım ekranı aynı yanıtı kullanır.
- Bakım ekranı (`bakim:1`, `bkSeen`) cihazda `fa_adm`=1 olan yönetici hesabında çıkmaz (v5.33). `fa_adm`, girişte ve her açılışta sunucudaki `is_admin` ile yazılır. Yönetici çıkış yapar ya da yönetici olmayan bir hesapla girerse bakım ekranı çıkar ve giriş ekranını örter; bakım kapanana kadar geri dönemez. Bakım açıkken yönetici hesabından çıkma. Bakım ekranının sağ üstündeki müzik düğmesi (`#bkmu`, v5.34) ayarlardaki müzik sesini (`MV`) 0 yapar ya da geri getirir; önceki ses `fa_mvp`'de tutulur.
- `sw.js` önbellek listesine (`tools/surum.py` içindeki `STATIC`) oyunun kendisinin kullanmadığı dosya eklenmez. Müzik ve sesler listede kalır: oyun bunları her açılışta zaten indirir, listeden çıkarılırsa internetsiz açılışta ses çalmaz (19 Aralık 2026 ölçümü).
- `innerHTML`'e giren her dinamik değer (oyuncu adı, sunucudan gelen metin) kaçışlanır: `oyun.js`'te `xe()`, `cevrimici.js`'te `esc()`.
- Online odadan gelen her mesaj (`data`, `peer`, `by`) `sunucu.js` `join()` içinde `netSafe()`'ten geçer (tanımı `oyun.js`, 18 Aralık 2026, v5.28). İzin verilen biçim etiketleri (`b`, `i`, `span`, `br`, `small`, `div` vb.) ve simge SVG'si dışındaki HTML atılır, `style` içinde `url(`/`javascript` gibi değerler silinir. Soru bankasında birebir bulunmayan metinlerdeki `"` ve `'` kıvrık tırnağa çevrilir; banka metinleri değişmez, çünkü misafir soruyu metinle arar (`QIDS`, `CATM`). Ev sahibinden misafire HTML taşıyan yeni bir mesaj alanı eklersen yalnızca bu etiketleri kullan, yoksa misafirde görünmez. `tests/online-testi.py` sahte odası da aynı süzgeci uygular.
- Dış kitaplıklar CDN'den değil, `vendor/` altından yüklenir.

## Her değişiklikte yapılacaklar (main'e gider)
1. Değişikliği yap (`js/*.js`, `css/oyun.css`, `index.html` ve/veya `data/*.js`).
2. `python3 -I tools/surum.py X.YY "Yeni|… eklendi." "Düzeltme|… sorunu düzeltildi."`
   Araç sırasıyla şunları yapar:
   - başlıktaki sürümü `index.html`'de değiştirir ve RELN notunu `js/oyun.js`'e ekler (NNN = sürümün noktasız hâli);
   - `data/` ve `vendor/` dosyalarının `?v=` özetlerini `index.html` ve `js/*.js` içinde, `js/` ve `css/` dosyalarının özetlerini `index.html`'de günceller;
   - `sw.js`'i üretir ve `version.json`'daki `v` alanını yazar;
   - satır içi betikleri, `js/*.js` ve veri dosyalarını `node --check` ile denetler;
   - `jtest_tmp.html` dosyasını siler.
   Sözdizimi hatası varsa hiçbir dosyayı yazmaz. Notlar resmî dilde olmalı.
3. `python3 -I tests/oyun-testi.py --hızlı` (arayüz değiştiyse `tests/ekran-testi.py ... --hızlı`, online kod değiştiyse `tests/online-testi.py --hızlı` da).
4. `git add -A`, commit, `git push origin main`.
   Commit mesajına imza satırı (`Co-Authored-By`, `Claude-Session`) ekleme; kullanıcı istemedi (18 Aralık 2026).

Sürüm artmazsa oyunculara "Güncelle" çıkmaz. Farklı sürümdeki oyuncular online eşleşmez. `version.json`'daki `apk` numarası, aynı imzalı APK siteye konmadan artırılmaz.

Android güncellemesi (15 Aralık 2026'dan beri otomatik): `MainActivity.java`'daki `NL` bir artırılır, main'e gönderilir, sonra `gh workflow run apk.yml --ref main`. Derleme APK'yı GitHub gizli ayarlarındaki anahtarla (`FETIH_JKS`, `FETIH_JKS_SIFRE`) imzalar, sertifikanın eskisiyle aynı olduğunu (SHA-256 `1ee4…4b61`) kontrol eder, `fetih-arenasi.apk`'yı değiştirir ve `version.json`'daki `apk`'yı `NL` yapar. Bunu iş akışı kendisi main'e gönderir; ardından `git pull` gerekir. versionCode = derleme numarası. Son: APK 5 (derleme 6, yeni kale simgesi).

İki derleme türü var (`android/app/build.gradle`, 15 Aralık 2026'dan beri): `site` sitedeki APK, kendini günceller (`REQUEST_INSTALL_PACKAGES` yalnızca `src/site/AndroidManifest.xml`'de). `play` Google Play içindir: kendini güncellemez, `lv()` 1000000 döndürür, böylece oyun güncelleme kartını hiç göstermez. Her derleme ikisini de üretir. İmzalı Play dosyası GitHub'daki `build` sürümünde `fetih-arenasi-play.aab` adıyla durur (aynı anahtar, aynı sertifika kontrolü). Sitedeki APK yalnızca `NL`, `version.json`'daki `apk`'dan farklıysa değişir. Hedef API 36 (AGP 8.10.1, Gradle 8.11.1). Android 16'da `onBackPressed` çağrılmadığı için geri hareketi `OnBackInvokedCallback` ile yakalanır.

Play sürümünde oyun dosyaları da uygulamanın içindedir (17 Aralık 2026, v5.06): iş akışı `index.html`, `data/`, `vendor/`, `gizlilik.html`, `hesap-sil.html`, `lisanslar.html`, `manifest.webmanifest` ve simgeleri `android/app/src/play/assets/web/` altına kopyalar (depoya girmez, `.gitignore`'da). Kopya yalnızca internet yokken (ya da site açılmazsa) kullanılır: `MainActivity.shouldInterceptRequest`, internet varken `null` döner ve oyun siteden açılır, yani oyun kodundaki değişiklikler Play kullanıcısına anında gelir, AAB yüklemek gerekmez. İnternet yoksa `https://kulivert.github.io/fetih-arenasi/...` istekleri assets'ten karşılanır (adres aynı kalır, localStorage ve Supabase değişmez). `version.json` ve `sw.js` her zaman siteden okunur. Yerel kopya, AAB'nin derlendiği sürümdür; internetsiz açılan oyuncu o sürümü görür.

Ekranı açık tutma ve çevrimdışı bayrağı (19 Aralık 2026, kodda hazır, yeni AAB ile gelir): `MainActivity` uygulama öndeyken 3 sn'de bir `KEEP_JS` ile oyunun `document.body` `ing` sınıfını (`start()` ekler, `showMenu()` kaldırır) ve `OL.on`'u (online oda) okur; ikisinden biri varsa `FLAG_KEEP_SCREEN_ON` açılır, menüde kapanır (telefonun kendi ekran süresi geçerli). Bu adlar değişirse `KEEP_JS` de güncellenmeli. Play sürümünde site açılmayınca konan `offline` bayrağı, uygulama öne gelince ve bağlantı geri gelince (`registerDefaultNetworkCallback`) sıfırlanır; sayfa yüklenirken (`onPageStarted`…`onPageFinished`) sıfırlanmaz. Robolectric android-all 16 ile `javac` derlemesi temiz; telefonda denenmedi.

Büyük güncelleme (17 Aralık 2026, v5.08): Android kabuğunda değişiklik olduğunda (yeni izin, hedef API, `MainActivity`) ya da büyük bir sürümde kullanıcıyı Play'e yönlendirmek için: (1) yeni AAB'yi derle (`gh workflow run apk.yml`) ve Play'e yükle, yayında olduğunu doğrula; (2) `version.json`'a `"zorunlu":"X.YY"` ekle (X.YY = AAB'nin derlendiği oyun sürümü, yani o anki `v`) ve main'e gönder. Uygulamanın içindeki `FetihNative.pv()` (AAB'nin derlendiği oyun sürümü, `BuildConfig.GAME_V`) bundan küçükse oyun tam ekran "Yeni sürüm hazır" kartı gösterir; düğme Google Play'in uygulama içi güncelleme ekranını açar (`PlayUpdater`, `com.google.android.play:app-update`, yalnızca `play`; yedek olarak Play Store sayfası). Küçük değişikliklerde `zorunlu` yazılmaz; oyun siteden açıldığı için değişiklik anında gelir. Sitedeki APK bu kartı görmez (`pv()` boş), o kendi APK güncellemesini kullanır. `zorunlu`yu Play'de yeni sürüm yayına girmeden yazma, oyuncular güncellenemez ve oyuna giremez. Gerçek telefonda ve Play'de denenmedi.

Karar (14 Aralık 2026): Google Play'e çıkınca sitedeki APK dağıtımı kaldırılacak, tüm oyuncular Play sürümüne geçecek. Play sürümünde kendi kendini güncelleme (`REQUEST_INSTALL_PACKAGES`) olmayacak. Mağaza hazırlık raporu: https://claude.ai/artifact/KXXQRk8GgnqC3CLNarJcNY

## Dikkat
- `data/*.js` dosyaları tek satırlık büyük JSON'lar. Bunlarda grep/regex çalıştırma, `tools/veri.py` ile oku/yaz.
- Soru bankası `data/bank.js`: `{mc:[...],num:[...]}`. Kimlikler benzersiz, yeni kimlik = en büyük + 1. Kesme işareti olarak ’ kullanılır. Zorluk `d` (yoksa kolay, 2 orta, 3 zor).
- Ana betiğin üst düzey sembolleri global, ama online/mağaza/profil kodu (OLH) kapalı bir blok içinde ve menüden sonra tanımlanır. Dışarıdan erişim gerekirse `window`'a aç, erken çağrılarda `typeof OLH!="undefined"` ile koru.
- Boş `catch` yazma: `catch(e){__ce(e)}` kullan. `__ce` son 10 yutulan hatayı tutar, otomatik hata raporu bunları "Yutulan:" diye ekler. İstisna: `gen()` fonksiyonu Worker'a metin olarak gönderilir, orada `__ce` yok.
- Takım Savaşı (2v2) değişkenleri: `M4`, `B4[]`, `M4P[]`. 2v2'de iki tür numara var: takım (0/1, `NM` ve `COL` 2 elemanlı) ve koltuk (0-3, `M4P` ve `B4`). Ev sahibinden misafire giderken takım `pm`, koltuk `pq` ile çevrilir. Ev sahibi oyun sırasında her 4 sn'de odaya `hb` (dönem `ep` ve oyuncu kimlikleri) yollar. Oyunu devralan misafirin dönemi bir artar. Kendinden yüksek dönemli bir ev sahibi gören eski ev sahibi, ya da listede adını göremeyen misafir `rejoin()` ile odaya yeniden katılır. Ev sahibinin misafire yolladığı snap jokerleri (`jk`) ve tuzakları (`trp`) da taşır. Oyunu devralan misafir bunları `jkRest()`/`trpRest()` ile geri yükler, geri katılan oyuncuya `init` içinde kendi jokerleri gider. Jokerler devirde sıfırlanmaz. Koltuk listesi gösteren ekranlar (Bölge Yarışı, tahmin sıralaması, Tahmin Düellosu) misafirde `SW4` ile koltuk düzenine geçer. Ev sahibinin soru aşamaları (`groupMC`, `numStage`) ve misafirdeki `SW4`, `NM`/`COL`/`BOT`'u aşama süresince 4 koltuklu listeye çevirir; `abortGame()` aşamayı keserse eski liste geri gelmez (`init` düzeltir). Bu sırada `NM.length`'e göre çizim yapma: skor çubuğu 2v2'de `M4N`'e göre çizilir (v5.28, eskiden bir anlığına "undefined" yazıyordu). Botlar 2v2'de her zaman Orta zorlukta ve joker kullanır.
- Online maç kimliği (v5.31): ev sahibi maç başında `OLH.init`'te `OL.mid=newMid()` üretir ve `init` ile (geri katılan oyuncuya da) gönderir. Her oyuncu `mjoin(kimlik, oyuncu listesi)` ile `match_join` kaydı bırakır (ağ hatasında 20 sn arayla en çok 15 deneme, sunucuda fonksiyon yoksa durur). Maç sonunda `kupaHost` aynı kimliği kullanır, `kupaReport` raporlamadan önce katılımı bir kez daha dener. Engel ve silinme kontrolü `touch_seen` yanıtıyla yapılır (`stSeen`, `sunucu.js`); sunucu yanıt döndürmüyorsa (v288 öncesi) 60 sn'lik `profiles` döngüsü çalışır.
- Oyuncu bildirme ve engelleme (v4.98): `pMod(uid,nick)` kartı oyun içi profil kartından (`miniProf`) ve başka oyuncunun Kupa Vitrini'nden açılır. Bildirim `feedback` tablosuna `k:"oyuncu"` olarak yazılır, yönetim panelinde "Oyuncu Bildirimi" görünür. Engelleme listesi hesaba bağlıdır (v4.99, `blocked_players`, tabloya doğrudan erişim kapalı, yalnızca RPC); cihazdaki kopya `fa_blk`/`BLK`/`blkHas`, `blkSync()` oturumda bir kez eşitler (hesap değişirse yerel liste atılır). Engellenenin profil fotoğrafı gösterilmez, arkadaşlığı ve gelen istekleri kaldırılır. Kullanıcı adı alan her ekranda `nkBad()` denetimi var.
- Hesap silme sayfası `hesap-sil.html` (Google Play için oyuna girmeden silme talebi). Lisanslar `lisanslar.html`.
- Her oyuncu çevrimiçi oyunda kendi menüdeki "sonraki oyun" renklerini görür. Renkler online'a taşınmaz.

## Supabase ve gizlilik
- SQL dosyalarını (`supabase/sql/supabase-vNNN.sql`) kullanıcı kendi Supabase'inde çalıştırır. Asla kendin çalıştırma (yerel deneme Postgres'i olur). Son dosya: `supabase-v288.sql`. v282: kullanıcı adı filtresi (`nick_temiz`, oyundaki `nkBad()` ile aynı kural; ikisi birlikte değiştirilir). v280, v281 ve v282 kullanıcı tarafından hatasız çalıştırıldı (v282: 16 Aralık 2026, kurala uymayan eski ad çıkmadı). `supabase-v283.sql` (engellenen oyuncular: `blocked_players` tablosu, `block_player`/`unblock_player`/`my_blocks`) kullanıcı tarafından 17 Aralık 2026'da hatasız çalıştırıldı. Gerçek oyunda engelleme denenmedi. `supabase-v284.sql` (sunucuda engel denetimi: `friend_request` ve `friend_respond` yeniden yazıldı, orijinalleri 17 Aralık 2026'da kullanıcıdan alındı) kullanıcı tarafından 17 Aralık 2026'da hatasız çalıştırıldı, gerçek oyunda denenmedi. Engelleyen/engellenen arkadaşlık isteği atamaz, `friend_respond` engelli çifti kabul etmez, eski kayıtlar temizlenir. `supabase-v285.sql` (hesap silme: `delete_my_account` artık `match_players`, `match_reports`, `streak_claims` satırlarını da siler; bu üç tabloda kullanıcıya bağlantı yoktu) kullanıcı tarafından 17 Aralık 2026'da hatasız çalıştırıldı, gerçek hesapla silme denenmedi. `delete_my_account` yalnızca `auth.users` satırını siler, gerisi CASCADE ile gider (17 Aralık 2026'da kullanıcının sorgusuyla doğrulandı: 13 tablo CASCADE). Yeni tablo eklenirse `auth.users`'a `on delete cascade` ile bağla ya da fonksiyona silme satırı ekle. `supabase-v286.sql` (18 Aralık 2026, dış inceleme bulgusu: görev/lig ödüllerine sunucu sınırı; görev altını günde 50, görev TP'si günde 125, lig ödülü yalnızca bilinen lig anahtarlarıyla ve sabit tutarla) kullanıcı tarafından çalıştırılmış (19 Aralık 2026'da canlı `gold_earn`/`xp_earn` tanımlarıyla doğrulandı). `supabase-v287.sql` (18 Aralık 2026, kalite incelemesi: misafir hesap açmaya sınır; `guest_signup_log` tablosu, IP'nin geri çevrilemez HMAC özeti tutulur, aynı IP'den saatte en çok 10 misafir hesabı, kayıtlar 24 saat sonra silinir) kullanıcı tarafından 19 Aralık 2026'da çalıştırıldı (kontrol sorgusuyla doğrulandı). `misafir-kayit` Edge Function'ı depodaki yeni koduyla kullanıcı tarafından 19 Aralık 2026'da yeniden yayınlandı, gerçek kayıtla denenmedi (fonksiyonda Verify JWT kapalı olmalı, açıksa misafir kaydı 401 verir). Tablo yoksa ya da sorgu hata verirse sınır uygulanmaz, misafir kaydı yine çalışır. Gizlilik politikası 9. bölüme bu kayıt eklendi. `supabase-v288.sql` (19 Aralık 2026, performans/güvenlik denetimi 4.2 ve 4.3; canlı tanımlar aynı gün kullanıcıdan alındı): maç katılım kaydı (`match_joins`, `match_join`), kupa raporu yalnızca rapordaki her gerçek oyuncunun bu maç için katılım kaydı varsa ve kaydındaki liste rapordakileri içeriyorsa uygulanır; 2v2'de iki takımdan da en az bir oyuncu aynı sonucu bildirmeli (bir takımın ikisi de çıktıysa kupa değişmez); günlük kupa kazancı en çok 300 (`cup_daily`, `match_players.capped`, `match_result` `capped` döndürür); oynanan gün kaydı (`play_days`, `gold_earn('match')` yazar) ile seri ödülü doğrulaması (en fazla bir gün eksik, `server_flags.play_days_from`'dan önceki günler sorulmaz); maç altını ve TP'si iki talep arasında 2 dk (`wallet.match_at`, `player_xp.match_at`); `touch_seen` artık `{s}` ya da `{gone}` döndürür. Ayrıca canlı `streak_claim`'deki `on conflict (uid, n)` satırı "column reference n is ambiguous" hatası veriyordu: v273'ten beri seri ödülü hiç verilemiyordu (canlı tanımla yerelde yeniden üretildi), v288 düzeltir. Yerel Postgres'te canlı tanımlar üzerinde 69 kontrolle denendi, kullanıcı tarafından 19 Aralık 2026'da v5.31 yayındayken çalıştırıldı (v287 ile birlikte; aynı gün kontrol sorgusuyla doğrulandı: fonksiyonlar, tablolar (RLS açık), sütunlar ve yetkiler beklendiği gibi). Gerçek oyunda denenmedi. Eski sürümle oynanan online maçlar kupa vermez. Yeni SQL dosyası v289'dan devam eder. Kör nokta denetimi sorgusu `supabase/sql/kor-nokta-denetimi.sql` (salt okunur, 19 Aralık 2026): depoda tanımı olmayan fonksiyonlar (ör. `touch_stat`, `season_board`, `friend_board`, `my_friends`, `player_card`), tüm RLS kuralları, yetkiler, görünümler ve tetikleyiciler; sonucu gelince bulunan açıklar v289'da kapatılır.
- Güvenlik denetimi (14 Aralık 2026, kullanıcının çalıştırdığı sorgu sonucuyla): `profiles`, `feedback`, `reports`, `dev_msgs` ve `settings` tablolarında RLS açık. Okuma yalnızca kişinin kendi satırına ya da `is_admin()`'e izinli. Güncelleme ve silme yalnızca `is_admin()`. Anonim erişim yok. `admin_delete_user` fonksiyonu `is_admin()` kontrol ediyor ve yönetici hesabını silmiyor. İstemcideki `fa_adm` kaydı yalnızca menüyü gösterir, yetki vermez. `settings` tablosunu giriş yapan herkes okuyabilir, buraya gizli bilgi konmaz. Yeni tablo eklenirse RLS ve kural aynı düzende yazılmalı.
- Temel şema (`profiles` vb.) depoda yok. Kullanıcı `docs/yayin-oncesi.md`'deki adımla dökümü alırsa `supabase/sema.sql` olur.
- Service-role anahtarı, şifre ya da keystore bilgisi sohbette istenmez, depoya yazılmaz. Depo public.
- Ücretli bir şey açılmaz. Kart istenirse durup kullanıcıya sorulur.
- Hukuki/vergi konularında mali müşavire ya da avukata yönlendir.

## Kod denetimi (ESLint)
- `eslint.config.mjs` ve `package.json` (yalnızca geliştirme aracı, `node_modules/` depoya girmez). `tools/surum.py` her sürümde `npx eslint js` çalıştırır, hata varsa sürümü durdurur. İlk çalıştırmada `npm install` kendiliğinden yapılır. Elle: `npm install && npx eslint js`.
- Yalnızca hata türü kurallar açık: tanımsız ad (`no-undef`), tekrar eden anahtar, erişilemeyen kod vb. Stil kuralı yok.
- Dosyalar aynı genel kapsamı paylaştığı için, yapılandırma tüm `js/*.js` ve `index.html` satır içi betiklerindeki üst düzey tanımları (`function x`, `const x`, `window.x=`) toplayıp genel değişken sayar. Başka bir dosyada tanımlı ad kullanmak sorun değildir. Hiçbir yerde tanımlı olmayan ad hata verir. `OLH` bloğu (cevrimici.js) kapalıdır: içindeki bir adı `oyun.js` ya da `sunucu.js`'ten kullanacaksan `window.ad=ad` ile dışarı aç (tek örnek: `window.SBX`, `window.meReset`).
- **Günlük ödüller (v5.11, 16 Aralık 2026):** `walDaily` artık `window.walDaily` olarak dışa açık, `dlToast()` çağırınca çalışır. Tutarlar: her görev 10 altın + 25 TP, üç görev tamamlanınca ek 20 altın + 50 TP (günde en çok 50 altın, 125 TP). Giriş serisi ödülü `DLR={3:50,7:120,14:300,30:700}` (`sb.streakClaim`); sunucudaki hata yüzünden v288'e kadar hiç verilmedi. İstek, maç ödülü isteğinin (`WMP`) bitmesini bekler (v5.31), çünkü v288 seri günlerini maç ödülü kaydından sayar. Sunucudaki `goldEarn` görev sınırları gerçek Supabase'de doğrulanmadı.

## Test
- Python playwright gerekir: `pip install playwright` (tarayıcı olarak sistemdeki Chrome kullanılır).
- `tests/oyun-testi.py`: soru bankası denetimi, 3 kişilik ve 2v2 botlu oyun (sayfa hatası, kare hızı, bellek), çevrimdışı açılış. Kendi yerel sunucusunu açar.
- `tests/online-testi.py`: iki sekmeli sahte online oyun (3 kişilik ve 2v2). Oda, veritabanı ve kullanıcı sahtedir, gerçek Supabase'e bağlanmaz. Düello başlığında yinelenen isim, ekranda "undefined" ve sayfa hatası arar. Ayrıca 2v2 ve 3 kişilikte ev sahibinin ve misafirin 15 sn bağlantı kopmasını dener (`--kopma` yalnızca bunları çalıştırır). İki ekranın aynı maç kimliğiyle tek katılım kaydı bıraktığını ve 3 kişilik maç sonu raporunun aynı kimliği kullandığını da denetler. Online koda dokunulduysa çalıştır (`--hızlı` ~17 dk).
- `tests/ekran-testi.py`: 15 ekran boyutunda taşma/kesilme/üst üste binme. Sonucu, değişiklikten önceki çalıştırmayla karşılaştır. v5.32'den beri `--hızlı` 35 senaryoda 0 sorun verir (önceki 10 küçük dokunma alanı notu giderildi).
- Elle deneme için yerel sunucu: `python3 -m http.server 8765` (aynı komutta başlat, kabuk dizini sıfırlanır). Service worker yalnızca http üzerinden çalışır, `file://` ile çalışmaz.
- Proxy'nin accounts.google.com için verdiği 403'ler zararsızdır.


Telif ve lisans kontrolü: `docs/telif-kontrol.md`.

**Beta yazısı (16 Aralık 2026):** Oyun içi "v… Beta" yazısı, mağaza açıklamasındaki "BETA SÜRÜM" paragrafı ve menü ekran görüntüsü şimdilik kalır. **Ana (üretim) yayına geçerken** kullanıcı kararıyla üçü birlikte kaldırılacak. Üretime geçişte hatırlat.

**Müzik güncellemesi (16 Aralık 2026):** Tomentum+ (menü müziği) "yes no problem" diye yazılı cevap verdi (ekran görüntüsü kullanıcıda). sonically_sound'dan (oyun müziği) cevap yok. Aşağıdaki karar yalnızca cevap vermeyen parça için geçerli.

**Müzik kararı (16 Aralık 2026):** Tomentum+ ve sonically_sound'dan cevap gelmedi. Dahili/kapalı test bu iki müzikle sürer. **Üretime (herkese açık yayın) geçmeden ÖNCE** izin gelmediyse ikisi CC0/CC BY parçalarla değiştirilecek. Üretime başvurusu istenirse önce bunu hatırlat, müzik çözülmeden "üretime çıkalım" deme.


## Üretime geçmeden hemen önce hatırlat (kullanıcı istedi)
Kullanıcı "üretime geçiyorum / üretime başvuracağım" dediği an bu listeyi ona oku:
1. **Yeni AAB üret ve yükle** (`apk.yml` elle başlatılır; kullanıcı 19 Aralık 2026'da bu AAB'yi üretimden hemen önce yapılmak üzere onayladı, başlatmadan önce yine haber ver). versionCode kendiliğinden artar, versionName 1.0 kalır. Bu AAB'ye girecekler:
   - E-posta doğrulama bağlantısının uygulamayı açması (`fetiharenasi://giris` kaydı, v5.21). Mevcut Play sürümünde yok.
   - `MainActivity` güvenlik düzeltmeleri (v5.28: `setAllowFileAccess(false)`, güncelleme indirme yalnızca oyunun kendi adresinden). Kodda hazır.
   - `MainActivity` ekranı yalnızca maçta/online odada açık tutma ve `offline` bayrağının sıfırlanması (denetim 1.3 ve 3.4, 19 Aralık 2026). Kodda hazır.
   - **androidx.fragment 1.8.9 (kodda eklendi, 19 Aralık 2026):** `android/app/build.gradle`'da `playImplementation 'androidx.fragment:fragment:1.8.9'` satırı var; doğrudan kullanılmıyor, silme. Play Console'daki "androidx.fragment:fragment 1.0.0" SDK uyarısını giderir (eski sürümü `app-update` 2.1.0 → `play-services-basement` 18.1.0 getiriyor). Satırın yazımı Gradle ile doğrulandı; bağımlılık çözümlemesi bu ortamda denenmedi (`dl.google.com` kapalı, Google Maven'a erişilemiyor), ilk gerçek deneme yeni AAB derlemesidir. Yükledikten sonra uyarının Console'dan kalktığını kontrol et.
2. **sonically_sound müziği** (oyun içi): izin gelmediyse CC0/CC BY müzikle değiştir.
3. **Beta yazısı:** oyun içi "vX.XX Beta", mağaza açıklamasındaki "BETA SÜRÜM" paragrafı ve menü ekran görüntüsü.
4. Kapalı test: 12+ test kullanıcısı 14 gün kesintisiz kalmış mı (Console "Üretime erişim başvurusu" kartı).

## Google ile giriş (karar, 19 Aralık 2026; henüz başlanmadı)
- Kapalı test sürerken yapılacak, kullanıcının göndereceği diğer işlerden sonra en son. Facebook ile giriş sonraya kaldı.
- Android'de Google'ın telefondaki kendi giriş penceresi kullanılacak (Credential Manager, ardından Supabase `signInWithIdToken`). Tarayıcı yolu (Chrome'a çıkıp dönme) kullanıcı tarafından istenmiyor. iPhone ve bilgisayarda tarayıcı yolu (`signInWithOAuth`).
- Düğmede Google'ın resmî "G" simgesi olacak (Google'ın marka kurallarına uygun; onay gerekmez).
- Google'ın hesap ekranında oyunun adı ve logosu için Google marka doğrulaması gerekir (ücretsiz). Doğrulama olmadan web'de Supabase adresi görünür. Supabase özel alan adı ücretli, açılmaz.
- Kullanıcının yapacağı kurulum: Google Cloud'da giriş ekranı ve istemci kimlikleri (Android için paket adı ve Play Console'daki imza parmak izi), Supabase'te Google seçeneği. Anahtarlar sohbete yazılmaz.
- Misafir hesabını Google'a bağlama da yapılacak (Supabase'te el ile bağlama ayarı açılmalı).
- Yeni AAB bu iş için kapalı test sırasında derlenir (üretim öncesi listesindeki AAB öne çekilir, fragment 1.8.9 dahil); derlemeden önce kullanıcıdan onay al. Testçiler aynı test linkinden ya da oyundaki "Yeni sürüm hazır" kartıyla (`zorunlu`, yalnızca sürüm Play'de yayına girdikten sonra) günceller.

## Üretimden sonraki işler (kullanıcı onayıyla, şimdilik yapılmaz)
- **Anlık bildirim sistemi (FCM):** oyun kapalıyken telefona bildirim ("Şef geri dön…", düello/oda daveti). Gerekenler: Firebase projesi, uygulamaya bildirim izni ve kodu (yeni AAB, Play incelemesi), telefon kimliğini Supabase'e kaydeden yeni tablo (SQL'i kullanıcı çalıştırır), gizlilik politikası ve Play veri güvenliği formunun güncellenmesi. İki seviye: (1) Firebase Console'dan elle toplu bildirim, (2) oyun olaylarıyla tetiklenen otomatik bildirim. Android 13+ oyuncudan izin ister, reddedenlere gitmez. Kapalı test sürerken yapma.
