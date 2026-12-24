S=/tmp/claude-0/s/974029130000/scratchpad
cp /home/user/fetih-arenasi/js/{oyun,rakip}.js $S/oda2/js/ && python3 -I $S/akici/bot_yap.py $S/oda2 && node --check $S/oda2/js/rakip.js && node --check $S/oda2/js/oyun.js && node $S/akici/bot.js $S/oda2 $S/akici/bot.html && timeout 40 python3 -I $S/akici/html.py $S/akici/bot.html $S/akici/bot.png 1084 640 1.3
