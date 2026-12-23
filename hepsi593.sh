S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o593_* $S/ot593.log $S/ekran593.log $S/gtest/gw593.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o593_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o593_${d// /}" 2>&1 & done; wait
cd $S/gtest; timeout 400 python3 -u -I gw.py > gw593.log 2>&1 &
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot593.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran593 --hızlı > $S/ekran593.log 2>&1 & wait
grep -H "^SONUÇ\|HATA:" $S/o593_*; tail -1 $S/ot593.log; tail -1 $S/ekran593.log; tail -1 $S/gtest/gw593.log
