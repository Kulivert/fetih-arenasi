()=>{window.PMN=[2,1,0,3];M4REQ=true;document.getElementById('menu').style.display='none';jkSelect=g=>g();rkGir=g=>g();start();GID++;const n=RG.length;for(let k=0;k<n;k++){RG[k].o=-1;RG[k].v=0;RG[k].cap=false}
 // iki takım: doğu ve batıdan başlayan, birbirine karışmış topraklar
 const X=RG.map((r,k)=>[LP[k][0]+LP[k][1]*.5,k]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);X.forEach((k,i)=>{RG[k].o=i<n*.42?0:i<n*.5?1:i<n*.6?0:1;RG[k].v=i%5==0?400:200});
 for(const o of[0,1]){const a=RG.map((r,k)=>k).filter(k=>RG[k].o==o&&LR[k]>=1),k=a[o?a.length-3:2];RG[k].cap=true;RG[k].hp=4;RG[k].v=1000}
 ph='war';turn=0;oi=0;round=3;draw();glow();busy=true;return{bölge:n,alan:RG.map(r=>Math.round((()=>{const b=r.g.getBBox();return b.width*b.height/100})()))}}
