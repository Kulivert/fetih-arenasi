# 2. pano: menüler (güncel derlemeden) – bash cekim2.sh
S=/tmp/claude-0/s/974029130000/scratchpad; cd $S/uygula; K=$S/kopya
B="-js:()=>new Promise(r=>setTimeout(r,900))"
(timeout 80 python3 -I cek.py 9971 $K MA 932x430 "js:()=>{showMenu()}" "-js:()=>{newGame('o')}" "$B" "js:()=>{}" "-js:()=>{OLH.profile()}" "$B" "js:()=>{}" "-js:()=>{OLH.friends()}" "$B" "js:()=>{}" > m1.log 2>&1) &
(timeout 80 python3 -I cek.py 9972 $K MB 932x430 "js:()=>{showSettings()}" "-js:()=>{OLH.vitrin()}" "$B" "js:()=>{}" "js:()=>{jkCat()}" "-js:()=>{OLH.rankOpen()}" "$B" "js:()=>{}" > m2.log 2>&1) &
(timeout 80 python3 -I cek.py 9973 $K MC 932x430 "-js:()=>{shopScreen('mu')}" "$B" "js:()=>{}" "-js:()=>{showMenu()}" "+js:()=>{dlShow()}" "-js:()=>{showMenu();newGame('o')}" "$B" "-tik:#menu button|Oda Kur" "$B" "js:()=>{}" "-js:()=>{newGame('o')}" "$B" "-tik:#menu button|Eşleş" "$B" "js:()=>{}" > m3.log 2>&1) &
wait; cat m1.log m2.log m3.log | cut -c1-200
