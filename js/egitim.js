// ===== EĞİTİM (v6.28) =====
// Komutan Gökçe'nin yönettiği kısa maç: gerçek harita, gerçek soru ekranı ve gerçek savaş parçalarıyla oynanır.
// Yeni hesapta zorunludur (fa_egt: "0" bekliyor, "1" bitti); menüden açılınca "Atla" düğmesi çıkar.
// Soruların süresi işlemez, istatistik, görev ve ödül yazılmaz (TUT.on). Akış gt() ile yürür: maç kapanırsa (GID değişirse) kendiliğinden durur.
const EG={e:null,zor:0,w:null,yer:null,n:0,sah:0};
const EGT=9; // ilerleme noktası sayısı
const EGQ={
 ilk:[["Türkiye Cumhuriyeti’nin başkenti neresidir?","Ankara","İstanbul","İzmir","Bursa"],["Türk bayrağının zemin rengi nedir?","Kırmızı","Mavi","Yeşil","Sarı"],["Bir yılda kaç ay vardır?","12","10","11","14"]],
 sal:[["Türkiye’nin yüz ölçümü bakımından en büyük gölü hangisidir?","Van Gölü","Tuz Gölü","Beyşehir Gölü","İznik Gölü"],["Güneş hangi yönden doğar?","Doğu","Batı","Kuzey","Güney"],["Bir haftada kaç gün vardır?","7","5","6","8"]],
 sav:[["Peri bacalarıyla ünlü yöremiz hangisidir?","Kapadokya","Pamukkale","Efes","Safranbolu"]],
 son:[["İstanbul’u 1453 yılında fetheden Osmanlı padişahı kimdir?","Fatih Sultan Mehmet","Osman Gazi","Yavuz Sultan Selim","Kanuni Sultan Süleyman"],["Türkiye’nin en yüksek dağı hangisidir?","Ağrı Dağı","Uludağ","Erciyes Dağı","Kaçkar Dağı"],["Dünya’nın doğal uydusu hangisidir?","Ay","Güneş","Mars","Venüs"]]},
 EGN=["Ağrı Dağı’nın yüksekliği kaç metredir?",5137];
// soru ekranı gerçek maçtaki gibi kategorisiyle görünsün
{const L=[...Object.values(EGQ).flat(),EGN],K=["Coğrafya","Genel Kültür","Genel Kültür","Coğrafya","Bilim","Genel Kültür","Coğrafya","Tarih","Coğrafya","Bilim","Coğrafya"];L.forEach((q,i)=>{q.i=K[i]})}
const egKat=q=>{CATM.set(q[0],q.i)};
const EGE='<svg viewBox="0 0 48 58" aria-hidden="true"><path d="M13.500 47.500h23.500v8.500a1.500 1.500 0 0 1-1.500 1.500H15a1.500 1.500 0 0 1-1.500-1.500z" fill="#e3a93c" stroke="#3a2206" stroke-width="2"/><path d="M15 48.500C10.500 43 5.800 36.500 3.600 31.800 2 28.200 6.600 25.600 9.300 28.800L13.600 34V6.600C13.600 1.200 21.600 1.200 21.600 6.600V23.500C21.600 19.600 28.300 19.600 28.300 23.700V25.600C28.300 21.900 34.800 22.100 34.800 26V27.900C34.800 24.500 41 24.700 41 28.500V37.500C41 42 38.600 44.800 37.200 48.500Z" fill="#fff" stroke="#10233a" stroke-width="2.400" stroke-linejoin="round"/><path d="M21.600 24v8M28.300 26v6.500M34.800 28.300v5" fill="none" stroke="#10233a" stroke-width="1.800" stroke-linecap="round"/><path d="M17.600 5.200v14" stroke="#cfdceb" stroke-width="2.200" stroke-linecap="round"/></svg>';
const egB=ms=>new Promise(r=>gt(r,ms)),egM=f=>new Promise(f),
 egAd=()=>{try{return(localStorage.getItem("fa_nick")||"").trim()}catch(e){return""}},
 eg$=s=>EG.e&&EG.e.querySelector(s),
 // öğenin ya da bölgenin ekrandaki kutusu (dikey tutuşta çevrilmiş yerleşime göre)
 egR=(x,el)=>{if(typeof x=="number"){const[a,b]=scr(x,RG[x].cap&&el?KY:0),k=svg.getBoundingClientRect(),z=Math.max(k.width,k.height)/1000,r=(RG[x].cap?46:36)*z;return{x:a-r,y:b-r,w:2*r,h:2*r,c:1}}const r=x.getBoundingClientRect();return PT()?{x:r.top,y:innerWidth-r.right,w:r.height,h:r.width}:{x:r.left,y:r.top,w:r.width,h:r.height}},
 egW=()=>PT()?[innerHeight,innerWidth]:[innerWidth,innerHeight],
 egU=()=>{const[w,h]=egW();return Math.min(h/430,w/750)},
 // metni kelime kelime belirecek parçalara böler
 egYaz=h=>{let n=0;const t=document.createElement("template");t.innerHTML=h;const gez=x=>[...x.childNodes].forEach(c=>{if(c.nodeType!=3)return gez(c);const f=document.createDocumentFragment();c.nodeValue.split(/(\s+)/).forEach(w=>{if(!w.trim())return f.append(w);const s=document.createElement("i");s.style.setProperty("--n",n++);s.textContent=w;f.append(s)});c.replaceWith(f)});gez(t.content);return[t.innerHTML,n]};
