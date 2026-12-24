()=>{window.PMN=[2,1,0,3];M4REQ=true;document.getElementById('menu').style.display='none';jkSelect=g=>g();rkGir=g=>g();start();GID++;const n=RG.length;for(let k=0;k<n;k++){RG[k].o=-1;RG[k].v=0;RG[k].cap=false}
 [["Van",1,1],["G.Ege",0,1],["K.Ege",0],["Kars",1]].forEach(([a,o,c])=>{const k=RG.findIndex(r=>r.n==a);RG[k].o=o;RG[k].v=c?1000:200;if(c){RG[k].cap=true;RG[k].hp=4}});
 ph='setup';turn=0;oi=0;round=1;draw();glow();busy=true}
