# v6.18: rövanş onayı (herkes basınca aynı kişilerle yeni maç) + yeni maç müziği. Kullanım: python3 v618.py KÖK
import sys,re,json,base64
K=sys.argv[1]
def ed(P,L):
    P=K+'/'+P;s=open(P,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(P,s.count(a),a[:90]);s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
ed('js/oyun.js',[
 ('<span class="mskv">${avP(s)}</span>','<span class="mskv" data-p="${s}">${avP(s)}</span>'),
 ('<button class="b1">${OL.g?"Rövanş İste":"Rövanş"}</button>','<button class="b1">Rövanş</button>'),
 ('b1.onclick=()=>{sfx("tikla");if(OL.g){b1.disabled=true;b1.textContent="İstek Gönderildi";OLH.rvi();return}RVN=rvAd();start()}','b1.onclick=()=>{sfx("tikla");if(OL.on)return OLH.rvi();RVN=rvAd();start()}'),
])
ed('js/cevrimici.js',[
 # ev sahibi: konuğun rövanş isteği
 (re.search(r'if\(d\.t=="rvi"\)\{.*?return\}\n',open(K+'/js/cevrimici.js',encoding='utf-8').read()).group(0),
  'if(d.t=="rvi"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&RV&&(d.n|0)===RV.gone.length)rvAdd(s);return}\n'),
 # maç bittikten sonra ayrılan: sıra ve harita değil, rövanş listesi güncellenir
 (' {const y=M4ON?M4P[s]:NM[s];note("📡",nick.toUpperCase()+" AYRILDI",',' if(RV)rvLeft(s,nick);else{const y=M4ON?M4P[s]:NM[s];note("📡",nick.toUpperCase()+" AYRILDI",'),
 ('const RNK={},bnm=','''/* ---------- rövanş ----------
   Maç bitince (showEnd) kurulur, yeni maç başlayınca silinir. Maçta kalan herkes "Rövanş"a basınca aynı kişilerle yeni maç başlar.
   ok: kabul edenler, all: kalan oyuncular (null: ev sahibinin listesi henüz gelmedi), gone: [koltuk, ad] maçtan sonra ayrılanlar.
   Koltuklar her cihazın kendi sırasıyla yazılır (0 = bu cihaz); listeyi ev sahibi tutar ve "rvs" ile dağıtır. */
let RV=null;
const rvE=()=>document.querySelector(".ovl.end"),rvN=s=>s==0?"Sen":!OL.g&&OL.rem[s]?OL.rem[s].nick:String((M4ON?M4P:NM)[s]||"Oyuncu"),
 rvOn=(s,n)=>{if(RV&&!RV.ok.includes(0))NTF({ic:"ok",key:"rv"+s,t:n+" rövanş istiyor",s:"Kabul etmek için Rövanş düğmesine bas",snd:"ok"})},
 rvOut=n=>NTF({ic:"no",key:"rvx",t:n+" ayrıldı",s:RV&&!RV.off&&RV.all&&RV.all.length>1?"Rövanşta yerine bot oynar":"Rövanş yapılamıyor"});
function rvOpen(){RV=OL.on?{ok:[],all:OL.g?null:[0].concat(RS().filter(s=>OL.rem[s])),gone:[],go:0,off:0}:null;rvSend();rvDraw()}
function rvSend(){if(RV&&!OL.g)RS().forEach(k=>OL.rem[k]&&send(k,{t:"rvs",a:[RV.ok.map(x=>pq(x,k)),RV.all.map(x=>pq(x,k)),RV.gone.map(([x,n])=>[pq(x,k),n]),RV.go]}))}
function rvDraw(){const e=rvE();if(!e||!RV)return;const b=e.querySelector(".b1"),me=RV.ok.includes(0),k=RV.ok.length,n=RV.all?RV.all.length:0,no=RV.off||(RV.all&&n<2);
 b.disabled=!!(no||me||RV.go);b.textContent=no?"Rövanş yok":RV.go?"Başlıyor…":me?"Bekleniyor"+(n?` ${k}/${n}`:""):"Rövanş"+(k&&n?` ${k}/${n}`:"");b.classList.toggle("ist",!no&&!me&&k>0);
 e.querySelectorAll(".mskv[data-p]").forEach(v=>{const p=+v.dataset.p,g=RV.gone.some(x=>x[0]==p),c=g?"rvg":RV.ok.includes(p)&&!no?"rvk":"";let i=v.querySelector(".rvp");if(!c){if(i)i.remove();return}
  if(!i){i=document.createElement("i");v.appendChild(i)}if(i.dataset.c!=c){i.dataset.c=c;i.className="rvp "+c;i.textContent=g?"Ayrıldı":"Rövanş"}})}
// ev sahibi: s koltuğu kabul etti
function rvAdd(s){if(!RV||RV.go||!RV.all.includes(s)||RV.ok.includes(s)||RV.all.length<2)return;RV.ok.push(s);if(s)rvOn(s,rvN(s));
 if(RV.ok.length==RV.all.length){RV.go=1;gt(()=>{if(!RV||!RV.go||!H||!H.started)return;/* önceki maçtan ayrılan, yeni maçın oyuncusu sayılmaz */H.gone={};RVN=rvAd();start()},1100)}
 rvSend();rvDraw()}
// biri ayrılınca onaylar sıfırlanır: kalanlar kimlerle oynayacağını bilerek yeniden basar
function rvLeft(s,nick){RV.all=RV.all.filter(x=>x!=s);RV.gone.push([s,nick]);RV.ok=[];RV.go=0;rvOut(nick);rvSend();rvDraw()}
// konuk: ev sahibinin listesi (4 sn'de bir yinelenir, kaybolan istek yeniden gönderilir)
function rvMsg(a){if(!Array.isArray(a[0])||!Array.isArray(a[1])||!Array.isArray(a[2]))return;const o=RV||{ok:[],gone:[]};if(o.off)return;const g=a[2].length;RV={ok:a[0],all:a[1],gone:a[2],go:a[3]?1:0,off:0};
 if(o.ok.includes(0)&&!RV.ok.includes(0)&&g==o.gone.length){RV.ok.push(0);rvAsk()}
 a[2].slice(o.gone.length).forEach(x=>rvOut(String(x[1])));if(rvE())RV.ok.forEach(s=>{if(s&&!o.ok.includes(s))rvOn(s,rvN(s))});rvDraw()}
const rvAsk=()=>{if(room)room.emit("m",{t:"rvi",n:RV.gone.length,s:++seq}).catch(()=>{})};
// konuk: ev sahibi gitti ya da bağlantı koptu; sonuç ekranı açık kalır
function rvOff(s){if(!RV||RV.off)return;RV.off=1;RV.ok=[];if(s!=null){const n=rvN(s);RV.gone.push([s,n]);rvOut(n)}else NTF({ic:"no",key:"rvx",t:"Bağlantı koptu",s:"Rövanş yapılamıyor"});rvDraw()}
const RNK={},bnm='''),
 ('resync=setInterval(()=>{if(OL.on&&!OL.g&&H&&H.started){dirty=true;flush();','resync=setInterval(()=>{if(OL.on&&!OL.g&&H&&H.started){dirty=true;flush();rvSend();'),
 (" // konuk rövanş ister, ev sahibine bildirim gider\n rvi(){if(room)room.emit(\"m\",{t:\"rvi\",s:++seq}).catch(()=>{})},",
  " // sonuç ekranındaki Rövanş düğmesi (yalnız online)\n rvi(){if(!RV||RV.off||RV.go||RV.ok.includes(0))return;if(!OL.g)return rvAdd(0);RV.ok.push(0);rvAsk();rvDraw()},"),
 ('function leave(){if(room)','function leave(){RV=null;if(room)'),
 ('function hostGone(){','function hostGone(){if(RV&&rvE())return rvOff((M4ON?4:3)-OL.G);'),
 ('if(d.t=="hb"){if(OL.g&&OL.st&&SESS&&m.by!==ME.id){','if(d.t=="hb"){if(RV){if(rvE()&&m.peer===hostPeer&&Array.isArray(d.hu)&&ME.id&&!d.hu.includes(ME.id))rvOff();return}if(OL.g&&OL.st&&SESS&&m.by!==ME.id){'),
 ('  case"mres":','  case"rvs":rvMsg(a);break;\n  case"mres":'),
 ('function mirrorInit4(d){','function mirrorInit4(d){RV=null;if(SESS)sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()});'),
 ('function mirrorInit(d){if(d.m4)return mirrorInit4(d);','function mirrorInit(d){if(d.m4)return mirrorInit4(d);RV=null;if(SESS)sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()});'),
 (' init(pm_){H&&(H.pm=pm_);',' init(pm_){RV=null;H&&(H.pm=pm_);'),
 ('["note","atkAnim","atkMark",','{const o=window.showEnd;window.showEnd=function(...a){const r=o.apply(this,a);try{if(!OL.g||!RV)rvOpen();else rvDraw()}catch(e){__ce(e)}return r}}\n["note","atkAnim","atkMark",'),
])
ed('css/oyun.css',[('@keyframes ensI{to{transform:scale(1.05)}}','''@keyframes ensI{to{transform:scale(1.05)}}
.end .mskv{position:relative}.rvp{position:absolute;z-index:4;left:50%;bottom:-7px;padding:3px 7px;border-radius:8px;font:800 10.5px/1.15 system-ui,sans-serif;white-space:nowrap;color:#04210f;background:#5fe08a;box-shadow:0 0 0 2px #06131f,0 3px 8px #000a;transform:translateX(-50%);animation:rvpI .3s cubic-bezier(.3,1.5,.5,1) both}.rvp.rvg{color:#fff;background:#5d6773}.mskv:has(>.rvg)>:not(.rvp){opacity:.45}@keyframes rvpI{from{opacity:0;transform:translateX(-50%) scale(.5)}}''')])
# müzik
p=K+'/data/mus.js';s=open(p,encoding='utf-8').read();i=s.index('.mus=')+5;d,n=json.JSONDecoder().raw_decode(s[i:])
d['game']=base64.b64encode(open('/tmp/claude-0/s/974029130000/scratchpad/muzik/game_yeni.mp3','rb').read()).decode();open(p,'w',encoding='utf-8').write(s[:i]+json.dumps(d)+s[i+n:])
ed('js/oyun.js',[('"game": 31.797755102040817','"game": 43.42857142857143')])
