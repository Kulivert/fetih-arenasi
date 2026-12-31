// Mağaza dengesi için ölçüm: 3 kişilik oyunu arayüzsüz oynatır, her jokerin kazanma oranına ve
// puana katkısını, maç başına altın/TP gelirini ölçer. Çalıştır: node tools/denge-olcum.js [maç sayısı]
// v7.21'de savaş 5 tura indi; mağaza fiyatları 6 turluk ölçümden geldiği için burada bilerek 6 bırakıldı.
// Kurallar: 18 bölge, 6 savaş turu, bölge 200/400/1000 puan, başkent 3 soru, savunma +100.
const N=+process.argv[2]||60000;
const KOM=[[1,2],[0,3],[0,3,7],[1,2,4,7,11],[3,5,11],[4,6,11,15],[5,15,17],[2,3,8,9,11,12],[7,9],[7,8,10,12],[9,12,13,14,15],[3,4,5,7,12,15],[7,9,10,11,15],[10,14,15,16],[10,13,16],[5,6,10,11,12,13,16,17],[13,14,15,17],[6,15,16]];
const R=Math.random,sec=a=>a[R()*a.length|0];
// Soru bilgisi: kesin (%97), kararsız (%50), bilmiyor (%25) → toplam ~%61, botun Orta seviyesine denk
const BIL=[.97,.5,.25],PAY=[.4,.3,.3],PAYK=[.55,.27,.18];
const soru=k=>{const p=k?PAYK:PAY,r=R();return r<p[0]?0:r<p[0]+p[1]?1:2};
const BP=.6,BQ=.65;
const hata=()=>R()<.11?0:(.15+.85*R())*.12;           // Orta seviye tahmin hatası (oransal)
const sure=()=>2+R()*4;
function mac(J0){
 const J={};J0.forEach(k=>J[k]=1);
 const o=Array(18).fill(-1),v=Array(18).fill(0),cap=Array(18).fill(0),hp=Array(18).fill(0),sh=Array(18).fill(0),tr=Array(18).fill(0),km=Array(18).fill(0),b=[0,0,0],el=[0,0,0];
 let ok=0,al=0;const ord=[0,1,2].sort(()=>R()-.5);
 const bos=()=>o.map((x,i)=>i).filter(i=>o[i]<0);
 // başkentler
 {const s=bos().sort(()=>R()-.5),n=[];s.forEach(k=>{if(n.length<3&&!n.some(x=>KOM[x].includes(k)))n.push(k)});s.forEach(k=>{if(n.length<3&&!n.includes(k))n.push(k)});ord.forEach((p,i)=>{const k=n[i];o[k]=p;v[k]=1000;cap[k]=1;hp[k]=3})}
 // tahmin düellosu: en yakın kazanır, eşitse hızlı olan
 const tahmin=(L)=>{const h={},t={};let a5=0;const kul=J[5]||J[6]||J[15]||J[18]||J[13]||J[14];
  L.forEach(p=>{h[p]=hata();t[p]=sure()});
  if(L.includes(0)&&kul){if(J[5]){J[5]=0;h[0]=0;t[0]=1;a5=1}
   else if(J[6]){J[6]=0;h[0]=.02}
   else if(J[18]){J[18]=0;h[0]=Math.min(h[0],hata())}
   else if(J[15]){J[15]=0;h[0]*=.4}
   else if(J[13]){J[13]=0;L.forEach(p=>{if(p)h[p]=Math.max(h[p],.04)*2.2})}
   else if(J[14]){J[14]=0;h[0]*=.93}}
  return L.slice().sort((x,y)=>h[x]-h[y]||t[x]-t[y])};
 // şıklı soru: rakip(ler)in sonucu ve oyuncunun sonucu birlikte belirlenir. riskli: joker harcamaya değer mi
 const sikli=(rk,p1,risk,kat)=>{let s=soru(kat),res=rk.map(()=>R()<p1),p=BIL[s];
  if(risk&&s>0){
   if(J[4]){J[4]=0;p=1}
   else if(J[8]&&rk.length&&R()<.9){J[8]=0;const d=rk.length==1?res[0]:(res[0]&&res[1])||((res[0]||res[1])&&R()<.5);p=(s==1&&!d)?.35:d?1:0}
   else if(J[9]){J[9]=0;s=soru(0);p=BIL[s];res=rk.map(()=>R()<p1)}
   else if(J[2]){J[2]=0;p=s==2?.5:.8}
   else if(J[0]){J[0]=0;p=s==2?.5:.75}
   else if(J[1]){J[1]=0;p=s==2?.3:.62}}
  const x=R()<p;if(x)ok++;return[x,res]};
 // yayılma
 const sec1=p=>{const s=new Set();o.forEach((x,i)=>{if(x==p)KOM[i].forEach(j=>{if(o[j]<0)s.add(j)})});const a=[...s];return a.length?a:bos()};
 while(bos().length){const[x,r]=sikli([1,2],BQ,0,0),L=[0,1,2].filter(p=>p?r[p-1]:x);if(!L.length)continue;
  const s=L.length==1?[[L[0],3]]:tahmin(L).slice(0,2).map((p,i)=>[p,2-i]);
  s.forEach(([p,n])=>{while(n--&&bos().length){const k=sec(sec1(p));o[k]=p;v[k]=200}})}
 const PU=p=>o.reduce((a,x,i)=>a+(x==p?v[i]:0),0)+b[p];
 // tek soru: saldıran a, savunan d → [saldırı başarılı, savunan bildi]
 const tek=(a,d,kat)=>{let ao,dO;if(a==0){const[x,r]=sikli([d],BP,1,kat);ao=x;dO=r[0]}else if(d==0){const[x,r]=sikli([a],BP,1,0);dO=x;ao=r[0]}else{ao=R()<BP;dO=R()<BP}
  if(!ao)return[false,dO];if(!dO)return[true,false];return[tahmin([a,d])[0]==a,true]};
 for(let tur=1;tur<=6;tur++)for(const p of ord){if(el[p])continue;if([0,1,2].filter(x=>!el[x]).length<2)break;
  let T=new Set();o.forEach((x,i)=>{if(x==p)KOM[i].forEach(j=>{if(o[j]!=p)T.add(j)})});if(tur==6)cap.forEach((c,i)=>{if(c&&o[i]!=p)T.add(i)});T=[...T];if(!T.length)continue;
  let k=sec(T),k2=-1,ku=0,kat=0;
  if(p==0){
   const acik=i=>KOM[i].filter(j=>o[j]!=0).length,ben=o.map((x,i)=>i).filter(i=>o[i]==0);
   if(J[16]&&tur>=2){const h=ben.slice().sort((x,y)=>(cap[y]&&hp[y]==1?9:0)-(cap[x]&&hp[x]==1?9:0)||acik(y)*v[y]-acik(x)*v[x])[0];if(h!=null){sh[h]=1;J[16]=0}}
   if(J[10]){const h=ben.filter(i=>!cap[i]).sort((x,y)=>acik(y)*v[y]-acik(x)*v[x])[0];if(h!=null){tr[h]=1;J[10]=0}}
   if(J[17]){const u=o.map((x,i)=>i).filter(i=>o[i]!=0&&!el[o[i]]&&!T.includes(i)),z=u.filter(i=>cap[i]&&hp[i]==1)[0]??(tur>=4?u.filter(i=>!cap[i]&&v[i]>=1000)[0]:null)??(tur>=5?u.filter(i=>cap[i]).sort((x,y)=>hp[x]-hp[y])[0]:null);if(z!=null){k=z;J[17]=0}}
   if(J[11]){for(const a of T.filter(i=>!cap[i]).sort(()=>R()-.5)){const c=T.filter(i=>i!=a&&!cap[i]&&o[i]==o[a]);if(c.length){k=a;k2=c[0];J[11]=0;break}}}
   if(J[12]&&k2<0&&!cap[k]&&v[k]<1000&&ben.some(i=>!cap[i])){ku=1;J[12]=0}
   if(J[7]){kat=1;J[7]=0}}
  const d=o[k];let w,dk,hak=cap[k]?hp[k]:km[k]?2:1;
  for(;;){[w,dk]=tek(p,d,kat);kat=0;if(!w)break;if(sh[k]){sh[k]=0;continue}if(tr[k]){tr[k]=0;continue}hak--;if(cap[k])hp[k]=Math.max(1,hak);if(hak<=0)break}
  if(!w){if(dk)b[d]+=100;if(ku){const own=o.map((x,i)=>i).filter(i=>o[i]==0&&!cap[i]);if(own.length){const j=sec(own);o[j]=d}}continue}
  if(p==0)al++;
  if(cap[k]){el[d]=1;b[p]+=b[d];b[d]=0;o.forEach((x,i)=>{if(x==d){o[i]=p;cap[i]=0}});v[k]=1000;cap[k]=0}
  else{o[k]=p;v[k]=km[k]?Math.max(400,v[k]):v[k]>=1000?1000:400;if(k2>=0&&o[k2]==d){if(sh[k2])sh[k2]=0;else{o[k2]=p;v[k2]=v[k2]>=1000?1000:400}}if(ku){v[k]*=3;km[k]=1}}}
 const s=[0,1,2].map(PU);let yer=1+[1,2].filter(p=>s[p]>s[0]).length;
 return{yer,puan:s[0],fark:s[0]-Math.max(s[1],s[2]),bolge:o.filter(x=>x==0).length,ok,el:el[0],al}}
