S=/tmp/claude-0/s/974029130000/scratchpad; rm -f $S/o588_*
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o588_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1.py $d > "$S/o588_${d// /}" 2>&1 & done; wait
cd /home/user/fetih-arenasi; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot588.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran588 --hızlı > $S/ekran588.log 2>&1 & wait
cd $S/gtest; timeout 400 python3 -u -I gw.py > gw588.log 2>&1
grep -H "^SONUÇ\|HATA:" $S/o588_*; tail -1 $S/ot588.log; tail -1 $S/ekran588.log; tail -1 $S/gtest/gw588.log
