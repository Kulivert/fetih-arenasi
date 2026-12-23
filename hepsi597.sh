S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o597_* $S/ot597.log $S/ekran597.log $S/gtest/gw597.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o597_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o597_${d// /}" 2>&1 & done; wait
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot597.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran597 --hızlı > $S/ekran597.log 2>&1 & wait
(cd $S/gtest; timeout 400 python3 -u -I gw.py > gw597.log 2>&1)
grep -H "^SONUÇ\|HATA:" $S/o597_*; tail -1 $S/ot597.log; tail -1 $S/ekran597.log; tail -1 $S/gtest/gw597.log
