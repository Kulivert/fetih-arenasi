# 4. pano: maç ekranları (güncel derlemeden) – bash cekim4.sh
S=/tmp/claude-0/s/974029130000/scratchpad; cd $S/uygula; K=$S/kopya
B(){ echo "-js:()=>new Promise(r=>setTimeout(r,$1))"; }
SEC="-js:()=>{for(let i=0;i<3;i++){const e=[...document.querySelectorAll('.jsel .jtl:not(.lk):not(.on):not(.sel)')][0];e&&e.click()}}"
RK="-js:()=>{const e=document.querySelector('.rkg');e&&e.click()}"
(timeout 90 python3 -I cek.py 9971 $K NA 932x430 "-js:()=>{M4REQ=false;offGo()}" "$(B 2200)" "$SEC" "$(B 500)" "js:()=>{}" "-js:()=>{jsForce()}" "$(B 900)" "js:()=>{}" "$RK" "$(B 2600)" "-js:$(cat sahne3.js)" "$(B 1500)" "+js:()=>{}" "-js:$(cat son3.js)" "$(B 2600)" "+js:()=>{}" > n1.log 2>&1) &
(timeout 90 python3 -I cek.py 9972 $K NB 932x430 "-js:()=>{M4REQ=false;offGo()}" "$(B 2200)" "-js:()=>{jsForce()}" "$(B 1500)" "$RK" "$(B 2600)" "-js:$(cat sahne3.js)" "$(B 1500)" "+js:()=>{askExit()}" "-js:()=>{document.querySelectorAll('.cfm').forEach(e=>e.remove())}" "-js:$(cat elen.js)" "$(B 2600)" "+js:()=>{}" > n2.log 2>&1) &
wait; cat n1.log n2.log | cut -c1-260