// rehberin büstü: zemin dairesi yok, göz kırpar ve konuşurken ağzı oynar
const egBust=()=>{const r=RK.find(x=>x.ad=="Komutan Gökçe");return`<svg viewBox="0 -3 64 67" aria-hidden="true">${rkSvg(r).replace(/<circle cx="32" cy="32" r="32"[^>]*\/>/,"").replace('clip-path="circle(32px at 32px 32px)"',"")}<g class="eg-gz"><path d="M22.800 33.600Q26.400 28.200 30 33.600Q26.400 37 22.800 33.600Z" fill="#f3cba4"/><path d="M34 33.600Q37.600 28.200 41.200 33.600Q37.600 37 34 33.600Z" fill="#d9a378"/><path d="M22.900 33.500Q26.400 36.300 29.900 33.500M34.100 33.500Q37.600 36.300 41.100 33.500" fill="none" stroke="#1d120c" stroke-width="1.400" stroke-linecap="round"/></g><g class="eg-ag"><path d="M28.500 42.900Q30.600 41.600 32 42.400Q33.400 41.600 35.500 42.900Q34.800 47.200 32 47.200T28.500 42.900Z" fill="#b8323a"/><path d="M29.600 43.300Q32 42.900 34.400 43.300Q33.900 46 32 46T29.600 43.300Z" fill="#5a1014"/><path d="M30 43.350Q32 43 34 43.350L33.700 44.200Q32 44 30.300 44.200Z" fill="#fff"/></g></svg>`};
function egKur(zor){egSok();EG.zor=zor;EG.n=0;const e=EG.e=document.createElement("div");e.id="eg";e.className=zor?"zor":"";
 e.innerHTML=`<svg class="eg-k" aria-hidden="true"><path/></svg><div class="eg-o"></div><div class="eg-h">${EGE}<u></u></div><div class="eg-i"><s></s><p></p></div><div class="eg-s"><i>${rkAv(RK.find(x=>x.ad=="Komutan Gökçe"),34)}</i><p></p></div><div class="eg-p" role="status" aria-live="polite"><div class="eg-g">${egBust()}</div><div class="eg-y"><small><b>Komutan Gökçe</b><span>${"<u></u>".repeat(EGT)}</span></small><p></p></div><button class="eg-d" type="button"><span>Devam</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></button></div>${zor?"":'<button class="eg-a" type="button">Atla</button>'}`;
 document.body.appendChild(e);const a=e.querySelector(".eg-a");if(a)a.onclick=()=>{a.onclick=null;sfx("tikla");try{localStorage.setItem("fa_tut","1")}catch(x){__ce(x)}bulKap(()=>showMenu())}}
