S=/tmp/claude-0/s/974029130000/scratchpad
cd /home/user/fetih-arenasi && tar --exclude=.git --exclude=node_modules -cf - . | tar -xf - -C $S/kopya && rm -f $S/kopya/data/zafer.js && python3 -I $S/menu3/yama.py $S/kopya >/dev/null && for f in oyun cevrimici sunucu; do node --check $S/kopya/js/$f.js || exit 1; done; echo yama tamam
