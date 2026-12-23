S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o586_*
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o586_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o586_${d// /}" 2>&1 & done; wait
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot586.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran586 --hızlı > $S/ekran586.log 2>&1 & wait
cd $S/gtest; timeout 400 python3 -u -I gw.py > gw586.log 2>&1
grep -H "^SONUÇ\|HATA:" $S/o586_*; tail -1 $S/ot586.log; tail -1 $S/ekran586.log; tail -1 $S/gtest/gw586.log
