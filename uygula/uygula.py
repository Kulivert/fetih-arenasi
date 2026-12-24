# Onaylanan tasarımı oyuna uygular (kopya hazır olmalı: bash ../giris/yenile.sh): python3 -I uygula.py 6.26 [DEPO SİTE]
import sys,shutil,re,subprocess,json
S='/tmp/claude-0/s/974029130000/scratchpad/';V=sys.argv[1];R=(sys.argv[2] if len(sys.argv)>2 else '/home/user/fetih-arenasi')+'/';W=(sys.argv[3] if len(sys.argv)>3 else '/home/user/fetiharenasi-site')+'/';K=S+'kopya/'
A=lambda p:open(p,encoding='utf-8').read()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
def ed(p,a,b):
    s=A(p);assert s.count(a)==1,(p,s.count(a),a[:90]);yaz(p,s.replace(a,b))
for f in 'js/oyun.js js/cevrimici.js js/sunucu.js js/rakip.js js/egitim.js css/oyun.css index.html data/ferman.js data/gecis.js data/giris.js data/menu.js data/plak.js'.split():
    s=A(K+f)
    if f[-3:]=='css' or f[:2]=='js':
        for a,b in[('üretimi tools/giris/','üretimi tasarim-yedek dalında: giris/'),('üretimi tools/gecis/','üretimi tasarim-yedek dalında: gecis2/'),('üretimi tools/menu/','üretimi tasarim-yedek dalında: menu2/, menu3/')]:s=s.replace(a,b)
        s=re.sub(r'^((?://|/\*).{0,120}?)\(v6\.2[0-5]\)',lambda m:m[1]+'(v%s)'%V if re.search('GİRİŞ|ANA MENÜ|SANCAK|EĞİTİM|sancak|giriş ekranı|ana menü|alt sayfalar|görevler penceresi|üst satır',m[0]) else m[0],s,flags=re.M)
    yaz(R+f,s)
print(subprocess.run([sys.executable,'-I',S+'testyama.py',R.rstrip('/')],capture_output=True,text=True).stdout.strip())
for k in(R,W):
    ed(k+'lisanslar.html','(Pictogrammers), Apache License 2.0</li>\n','(Pictogrammers), Apache License 2.0</li>\n<li>Zafer müziği resimlerindeki simgeler: Icons made by Delapouite and Lorc, <a href="https://game-icons.net" target="_blank" rel="noopener">game-icons.net</a>, <a href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a>. Simgeler renklendirilip kabartma olarak yeniden işlenmiştir.</li>\n')
    ed(k+'hesap-sil.html','’i seçin ve şifrenizi yazarak onaylayın. Google ile giriş yaptıysanız şifre yerine Google hesabınızla onaylarsınız.</li>','’i seçin. Google ile giriş yaptıysanız Google hesabınızla, misafir hesabı kullanıyorsanız kullanıcı adınızı yazarak onaylayın.</li>')
ed(R+'tools/surum.py','def write_sw(ver, size, assets):\n    pre = STATIC + [a + "?v=" + h10(a) for a in assets + local_files()]','# gerektiğinde inen büyük dosya önceden yüklenmez: giriş filmi yalnızca giriş yapana lazım\nTEMBEL = {"data/gecis.js"}\n\n\ndef write_sw(ver, size, assets):\n    pre = STATIC + [a + "?v=" + h10(a) for a in assets + local_files() if a not in TEMBEL]')
ed(R+'tools/surum.py','ver, size, len(STATIC) + len(assets) + len(local_files()), json','ver, size, len(STATIC) + len([a for a in assets if a not in TEMBEL]) + len(local_files()), json')
p=R+'docs/telif-kontrol.md';yaz(p,A(p).rstrip('\n')+'''

## Zafer müziği resimleri (`data/plak.js`, v%s)
- Plaklar bu proje için kodla üretildi. Üzerlerindeki on simgenin ana hattı game-icons.net'ten (Delapouite: trumpet, drum, trumpet-flag, party-popper, spiked-dragon-head, ship-wheel, djembe; Lorc: ringing-bell, hood, eagle-emblem), CC BY 3.0. Ticari kullanım ve değiştirme serbest, ad anma zorunlu: Lisanslar sayfasında var. **Uygun**
- Hilal, şimşek, bulut, güneş ve savaş davulu kendi çizimimiz.

## Ana menü, giriş ve eğitim (v%s)
- Sahneler aynı yükseklik verisinden (yukarıdaki harita zemini) kodla üretildi, uçuş filmi bu sahnelerden kare kare çizildi. Bulutlar ve Komutan Gökçe kendi çizimimiz. Dışarıdan görsel alınmadı. **Uygun**
'''%(V,V))
p=R+'CLAUDE.md';s=A(p);a='## Sürüm adı kuralı (kullanıcı istedi, 20 Aralık 2026)';assert s.count(a)==1
s=s.replace(a,A(S+'uygula/notlar.md').replace('@V@','v'+V)+a)
b="Bu `js/` dosyaları klasik betiktir ve `index.html`'de bu sırayla yüklenir (`oyun`, `simgeler`, `sunucu`, `cevrimici`).";assert s.count(b)==1
s=s.replace(b,"Bu `js/` dosyaları klasik betiktir ve `index.html`'de bu sırayla yüklenir (`oyun`, `simgeler`, `sunucu`, `cevrimici`, `egitim`).")
b="`snd` ve `mus` açılıştan sonra `FA_get` ile yüklenir";assert s.count(b)==1
s=s.replace(b,"`snd`, `mus`, `giris`, `gecis`, `gir` ve `plak` gerektiğinde `FA_get` ile yüklenir");yaz(p,s)
print('uygulandı',V)
