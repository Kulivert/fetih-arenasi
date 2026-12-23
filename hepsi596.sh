S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o596_* $S/ot596.log $S/ekran596.log $S/gtest/gw596.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o596_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o596_${d// /}" 2>&1 & done; wait
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot596.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran596 --hızlı > $S/ekran596.log 2>&1 & wait
(cd $S/gtest; timeout 400 python3 -u -I gw.py > gw596.log 2>&1)
grep -H "^SONUÇ\|HATA:" $S/o596_*; tail -1 $S/ot596.log; tail -1 $S/ekran596.log; tail -1 $S/gtest/gw596.log
