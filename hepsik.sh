S=/tmp/claude-0/s/974029130000/scratchpad; V=${1:-599}; rm -f $S/o${V}_* $S/ot$V.log $S/ekran$V.log $S/gtest/gw$V.log
for d in "0" "1" "1 ev"; do timeout 420 python3 -u -I $S/on1k.py $d > "$S/o${V}_${d// /}" 2>&1 & done; wait
for d in "1 mis" "0 ev" "0 mis"; do timeout 420 python3 -u -I $S/on1k.py $d > "$S/o${V}_${d// /}" 2>&1 & done; wait
cd /tmp/claude-0/s/974029130000/scratchpad/kopya3; timeout 290 python3 -u -I tests/oyun-testi.py --hızlı > $S/ot$V.log 2>&1 & timeout 480 python3 -u -I tests/ekran-testi.py $S/ekran$V --hızlı > $S/ekran$V.log 2>&1 &
(cd $S/gtest; timeout 400 python3 -u -I gwk.py > gw$V.log 2>&1) & wait
grep -H "^SONUÇ\|HATA:" $S/o${V}_*; tail -1 $S/ot$V.log; tail -1 $S/ekran$V.log; tail -1 $S/gtest/gw$V.log
