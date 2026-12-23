S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o598_* $S/ot598.log $S/ekran598.log $S/gtest/gw598.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o598_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o598_${d// /}" 2>&1 & done; wait
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot598.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran598 --hızlı > $S/ekran598.log 2>&1 & wait
(cd $S/gtest; timeout 400 python3 -u -I gw.py > gw598.log 2>&1)
grep -H "^SONUÇ\|HATA:" $S/o598_*; tail -1 $S/ot598.log; tail -1 $S/ekran598.log; tail -1 $S/gtest/gw598.log