function olc(J,n=N){let w=0,pu=0,g=0,t=0,al=0,bo=0;for(let i=0;i<n;i++){const m=mac(J);if(m.yer==1)w++;pu+=m.puan;al+=m.al;bo+=m.bolge;
  let a=[0,30,15,8][m.yer]+Math.min(20,m.bolge*2),x=[0,50,30,20][m.yer]+Math.min(20,m.ok*2);if(m.el){a=Math.min(a,8);x=Math.min(x,20)}g+=a;t+=x}
 return{w:w/n*100,puan:pu/n,altin:g/n,tp:t/n,al:al/n,bolge:bo/n}}
const AD={0:"50/50",1:"Ek Süre (şıklı)",2:"Çift Şans",4:"Doğru Cevap",8:"Casus",9:"Soru Değiştir",5:"Tam Cevap",6:"Yakın Cevap",13:"Sabotaj",14:"Ek Süre (tahmin)",15:"Aralık",18:"İki Deneme",7:"Kategori",10:"Tuzak",11:"Çifte Saldırı",12:"Kumar",16:"Kalkan",17:"Köprü"};
const T0=olc([],N*2),out={taban:T0,joker:{}};
for(const k of Object.keys(AD)){const r=olc([+k]);out.joker[k]={ad:AD[k],kazanma:+(r.w-T0.w).toFixed(2),puan:+(r.puan-T0.puan).toFixed(0)}}
// slotlar: ücretsiz jokerlerle dolu elde bir hak daha açmanın katkısı
const B=[0,2,6],b0=olc(B,N*2);out.slot={};
for(const[id,x]of[["jks1",[0,2,1,6]],["jks2",[0,2,6,15]],["jks3",[0,2,6,10]]]){const r=olc(x,N*2);out.slot[id]={kazanma:+(r.w-b0.w).toFixed(2),puan:+(r.puan-b0.puan).toFixed(0)}}
// slot, satın alınan jokerle de dolabilir
for(const[id,x]of[["jks1",[0,2,4,6]],["jks2",[0,2,6,5]],["jks3",[0,2,6,11]]]){const r=olc(x,N*2);out.slot[id].enGuclu=+(r.w-b0.w).toFixed(2)}
console.log(JSON.stringify(out,null,1));
