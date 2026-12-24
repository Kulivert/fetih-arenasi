# tüm testler dondurulmuş kopyada: bash deneme.sh AD [KAYNAK]   (kaynak verilmezse tasarım kopyası; depo verilirse testleri zaten uyarlanmış sayılır; bakım bayrağı çıkarılır)
S=/tmp/claude-0/s/974029130000/scratchpad; V=${1:-d1}; D=$S/deneme; K=${2:-$S/kopya}; rm -rf $D; mkdir $D; (cd $K && tar --exclude=./.git --exclude=./node_modules --exclude=./android/.gradle -cf - .) | tar -xf - -C $D
python3 -I - $D <<'P'
import sys,json
p=sys.argv[1]+'/version.json';d=json.load(open(p));d.pop('bakim',None);d.pop('bitis',None);open(p,'w').write(json.dumps(d,separators=(',',':')))
P
[ -n "$2" ] || python3 -I $S/testyama.py $D || exit 1
sed "s#/home/user/fetih-arenasi#$D#g" $S/on1.py > $S/on1d.py
python3 -I $S/gtest/gwyama.py $D 8779 $S/gtest/gwd.py || exit 1; for i in 1 2 3; do sed "s/PORT=8779/PORT=878$i/" $S/gtest/gwd.py > $S/gtest/gwd$i.py; done
rm -f $S/o${V}_* $S/ot$V.log $S/ekran$V.log $S/gtest/gw$V.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1d.py $d > "$S/o${V}_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1d.py $d > "$S/o${V}_${d// /}" 2>&1 & done; wait
cd $D; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot$V.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran$V --hızlı > $S/ekran$V.log 2>&1 &
(cd $S/gtest; timeout 200 python3 -u -I gwd1.py W 1 1b 2 > g1.log 2>&1 & timeout 200 python3 -u -I gwd2.py 3 4 5 6 7 > g2.log 2>&1 & timeout 200 python3 -u -I gwd3.py 8 9 10 12 13 11 > g3.log 2>&1 & wait; cat g1.log g2.log g3.log > gw$V.log; echo "TOPLAM: $(grep -c ^TAMAM gw$V.log) tamam, $(grep -c ^HATA gw$V.log) hata, $(grep -c '^SONUÇ' gw$V.log)/3 parça" >> gw$V.log) & wait; echo BİTTİ