function egSok(){if(EG.e)EG.e.remove();EG.e=null;EG.w=null;EG.yer=null}
// eğitimi kapatır (menüye dönüşte ve başka bir maç açılınca çağrılır)
function tutRestore(){TUT.on=0;TUT.sec=TUT.bas=null;egSok();if(!EG.sah)document.body.classList.remove("egm");const q=$("qa");q&&q.classList.remove("eg-kl")}
addEventListener("resize",()=>{clearTimeout(EG.t);EG.t=setTimeout(()=>{try{EG.e&&EG.yer&&EG.yer()}catch(x){__ce(x)}},260)});
addEventListener("keydown",ev=>{if(EG.w&&(ev.key=="Enter"||ev.key==" ")){ev.preventDefault();EG.w()}});
/* ---- anlatım parçaları ---- */
// ilerleme noktaları
const egAdim=n=>{EG.n=n;const e=EG.e;e&&e.querySelectorAll(".eg-y small u").forEach((u,i)=>{u.className=i<n?"d":i==n?"s":""})};
// konuşma paneli: Devam'a (ya da panele) dokununca çözülür. o.yok: düğmesiz, hemen döner
function egKon(h,o={}){egEl();const p=eg$(".eg-p");if(!p)return new Promise(()=>{});const d=p.querySelector(".eg-d"),[t,n]=egYaz(h);p.querySelector(".eg-y>p").innerHTML=t;p.querySelector(".eg-d span").textContent=o.dug||"Devam";p.classList.toggle("yok",!!o.yok);p.classList.add("on","kon");eg$(".eg-s").classList.remove("on");clearTimeout(EG.k);EG.k=gt(()=>p.classList.remove("kon"),n*62+260);if(o.isik!=null)egIsik(o.isik);else egIsik();sfx("isaret");
 if(o.yok)return Promise.resolve();const t0=performance.now();return new Promise(r=>{EG.w=()=>{if(performance.now()-t0<420)return;EG.w=p.onclick=null;d.blur();sfx("tikla");r()};p.onclick=()=>EG.w&&EG.w()})}
const egSus=()=>{const p=eg$(".eg-p");EG.w=null;if(p){p.onclick=null;p.classList.remove("on","kon")}egIsik()};
// spot ışığı: x öğe, bölge ya da ikisinden oluşan dizi; boşsa kapanır
function egIsik(x){const k=eg$(".eg-k"),o=eg$(".eg-o");if(!k)return;if(x==null){k.classList.remove("on");o.classList.remove("on");EG.yer=null;return}
 EG.yer=()=>{const[W,H]=egW(),u=egU(),r=egR(x),p=r.c?0:7*u,q=r.c?r.w/2:14*u,X=r.x-p,Y=r.y-p,w=r.w+2*p,h=r.h+2*p;k.setAttribute("viewBox",`0 0 ${W} ${H}`);k.firstChild.setAttribute("d",`M0 0H${W}V${H}H0ZM${X+q} ${Y}h${w-2*q}a${q} ${q} 0 0 1 ${q} ${q}v${h-2*q}a${q} ${q} 0 0 1 ${-q} ${q}h${2*q-w}a${q} ${q} 0 0 1 ${-q} ${-q}v${2*q-h}a${q} ${q} 0 0 1 ${q} ${-q}z`);o.style.cssText=`left:${X}px;top:${Y}px;width:${w}px;height:${h}px;border-radius:${q}px`};
 EG.yer();k.classList.add("on");o.classList.add("on")}
