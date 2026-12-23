S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o592_* $S/ot592.log $S/ekran592.log $S/gtest/gw592.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o592_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o592_${d// /}" 2>&1 & done; wait
cd $S/gtest; timeout 400 python3 -u -I gw.py > gw592.log 2>&1 &
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot592.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran592 --hızlı > $S/ekran592.log 2>&1 & wait
grep -H "^SONUÇ\|HATA:" $S/o592_*; tail -1 $S/ot592.log; tail -1 $S/ekran592.log; tail -1 $S/gtest/gw592.log
