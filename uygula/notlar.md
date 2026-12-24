## Giriş ekranı, uçuş, ana menü ve alt sayfalar (@V@, kullanıcı istedi; telefonda denenmedi)
- **Giriş kapısı:** Oturumu olmayan oyuncu arayüze ulaşamaz. `showMenu()` oturum yoksa (`girVar()`) `girAc()` ile `#gir` ekranını açar. Adımlar (`data-s`): `sec` Google / misafir, `ad` misafir adı, `yuk` bekleme. Eski şifreli misafir girişi kullanıcı kararıyla kalktı; cihazdaki misafir (`fa_guest`) aynı hesaba döner. Testlerde oturum için `sb-test-auth-token` kaydı gerekir.
- **Uçuş:** Girişten sonra kısa film (`data/gecis.js`) gün doğumundaki giriş sahnesinden öğlendeki menü sahnesine gider. Yalnız giriş yapınca oynar, her açılışta değil. Filmin ilk ve son karesi iki sahneyle birebir aynıdır; sahnelerden biri değişirse film yeniden üretilir. `GRU=0` kapatır. Düşük grafikte ya da film inmediyse yumuşak solma.
- **Ana menü:** Sahne `data/menu.js`, kaleler `IM3`, giriş sahnesi `data/giris.js`. Ölçü birimi `--m`. Mavi, yeşil ve kırmızı topraklar iki sahnede birebir aynı olmalı (kullanıcı istedi).
- **Alt sayfalar ve pencereler** (`#menu:not(.mm)`): arkada menü sahnesi, lacivert plaka (`--knv`), ince altın çerçeve (`--kbr`), altın ana düğme. Yeni sayfa ya da pencere de bu görünümde yapılır. Onay pencereleri `.cfm > .cfb`: `.nx` ana düğme, `.sk` ikinci düğme, `.go` ve `.kir` geri alınamayan işlem. Eşleşme ve oda ekranlarında oyuncular `.gc-k` kumaşlı sancakla görünür.
- **Ödül, kutlama ve mağaza pencereleri** (`.nws .lvu .ovl.fx .ovl.ss .vfx .updo .shq .lkp .tmo .rdx .mup .ojt #chp #bkm #apkb`): kuralları `css/oyun.css` sonundaki ortak bölümde. Ölçü birimi `--q`, plaka `--plk`, çerçeve `--cer`, altın başlık `--alt`. İki satıra bölünen başlıkta ton her satırda baştan başlar (`background-size:100% 1.2em`). `.tmo`, `#chp` ve `#bkm` stilleri çalışırken eklendiği için kuralları `body` önekiyle yazılır.
- **Başlık yazısı `FCz` yalnızca BÜYÜK harf, rakam ve noktalama içerir.** Kullanıldığı yerde `text-transform:uppercase`, rakam için `font-variant-numeric:lining-nums` gerekir.
- Genel `svg{max-height:100%}` kuralı yüzünden yüksekliği sıfır olan kutudaki satır içi svg'ye `max-height:none` yazılır. `--fg`, `--bg`, `--card` telefon temasına göre değişir, maç içinde kullanılmaz.
- Çizimlerin kaynakları ve üretim betikleri `tasarim-yedek` dalında (`menu2`, `menu3`, `giris`, `gecis2`, `bulut`, `egitim`, `madalya`, `hud`). O dal yayına karışmaz.

## Menüden maça bulutlu geçiş ve maç içi üst satır (@V@)
- `bulKap(fn)`: bulutlar kapanır, tam örtünce `fn` çalışır. Joker seçimi ve rakip tanıtımı bulutların üstünde açılır, `bulAc()` bulutları aralar. Maç başlatan her yol `bulKap` üzerinden gider (menü, oda, eşleşme, rövanş, Yeni Oyun, konuk). `BLG=0` tümüyle kapatır. Düşük grafikte çalışmaz. Maç başına yaklaşık 1,4 sn ekler.
- Üst satır: `.scw` oyuncu plakaları, taç önde olan oyuncuda, altın ok sırası gelende. Ölçü birimi `--tu`.

## Eğitim (@V@, kullanıcı istedi; telefonda denenmedi)
- `js/egitim.js`, `js/cevrimici.js`'ten sonra yüklenir. Komutan Gökçe'nin yönettiği kısa maç (hiç duraksamadan 2 dakika, okuyarak yaklaşık 2,5 dakika): başkent, boş bölge, tahmin sorusu, saldırı ve joker, savunma, son turda başkent. Gerçek harita, soru ekranı ve savaş parçaları kullanılır.
- İlk hesapta (misafir ya da Google) zorunludur ve çıkılamaz: `fa_egt` "0" bekliyor, "1" bitti. "Atla" yalnızca menüden açılınca çıkar. Yarıda kapatılırsa sonraki açılışta baştan başlar.
- Süre işlemez; istatistik, görev ve ödül yazılmaz (`TUT.on`). `egBit()` bitirip menüye döner. Yeni bir maç içi pencere eklenirse `body.egm, body.tutm` sırasında açılmaması denetlenir.

## Zafer müziği resimleri (@V@)
- `data/plak.js`: 12 altın çerçeveli plak (webp, tembel yüklenir). `muIc(id)` resmi verir, dinletirken `muCal(id)` plağı oynatır. Simgelerin on tanesi game-icons.net (CC BY 3.0), adları Lisanslar sayfasında. Yeni zafer müziği eklenirse resmi `tasarim-yedek` dalındaki `madalya/ciz.py` ile üretilir.

