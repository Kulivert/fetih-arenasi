S=/tmp/claude-0/s/974029130000/scratchpad; cd $S/menu3
D(){ echo "()=>{document.querySelectorAll('.ovl.dl').forEach(e=>e.remove());const o=dlLoad(),T=dlPick(o.d);o.p={g:0,w:0,ok:0,rg:0,dw:0};$1;dlSave(o);dlShow()}"; }
A=$(D "T.forEach((t,i)=>o.p[t[0]]=i?Math.floor(t[1]*(i==1?1:.5)):Math.ceil(t[1]*.6));o.s=2;o.l=dlDay(-1);o.b=3"); B=$(D "T.forEach(t=>o.p[t[0]]=t[1]);o.s=5;o.l=dlDay()"); C=$(D "o.s=0;o.l=''"); E=$(D "T.forEach(t=>o.p[t[0]]=t[1]);o.s=18;o.l=dlDay()")
(timeout 50 python3 -I gor3.py 9981 $S/oda4 gv "$A@@$B" 932x430 2 & timeout 50 python3 -I gor3.py 9982 $S/oda4 gw "$C@@$E" 568x320 1 & timeout 50 python3 -I gor3.py 9983 $S/oda4 gy "$B@@$C" 1536x730 1 & wait)
python3 -I $S/pencere/pano.py $S/gorev/s.png 2 900 g/gv0_932.png g/gv1_932.png g/gw0_568.png g/gw1_568.png g/gy0_1536.png | tail -1
