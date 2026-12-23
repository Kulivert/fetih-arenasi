()=>{window.PMN=[2,1,0,3];M4REQ=true;document.getElementById('menu').style.display='none';jkSelect=g=>g();rkGir=g=>g();start();GID++;const n=RG.length;for(let k=0;k<n;k++){RG[k].o=k%4;RG[k].v=200;RG[k].cap=false}
 // gerçekçi bloklar: soldan sağa dört dilim
 const X=RG.map((r,k)=>[LP[k][0],LP[k][1],k]).sort((a,b)=>a[0]-b[0]);X.forEach((x,i)=>{RG[x[2]].o=[1,0,3,2][Math.min(3,Math.floor(i/(n/4)))]});
 for(let o=0;o<4;o++){const k=RG.findIndex((r,k)=>r.o==o&&capOK().includes(k));if(k>=0){RG[k].cap=true;RG[k].hp=4;RG[k].v=1000}}
 ph='war';turn=0;oi=ord.indexOf(0);draw();glow();busy=false}