// dokunan el; x yoksa gizlenir
function egEl(x){const h=eg$(".eg-h");if(!h)return;h.classList.remove("on");if(x==null){eg$(".eg-i").classList.remove("on");return}const y=()=>{const r=egR(x,1);h.style.left=r.x+r.w/2+"px";h.style.top=r.y+r.h/2+"px"};y();EG.yer=y;void h.offsetWidth;h.classList.add("on")}
// hedefe bağlı küçük ipucu balonu. yon: alt, sag, ust, orta (oksuz)
function egIpu(x,h,yon="alt"){const b=eg$(".eg-i"),s=b.firstChild;b.lastChild.innerHTML=h;b.className="eg-i "+yon;const[W]=egW(),u=egU(),r=egR(x),g=12*u,w=b.offsetWidth,y=b.offsetHeight,cx=r.x+r.w/2,cy=r.y+r.h/2;let X,Y;if(yon=="sag"){X=r.x+r.w+g;Y=cy-y/2}else{X=Math.max(g,Math.min(W-w-g,cx-w/2));Y=yon=="ust"?r.y-y-g:r.y+r.h+g}Y=Math.max(g*.7,Y);b.style.left=X+"px";b.style.top=Y+"px";s.style.cssText=yon=="sag"?`left:0;top:${cy-Y}px`:`left:${Math.max(18*u,Math.min(w-18*u,cx-X))}px;top:${yon=="ust"?"100%":"0"}`;b.classList.add("on")}
// üstteki kısa yönerge (seçim sırasında panel haritayı kapatmasın diye)
function egYon(h){egSus();const s=eg$(".eg-s");if(!h){s&&s.classList.remove("on");return}s.lastChild.innerHTML=h;const t=egR($("top"));s.style.top=t.y+t.h+9*egU()+"px";s.classList.add("on")}
// büyük kısa yazı (Doğru! gibi)
function egPat(t){const d=document.createElement("div"),r=egR($("tm"));d.className="eg-f";d.style.left=r.x+r.w/2+"px";d.style.top=r.y+r.h/2+"px";d.innerHTML=`<i></i><b>${t}</b>`;EG.e.appendChild(d);gt(()=>d.remove(),1500)}
/* ---- maç parçaları ---- */
// şıklı soru: süre 20'de durur. o.op rakip cevapları, o.J joker çubuğu, o.kl jokere basılana kadar şıklar kilitli, o.ac soru açılınca, o.vs başlık. Sonuç: bilindi mi
const egSoru=(q,o={})=>egM(r=>{egYon();egKat(q);askMC(`<span class="qq">${q[0]}</span>`,q,ok=>r(!!ok),o.op||null,ok=>{egEl();if(ok)egPat("Doğru!")},0,o.J,o.vs);clearInterval(window.QI);stopTick();const f=$("tf");if(f)f.style.animationPlayState="paused";const j=o.kl&&document.querySelector("#q .sq-j");if(j&&!j.disabled)$("qa").classList.add("eg-kl");o.ac&&gt(o.ac,420)});
// bölge seçimi: süre yok, yalnızca listedekiler seçilir
const egSec=l=>egM(r=>{turn=0;busy=false;glow();hl(l);TUT.sec=k=>{if(busy||!l.includes(k))return;TUT.sec=null;busy=true;clr();egEl();r(k)}});
const egAl=(p,k)=>egM(r=>{turn=p;glow();atkMark(p,k,()=>{take(k);r()},"🚩")});
// başkent gökten iner, yerine oturunca toz halkası yayılır
async function egKale(p,k){turn=p;glow();const d=IM2[CK[p]][0],z=svg.getBoundingClientRect(),s=Math.max(z.width,z.height)/1000,f=LR[k]||.6,w=d.dw*f*s,h=d.dh*f*s,[x,y]=scr(k,KY),e=document.createElement("div");e.className="eg-l";e.style.cssText=`left:${x}px;top:${y}px;--c:${cv(COL[p])}`;e.innerHTML=`<u style="width:${w*1.5}px;height:${w*.62}px"></u><img alt="" src="data:image/webp;base64,${d.u.split(",").pop()}" style="width:${w}px;height:${h}px;margin:${-h/2}px 0 0 ${-w/2}px">`;document.body.appendChild(e);
 await egB(520);e.classList.add("iner");RG[k].cap=true;take(k);await egB(120);e.lastChild.remove();await egB(620);e.remove()}
