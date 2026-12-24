#!/bin/bash
# bash kuyruk.sh KLASÖR KÖK ŞABLON senaryo...  sırayla ölçer
D=$(dirname "$0"); O=$1; K=$2; T=$3; shift 3; mkdir -p $D/$O
for x in "$@"; do timeout 420 python3 -I $D/olcum.py $K $T $x $D/$O/$x.json 2>&1 | grep -v "agent-proxy\|supabase.co\|If a host\|Use the Read" > $D/$O/$x.log; done; echo BİTTİ > $D/$O/kuyruk.bitti
