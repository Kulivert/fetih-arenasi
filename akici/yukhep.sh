# sürümleri sırayla ölçer (aynı anda çalışırlarsa birbirlerini yavaşlatırlar): bash yukhep.sh
cd /tmp/claude-0/s/974029130000/scratchpad/akici
for q in "9961 surum/477 4.77" "9962 surum/530 5.30" "9963 surum/617 6.17" "9964 surum/628 6.28" "9965 /home/user/fetih-arenasi yeni"; do set -- $q; case $2 in /*) K=$2;; *) K=$PWD/$2;; esac; timeout 70 python3 -I yuk.py $1 $K $3 20 2>&1 | tail -4 | cut -c1-260; done; echo BİTTİ