// boş kalan bölgeleri rakipler sırayla, başkentlerine yakın olandan başlayarak alır
async function egDoldur(){const uz=(p,k)=>Math.hypot(LP[k][0]-LP[EG.b[p]][0],LP[k][1]-LP[EG.b[p]][1]);for(let p=1;neut().length;p=3-p){turn=p;take(exp(p).sort((x,y)=>uz(p,x)-uz(p,y))[0]);await egB(240)}}
/* ---- akış ---- */
function startTut(){if(!EG.e)egtBas(0)}
// yeni hesapta menünün yerine açılır: önce menü sahnesi düğmesiz görünür, sonra rehber gelir
function egtAc(){EG.sah=1;document.body.classList.add("egm");try{showMenu()}finally{EG.sah=0}egtBas(1)}
function egtBas(zor){if(EG.e)return;document.body.classList.add("egm");egKur(zor);
 const git=()=>{if(!EG.e)return;if($("gir"))return window.setTimeout(git,120);egAkis1().catch(egHata)};window.setTimeout(git,zor?500:350)}
// beklenmedik hata oyuncuyu eğitimde kilitlemesin
function egHata(x){__ce(x);egBit()}
function egBit(){try{localStorage.setItem("fa_egt","1");localStorage.setItem("fa_tut","1")}catch(x){__ce(x)}bulKap(()=>showMenu())}
async function egAkis1(){const ad=xe(egAd());egAdim(0);
 await egKon(EG.zor?`Hoş geldin${ad?`, <b>${ad}</b>`:""}. Ben Komutan Gökçe. Fetih Arenası’nda sana yol göstereceğim.`:`Yeniden hoş geldin${ad?`, <b>${ad}</b>`:""}. Kuralları kısa bir maçla birlikte tekrar edelim.`);
 await egKon("Birlikte <b>kısa bir maç</b> oynayacağız. Süre işlemez, acele etmene gerek yok.",{dug:"Başlayalım"});egSus();
 macKap(()=>{document.body.classList.remove("egm");$("menu").style.display="none";M4REQ=false;window.PMN=[0,1,2];RVN=["Demir Usta","Okçu Aybüke"];TUT.on=1;TUT.bas=()=>egAkis2().catch(egHata);start()})}
