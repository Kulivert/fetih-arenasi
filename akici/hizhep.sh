cd /tmp/claude-0/s/974029130000/scratchpad/uygula
for t in 1 2; do echo "-- 6.28 ($t)"; timeout 60 python3 -I hiz.py 998$t ../akici/surum/628 4 2>&1 | tail -6 | cut -c1-200; echo "-- yeni ($t)"; timeout 60 python3 -I hiz.py 999$t /home/user/fetih-arenasi 4 2>&1 | tail -6 | cut -c1-200; done; echo BİTTİ
