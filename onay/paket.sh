# onay bekleyen iki tasarımı (Oda Kur/Katıl + açılış ekranı) bir köke uygular: bash paket.sh KÖK
set -e; K=$1; S=/tmp/claude-0/s/974029130000/scratchpad
python3 -I $S/akici/oda_yap.py $K; python3 -I $S/acilis/yap.py $K
python3 -I - $K <<'P'
import sys
K=sys.argv[1]+'/'
def ed(p,a,b):
    s=open(K+p,encoding='utf-8').read();assert s.count(a)==1,(p,s.count(a),a[:60]);open(K+p,'w',encoding='utf-8').write(s.replace(a,b))
ed('css/oyun.css','#33406b 44%,#0a1730 100%);animation:faFade .35s ease backwards;touch-action:manipulation}','#33406b 44%,#0a1730 100%);touch-action:manipulation}')
ed('tests/online-testi.py','x.innerText.includes(t))',"x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')))")
s=open(K+'CLAUDE.md',encoding='utf-8').read().rstrip('\n')+'''

## Açılış ekranı ve oda sayfaları (kullanıcı onaylı tasarım)
- Açılış ekranı `index.html` içindeki `html::before` (logo, çizgiye çevrilmiş SVG), `html::after` (gökyüzü, güneş, bulut) ve `#vsp` (ilerleme çubuğu, sürüm) ile çizilir; dosya beklemez. Gökyüzü renkleri `#gir` ve sitedeki `oyna/index.html` ile aynıdır, biri değişirse üçü birlikte değişir.
- Oda Kur ve Odaya Katıl (`cevrimici.js`, `rshell`): oyun türü kartları çevrimiçi sayfadakiyle aynı sahneyi kullanır (`mdS`). Kart başlıkları büyük harflidir, testler yazıyı büyük-küçük harf ayırmadan arar.
- Tanıtım sitesi (`fetiharenasi-site`): görseller `gorsel/` klasöründe. Sahne ya da kale çizimi değişirse `sahne*.webp`, `paylas.jpg` ve ekran görüntüleri yeniden alınır.
'''
open(K+'CLAUDE.md','w',encoding='utf-8').write(s)
P