async function egAkis2(){const B=EG.b=[11,16,2],ad=p=>`<b>${xe(rkKs(NM[p]))}</b>`;ord=[0,1,2];oi=0;renderOrd();JK=JK0();JK[0]=jkArr({mc:[0],num:[],map:[]});JK[1]=jkArr({mc:[],num:[],map:[]});JK[2]=jkArr({mc:[],num:[],map:[]});busy=true;turn=-1;draw();
 await egB(450);egAdim(1);
 // 1. başkentler
 await egKon("Harita <b>18 bölgeden</b> oluşur. Üç oyuncu bu bölgeleri fethetmek için yarışır.");egSus();await egB(250);
 await egKale(0,B[0]);await egB(350);
 await egKon("Burası senin <b>başkentin</b>. Değeri <b>1000 puan</b>. Başkenti düşen oyuncu elenir.",{isik:B[0]});egSus();await egB(200);
 await egKale(1,B[1]);await egKale(2,B[2]);await egB(350);
 egAdim(2);await egKon("Rakiplerin de hazır. Puanlar burada yazar, maç bittiğinde <b>en çok puanı</b> olan kazanır.",{isik:$("bar")});
 // 2. şıklı soru, bölge seçimi
 egAdim(3);await egKon("Boş bölgeler soruyla dağıtılır. Herkes <b>aynı soruyu</b> aynı anda cevaplar.",{dug:"Soruyu Aç"});egSus();turn=-1;glow();let ok=false;
 for(let i=0;i<EGQ.ilk.length;i++){const q=EGQ.ilk[i];ok=await egSoru(q,{vs:{r:"g",l:[0,1,2]},op:{m:[{c:1,pk:q[2]},{c:2,pk:q[3+i%2]}]},ac:i?null:()=>{egIpu($("tm"),"Gerçek maçta her soru<br>için <b>20 saniyen</b> var.","sag")}});if(ok)break;
  if(i<EGQ.ilk.length-1){await egKon("Bu kez olmadı. Kimse bilemezse bölge dağıtılmaz. <b>Bir soru daha</b> deneyelim.",{dug:"Soruyu Aç"});egSus()}}
 RG[5].hz=1;draw();sfx("baskent");
 await egKon(`${ok?"Yalnızca sen bildin, <b>3 bölge</b> seçeceksin.":"Bu seferlik hakkı ben veriyorum: <b>3 bölge</b> seç."} Sandıklı <b>hazine</b> bölgesi 200 ek puan verir.`,{isik:5});
 for(let n=3;n>0;n--){exqSet({0:n});egYon(n==3?"Parlayan bölgelerden birine dokun":n==2?"Güzel. <b>2 bölge</b> daha seç":"Son hakkın: <b>1 bölge</b> daha seç");const p=egSec(exp(0));if(n==3)gt(()=>TUT.sec&&egEl(5),500);const k=await p;exqSet({0:n-1});await egAl(0,k);await egB(250)}
 egYon();exqSet({});await egB(700);
 // 3. tahmin sorusu
 egAdim(4);await egKon("Birden fazla oyuncu bilirse <b>tahmin sorusu</b> gelir. <b>En yakın</b> sayıyı yazan kazanır.",{dug:"Soruyu Aç"});egSus();turn=-1;glow();
 const[v,ms]=await egM(r=>{egKat(EGN);askNum(EGN[0],(a,b)=>r([a,b]),null,{r:"g",l:[0,1,2]});clearInterval(window.QI);stopTick();$("tf").style.animationPlayState="paused";gt(()=>{egIpu($("tm"),"Kesin bilmen gerekmez,<br><b>aklındaki sayıyı</b> yaz.","sag")},420)});egEl();
 await egB(900);const a=EGN[1],f=Math.abs((v||0)-a),yv=x=>Math.max(50,Math.round(x/50)*50),b1=f>12000?null:yv(a+Math.max(f*1.35+160,410)),b2=f>12000?null:a-Math.max(f*1.9+500,1290)>100?yv(a-Math.max(f*1.9+500,1290)):yv(a+Math.max(f*1.9+500,1290));
 await egM(r=>showRank(a,[[0,v||0,ms||9000,2],[2,b1,7400,b1==null?0:1],[1,b2,6100,0]],r));
 turn=0;glow();await egKon("En yakın tahmin senindi: <b>2 bölge</b> seçeceksin. İkinci en yakın olan 1 bölge alır.");
 for(let n=2;n>0;n--){exqSet({0:n});egYon(n==2?"Parlayan bölgelerden <b>2 tane</b> seç":"<b>1 bölge</b> daha seç");const k=await egSec(exp(0));exqSet({0:n-1});await egAl(0,k);await egB(200)}
 egYon();exqSet({2:1});await egAl(2,exp(2).sort((x,y)=>LP[x][0]-LP[y][0])[0]);exqSet({});await egB(350);
 // 4. kalan bölgeler, savaş
 egAdim(5);await egKon("Kalan bölgeler de böyle paylaşılır. Boş bölge kalmayınca <b>savaş</b> başlar.",{yok:1});await egB(1300);await egDoldur();await egB(700);egSus();
 ph="war";round=1;oi=0;turn=0;draw();warStart();await egB(2700);
 // 5. saldırı ve joker
 const hed=()=>{const f=k=>RG[k].o>0&&!RG[k].cap,l=targets(0).filter(f);return l.length?l:RG.map((r,k)=>k).filter(f)};egAdim(6);
 await egKon("Sıra sende. Sınır komşun olan <b>rakip bölgelerden</b> birine saldır.");
 for(let i=0;i<EGQ.sal.length;i++){oi=0;turn=0;glow();egYon("Saldıracağın bölgeye dokun");const l=hed(),p=egSec(l);if(!i)gt(()=>TUT.sec&&egEl(l.slice().sort((x,y)=>LP[x][1]-LP[y][1])[0]),900);const k=await p,d=RG[k].o,q=EGQ.sal[i];egYon();await egM(r=>atkMark(0,k,r));await egM(r=>atkAnim(0,d,r));
  const ok=await egSoru(q,{vs:{r:"a",a:0,d,s:""},op:{c:d,pk:q[3]},J:{av:JK[0],send:()=>{$("qa").classList.remove("eg-kl");egEl()}},kl:!i,ac:i?null:()=>{const j=document.querySelector("#q .sq-j");if(!j||j.disabled)return;egEl(j);egIpu(j,"Zorlanırsan <b>joker</b> kullan.<br>50/50 iki yanlış şıkkı eler.")}});
  if(ok||i==EGQ.sal.length-1){await egB(300);take(k);await egB(1700);odakSil();await egB(650);await egKon(`${ok?"Bölge artık senin.":"Bu seferlik bölgeyi ben verdim."} Rakipten aldığın her bölge <b>400 puan</b> kazandırır.`);break}
  await egB(300);RG[k].o===d&&savunAn(k);await egB(1300);odakSil();await egKon("Bilemeyince saldırı başarısız olur. <b>Bir kez daha</b> saldır.")}
 egSus();
 // 6. savunma
 egAdim(7);const cf=[];RG.forEach((r,k)=>{if(r.o===0&&!r.cap)RN[k].forEach(j=>{if(RG[j].o>0)cf.push([k,RG[j].o])})});const[sk,sp]=cf.sort((x,y)=>x[1]-y[1]||LP[x[0]][1]-LP[y[0]][1])[0]||[B[0],1];
 await egKon(`Şimdi ${ad(sp)} sana saldırıyor. Soruyu bilirsen bölgeni <b>korursun</b>.`);egSus();oi=ord.indexOf(sp);turn=sp;round=2;glow();
 await egM(r=>atkMark(sp,sk,r));await egM(r=>atkAnim(sp,0,r));{const q=EGQ.sav[0],ok=await egSoru(q,{vs:{r:"a",a:sp,d:0,s:""},op:{c:sp,pk:q[4]}});await egB(300);if(ok){bonus[0]+=100;lr=sk;sfx("savunma");draw();savunAn(sk)}await egB(1700);odakSil();await egB(400);
  await egKon(ok?"Bölgeni korudun ve <b>100 puan</b> kazandın. İkiniz de bilseydiniz tahmin sorusu gelirdi.":"Rakibin de bilemedi, bölge sende kaldı. Bilseydin <b>100 puan</b> kazanırdın.")}
 egSus();
 // 7. başkent, son tur
 egAdim(8);round=ROUNDS;oi=2;turn=2;glow();sonAn();await egB(2500);
 await egKon("Son turda <b>bütün başkentler</b> hedef olur. Her doğru cevap, 3 kaleden birini yıkar.");egSus();
 const K=B[1];await egM(r=>atkMark(2,K,r));await egM(r=>castleFall(K,1,0,2,r));RG[K].hp=1;draw();await egB(350);odakSil();oi=0;turn=0;glow();await egB(800);
 await egKon(`${ad(2)} iki kaleyi yıktı ama bitiremedi. <b>Son kale</b> senin.`,{isik:K});
 ok=false;for(let i=0;i<EGQ.son.length;i++){oi=0;turn=0;glow();egYon("Başkente saldırmak için dokun");const p=egSec([K]);gt(()=>TUT.sec&&egEl(K),500);await p;egYon();await egM(r=>atkMark(0,K,r));await egM(r=>atkAnim(0,1,r));const q=EGQ.son[i];ok=await egSoru(q,{vs:{r:"a",a:0,d:1,s:"Son kale"},op:{c:1,pk:q[3]}});
  if(ok||i==EGQ.son.length-1)break;await egB(300);savunAn(K);await egB(1300);odakSil();await egKon("Kale dayandı. Yılmak yok, <b>bir kez daha</b> dene.")}
 await egB(250);await egM(r=>castleFall(K,1,2,3,r));take(K);elim[1]=true;bonus[0]+=bonus[1];bonus[1]=0;sfx("elim");await egB(700);odakSil();
 for(const k of RG.map((r,j)=>j).filter(j=>RG[j].o===1).sort((x,y)=>Math.hypot(LP[x][0]-LP[K][0],LP[x][1]-LP[K][1])-Math.hypot(LP[y][0]-LP[K][0],LP[y][1]-LP[K][1]))){RG[k].o=0;RG[k].cap=false;lr=k;draw();fetihAn(k);await egB(170)}
 await egB(1500);await egKon(`${ok?"Başkent düştü":"Son vuruşu ben yaptım"}, ${ad(1)} elendi. <b>Bütün bölgeleri ve puanı</b> sana geçti.`);egSus();await egB(300);egSon()}
