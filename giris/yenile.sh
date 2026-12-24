S=/tmp/claude-0/s/974029130000/scratchpad
bash $S/menu3/yenile.sh && python3 -I $S/giris/yama.py $S/kopya && python3 -I $S/hud/yama.py $S/kopya && python3 -I $S/bulut/yama.py $S/kopya && python3 -I $S/egitim/yama.py $S/kopya && python3 -I $S/madalya/yama.py $S/kopya && for f in oyun cevrimici sunucu rakip egitim; do node --check $S/kopya/js/$f.js || exit 1; done; echo hepsi tamam
