# küçük önizleme: bash onizle.sh KLASÖR GENİŞLİK N ADIM  (4 işlem)
S=/tmp/claude-0/s/974029130000/scratchpad; cd $S/gecis2; K=$S/akici/$1; rm -rf "$S/akici/${1:?}"; mkdir -p $K
for p in 0 1 2 3;do L="";i=$((p*$4));while [ $i -lt $3 ];do L="$L $i";i=$((i+4*$4));done;OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 kare2.py $K $2 1 $3 $L > $S/akici/$1.$p.log 2>&1 & done;wait
tail -qn1 $S/akici/$1.?.log