// bitiş: puan tablosu ve menüye dönüş
function egSon(){const e=EG.e;if(!e)return;const ad=xe(egAd()),cf=Array.from({length:document.body.classList.contains("low")?18:44},(_,i)=>`<s style="left:${Math.random()*100}%;background:${["#ffd679","#e5484d","#2f6fed","#2da44e","#fff"][i%5]};animation-delay:${(.3+Math.random()*2.6).toFixed(2)}s;animation-duration:${(2.6+Math.random()*2).toFixed(2)}s"></s>`).join(""),
 I={b:'<svg viewBox="0 0 24 24"><path d="M6.200 21.500V3" stroke="#ffe9ae" stroke-width="2.400" stroke-linecap="round"/><path d="M7.500 4c3.600-1.700 6.200 2 12 .4v9.200c-5.800 1.600-8.400-2.100-12-.4z" fill="#57d684" stroke="#0a2036" stroke-width=".8"/></svg>',h:`<svg viewBox="-17 -15 34 29">${HZS}</svg>`,s:`<svg viewBox="-34 -34 68 68">${GCD}${GCI.kilic}</svg>`,k:'<svg viewBox="0 0 24 24"><path d="M12 1.800C15.200 4.200 18 5.100 21 5.200 21.100 13 18.400 18.900 12 22.200 5.600 18.900 2.900 13 3 5.200 6 5.100 8.800 4.200 12 1.800Z" fill="#5aa7ff" stroke="#e8f3ff" stroke-width="1.600" stroke-linejoin="round"/><path d="M8 11.800 11 14.800 16 8.800" fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"/></svg>',c:`<img alt="" src="data:image/webp;base64,${IM3[CK[0]][0].split(",").pop()}">`};
 const d=document.createElement("div");d.className="eg-b";d.innerHTML=`<div class="eg-r"></div>${cf}<div class="eg-c"><small>${ad?`Tebrikler, ${ad}`:"Tebrikler"}</small><h2>Eğitim tamamlandı</h2><div class="eg-t">${[["b","200","Boş bölge"],["h","+200","Hazine"],["s","400","Rakip bölgesi"],["k","100","Savunma"],["c","1000","Başkent"]].map(([i,n,t],x)=>`<span style="--i:${x}"><i>${I[i]}</i><b>${n}</b><em>${t}</em></span>`).join("")}</div><p>Gerçek maçta <b>${ROUNDS} savaş turu</b> vardır. Savaşta alınan hazine başka bir bölgeye geçer. Jokerlerini maçtan önce sen seçersin.</p><button class="eg-d" type="button"><span>Arenaya Gir</span></button></div>`;
 e.appendChild(d);const a=e.querySelector(".eg-a");a&&a.remove();sfx("win");d.querySelector(".eg-d").onclick=function(){this.onclick=null;sfx("tikla");egBit()}}
