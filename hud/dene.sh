# kopyayı baştan kurar: bash dene.sh
S=/tmp/claude-0/s/974029130000/scratchpad/hud; rm -rf $S/dene && mkdir $S/dene && cd /home/user/fetih-arenasi && tar --exclude=.git --exclude=node_modules --exclude=android -cf - . | tar -xf - -C $S/dene && cd $S && python3 -I yama.py dene && node --check dene/js/oyun.js
