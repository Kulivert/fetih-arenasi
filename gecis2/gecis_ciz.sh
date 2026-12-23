# film karelerini 4 işlemle çizer: bash gecis_ciz.sh KLASÖR GENİŞLİK SS KARE_SAYISI
K=$1;W=$2;SS=$3;N=$4;rm -rf $K;mkdir -p $K
for p in 0 1 2 3;do L="";i=$p;while [ $i -lt $N ];do L="$L $i";i=$((i+4));done;OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 kare.py $K $W $SS $N $L > $K.$p.log 2>&1 & done;wait
