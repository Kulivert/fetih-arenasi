# 60 karelik filmi 4 işlemle çizer: bash gecis_ciz2.sh KLASÖR GENİŞLİK SS KARE_SAYISI
S=/tmp/claude-0/s/974029130000/scratchpad; cd $S/gecis2; K=${1:?};mkdir -p $K
for p in 0 1 2 3;do L="";i=$p;while [ $i -lt $4 ];do [ -s $K/$(printf %04d $i).png ] || L="$L $i";i=$((i+4));done;[ -n "$L" ] && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 kare3.py $K $2 $3 $4 $L > $K.$p.log 2>&1 & done;wait;echo bitti > $K.bitti
