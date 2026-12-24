#!/bin/bash
# bash fpskuyruk.sh KLASÖR  -> v6.36 ile v6.40 adayını sırayla, normal ve 4/6 kat yavaş işlemciyle ölçer
D=$(dirname "$0"); O=$D/$1; mkdir -p $O; S=/tmp/claude-0/s/974029130000/scratchpad
for n in 1 2; do for y in 1 4 6; do for v in eski yeni; do [ $v = eski ] && K=$S/kayma/eski T=tam || K=$S/son640b T=yeni306
 timeout 200 python3 -u -I $D/fps.py $K $T $O/fps_${v}_${y}_$n.json $y 30 2>&1 | grep -v "agent-proxy\|supabase.co\|If a host\|Use the Read" >> $O/fps.log; done; done; done; echo BİTTİ >> $O/fps.log
