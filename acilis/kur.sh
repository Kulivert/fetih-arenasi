S=/tmp/claude-0/s/974029130000/scratchpad; A=/home/user/fetih-arenasi
cp $A/{index.html,manifest.webmanifest} $S/oda2/; cp $A/css/oyun.css $S/oda2/css/; cp $A/js/cevrimici.js $S/oda2/js/
python3 -I $S/akici/oda_yap.py $S/oda2 && python3 -I $S/acilis/yap.py $S/oda2 && python3 -I - <<'P'
p='/tmp/claude-0/s/974029130000/scratchpad/oda2/css/oyun.css';s=open(p,encoding='utf-8').read()
a='#33406b 44%,#0a1730 100%);animation:faFade .35s ease backwards;touch-action:manipulation}';assert s.count(a)==1
open(p,'w',encoding='utf-8').write(s.replace(a,'#33406b 44%,#0a1730 100%);touch-action:manipulation}'))
P
