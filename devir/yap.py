# sıra ve devir düzeltmesi: python3 -I yap.py KÖK
import sys
K=sys.argv[1]+'/js/'
def ed(f,L):
    s=open(K+f,encoding='utf-8').read()
    for a,b,*n in L:
        n=n[0] if n else 1;assert s.count(a)==n,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(K+f,'w',encoding='utf-8').write(s)
ed('oyun.js',[
('let ord,oi,ph,nasked,','''/* TDN: sıradaki hamlenin durumu. 0 sürüyor, 1 bitti (sıra geçecek), 2 TDK bölgesindeki kale düşüyor. Kopyayla konuklara gider:
   ev sahibi tam bu arada ayrılırsa oyunu devralan kişi bitmiş hamleyi yeniden oynatmaz (devral).
   RB0: turun başladığı sıra. 2v2'de devralan kişinin dizilimi kaydığı için 0 olmayabilir. */
let TDN=0,TDK=-1,RB0=0;
const tdSet=(v,k)=>{TDN=v;TDK=k==null?-1:k;OL.on&&!OL.g&&OLH.snap()};
// sıradaki geçişte maç bitiyor mu: tek oyuncu kaldı ya da son turda oynayacak kimse yok
const sonMu=()=>{if(OWN().filter(k=>!elim[k]).length<2)return true;if(round<ROUNDS)return false;for(let j=(oi+1)%ord.length;j!=RB0;j=(j+1)%ord.length)if(!elim[ord[j]])return false;return true};
function devral(){turn=ord[oi];if(ph=="war"){if(TDN==2&&RG[TDK]&&RG[TDK].cap&&RG[TDK].o>=0&&RG[TDK].o!=turn)return fin0(TDK)(1);if(TDN==1)return adv()}step()}
let ord,oi,ph,nasked,'''),
('function step0(first){draw();turn=ord[oi];','function step0(first){draw();turn=ord[oi];TDN=0;TDK=-1;'),
('oi=0;ph="setup";round=1;busy=false;asked=[];nasked=[];$("q")','oi=RB0=0;ph="setup";round=1;busy=false;asked=[];nasked=[];$("q")'),
('{ph="war";oi=0;round=1;busy=true;warStart()','{ph="war";oi=RB0=0;round=1;busy=true;warStart()'),
('const fin0=k=>(w,dOk)=>{const go2=()=>{','const fin0=k=>(w,dOk)=>{const go2=()=>{tdSet(1);'),
# elenen kişi ev sahibiyse kimse onun düğmeye basmasını beklemez; maç zaten bitiyorsa "Oyunu İzle" ekranı hiç açılmaz
('if(d===0)gt(()=>elimScreen(adv),2000);else{if(M4ON)','''const son=d>=0&&sonMu();if(d===0&&!son&&!OL.on)gt(()=>elimScreen(adv),2000);else{if(son);else if(d===0)gt(()=>elimScreen(()=>{}),2000);else if(M4ON)'''),
('&&ph=="war")castleFall(k,RG[k].o,casI(k).s,M4?4:3,go2);else go2()};','&&ph=="war"){tdSet(2,k);castleFall(k,RG[k].o,casI(k).s,M4?4:3,go2)}else go2()};'),
('do{oi=(oi+1)%ord.length;if(oi==0&&ph=="war"){round++;nr=1}}while(elim[ord[oi]]);','do{oi=(oi+1)%ord.length;if(oi==RB0&&ph=="war"){round++;nr=1}}while(elim[ord[oi]]);TDN=0;TDK=-1;'),
('function showEnd(w,m,el,son){const e=document.createElement("div");','function showEnd(w,m,el,son){document.querySelectorAll(".ovl.el").forEach(x=>x.remove());const e=document.createElement("div");'),
])
ed('cevrimici.js',[
('trp:Object.keys(TRP).map(k=>[+k,L(TRP[k])])}]','trp:Object.keys(TRP).map(k=>[+k,L(TRP[k])]),dn:[TDN,TDK,M4ON?pq(RB0,G):0]}]',2),
('if(d.trp)window.GTP=d.trp;','if(d.trp)window.GTP=d.trp;{const x=Array.isArray(d.dn)?d.dn:[0,-1,0];TDN=x[0]|0;TDK=x[1]==null?-1:x[1]|0;RB0=x[2]|0}'),
('gt(()=>step(),2200)','gt(devral,2200)',2),
])
