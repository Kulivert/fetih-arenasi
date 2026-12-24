()=>{GID++;document.querySelectorAll('.pop,.nt,.note,.ovl,.jsel,.rkg').forEach(e=>e.remove());bulAc();
const O=[1,1,1,0,1,0,0,0,0,0,2,0,0,2,2,2,2,2],B=[[2,1],[6,0],[14,2]];
RG.forEach((r,j)=>{r.o=O[j];r.cap=0;r.v=[200,400,200,300,200][j%5]});
B.forEach(([k,o])=>{RG[k].o=o;RG[k].cap=1;RG[k].v=1000;RG[k].hp=3});ph='war';turn=0;round=3;draw();
MAC.q=18;MAC.ok=13;MAC.m=5;MAC.f=4;MAC.s=3;MAC.y=1;MAC.k={'Tarih':[5,4],'Coğrafya':[4,3]};
return B.map(([k])=>basOK(k)).join()+' '+OWN().map(k=>NM[k]+':'+SC(k)).join(' ')}
