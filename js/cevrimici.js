
/* Kullanıcı adı kuralı: 3-14 karakter; harf, rakam, boşluk, alt çizgi, nokta, tire. Uygun değilse nedenini söyleyen mesaj döner, uygunsa "". */
function nkMsg(v){v=String(v||"");const bad=[...new Set([...v].filter(c=>!/[\p{L}\p{N} _.\-]/u.test(c)))];
 if(bad.length)return"Kullanıcı adında "+bad.slice(0,4).map(c=>"“"+c+"”").join(", ")+" kullanılamaz. Harf, rakam, boşluk, alt çizgi (_), nokta (.) ve tire (-) kullanabilirsin.";
 const n=[...v].length;if(n<3)return"Kullanıcı adı en az 3 karakter olmalı.";if(n>14)return"Kullanıcı adı en fazla 14 karakter olabilir.";return""}
const OLH=(()=>{
const LOOP=(f,ms)=>{const w=()=>{try{if(!document.hidden)f()}catch(e){__ce(e)}setTimeout(w,ms)};setTimeout(w,0)};
/* pm (=pq): ev sahibinin x numaralı oyuncusu G koltuğundaki konuğun ekranında kaç numaradır. don: ev sahibinin dizisini G koltuğuna göre döndürür. */
const KN=()=>M4ON?4:3,pm=(x,G)=>x<0?x:(x-G+KN())%KN(),pq=pm,don=(a,G)=>Array.from({length:KN()},(_,i)=>a[(i+G)%KN()]),esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])),TK1=/\u0001(\d)\u0001/g,mapTok=(s,G)=>String(s).replace(TK1,(m,i)=>"\u0001"+pm(+i,G)+"\u0001").replace(/\u0002(\d)\u0002/g,(m,i)=>"\u0002"+pq(+i,G)+"\u0002");
const vsMap=(v,G)=>v?{r:v.r,a:v.a==null?-1:pm(v.a,G),d:v.d==null?-1:pm(v.d,G),l:v.l?v.l.map(x=>pq(x,G)):null,s:v.s||"",y:v.y||null}:null;
const API={room:null,db:null,user:null},ME={id:null,name:"",nick:"",admin:false};window.meReset=()=>{ME.id=null;ME.admin=false};
const fbW=window.fbW=d=>{try{if(!(window.FA_SRV&&window.FA_SRV.__supa))return;Promise.resolve(API.db||window.FA_SRV.use("db")).then(db=>db.doc("feedback/"+Date.now()+"_"+Math.random().toString(36).slice(2,5)).set(Object.assign({n:ME.nick||""},d))).catch(x=>{try{window.__erep&&__erep(d.k+" kaydı yazılamadı: "+(x&&x.message||x),"kayit")}catch(y){__ce(y)}})}catch(e){__ce(e)}};
{window.__bc=[];const bcp=window.__bcp=t=>{try{const a=window.__bc;a.push(Math.round(performance.now()/1000)+"s "+String(t).slice(0,38));if(a.length>30)a.shift()}catch(e){__ce(e)}};
addEventListener("click",e=>{try{const t=e.target&&e.target.closest&&e.target.closest("button,[data-k],[data-i],.jtl,.jcd")||e.target,c=t.className&&t.className.baseVal!==undefined?t.className.baseVal:t.className;bcp("tık "+(t.id||String(c||"").split(" ")[0]||t.tagName)+" "+String(t.textContent||"").trim().slice(0,12))}catch(x){__ce(x)}},true);
let lph="";setInterval(()=>{if(document.hidden)return;try{const p=(typeof ph!=="undefined"?ph:"")+"|"+(OL.on?"on":"bot");if(p!==lph){lph=p;bcp("faz "+p)}}catch(e){__ce(e)}},1000);
const es=new Set(),cn={},rp=(tag,m,src,stk,lim)=>{try{m=String(m||"").slice(0,160);if(!m||/audio device|AudioContext|NotAllowedError|play\(\) request|Load failed|Failed to fetch|NetworkError|network connection was lost/i.test(m)||es.has(tag+m)||(cn[tag]||0)>=(lim||3)||!(window.FA_SRV&&window.FA_SRV.__supa)||!API.db)return;es.add(tag+m);cn[tag]=(cn[tag]||0)+1;const v=(document.title.match(/v(\d+\.\d+)/)||[])[1]||"?",ua=navigator.userAgent,bc=(window.__bc||[]).slice(-6).join(" > ").slice(0,170);
 Promise.resolve(API.db.doc("feedback/"+Date.now()).set({k:"hata",t:("[Otomatik] "+tag+" v"+v+" · "+(/FetihApp/.test(ua)?"uygulama":"web")+" · "+(/Android/i.test(ua)?"Android":/iPhone|iPad/i.test(ua)?"iOS":"diğer")+" · "+(()=>{try{return (OL.on?"online":"bot")+"/"+(ph||"menü")+(document.querySelector(".jsel")?"/joker":"")+($("menu").style.display=="flex"?"/menü":"")}catch(e){return ""}})()+" · "+(src||"")+" · "+m+(stk?" · "+String(stk).replace(/\s+/g," ").slice(0,110):"")+((window.__ce&&__ce.a&&__ce.a.length)?" · Yutulan: "+__ce.a.slice(-3).map(x=>x.t+"s "+x.m).join(" | ").slice(0,150):"")+(bc?" · İzleme: "+bc:"")).slice(0,590),n:ME.nick||""})).catch(()=>{})}catch(e){__ce(e)}};
window.__rp=rp;window.__erep=(m,src,stk)=>rp("HATA",m,src,stk,5);
addEventListener("error",e=>window.__erep(e.message,String(e.filename||"").split("/").pop()+":"+e.lineno+":"+e.colno,e.error&&e.error.stack&&String(e.error.stack).split("\n").slice(1,3).join(" ")));addEventListener("unhandledrejection",e=>window.__erep(e.reason&&e.reason.message||e.reason,"promise",e.reason&&e.reason.stack&&String(e.reason.stack).split("\n").slice(1,3).join(" ")));
// takılma bekçisi + kural kontrolleri
let qh="",qt=0;setInterval(()=>{try{if(document.visibilityState!=="visible")return;const q=$("q"),sh=q&&getComputedStyle(q).display!="none"&&q.textContent.length>5;if(sh){const h=q.textContent.slice(0,80);if(h!==qh){qh=h;qt=performance.now()}else if(performance.now()-qt>75000){qt=performance.now()+1e9;rp("TAKILMA","soru ekranı 75 sn'den uzun süre değişmedi","bekçi",null,2)}}else{qh="";qt=0}
 if(typeof RG!=="undefined"&&typeof ph!=="undefined"&&ph&&ph!=="menu"){const bad=[];RG.forEach((r,k)=>{if(r&&!(r.o>=-1&&r.o<OWN().length))bad.push("bölge "+k+" sahibi "+r.o)});OWN().forEach(p=>{try{if(SC(p)<0)bad.push("puan eksi "+p);if(JK&&JK[p]&&Object.values(JK[p]).some(v=>v<0))bad.push("joker sayısı eksi "+p)}catch(e){__ce(e)}});if(bad.length)rp("KURAL",bad.join(", "),"kontrol",null,3)}}catch(e){__ce(e)}},5000);
}
let RES=null,SESS=null,GOADM=false,GOCREATE=false,LTK=0;const SK="fa_sess",sessGet=()=>{try{const o=JSON.parse(localStorage.getItem(SK)||"null");return o&&o.c&&Date.now()-o.t<3e5?o:null}catch(e){return null}},sessSet=o=>{try{o?localStorage.setItem(SK,JSON.stringify(o)):localStorage.removeItem(SK)}catch(e){__ce(e)}};
let BNON=false,room=null,seq=0,AID=0,PEND={},dirty=false,dTm=null,lastJ="",hostPeer=null,H=null,CURSEL=null,SELID=0,hello=null,subs=[],resync=null,bnEl=null,adminSubs=[];
window.OLWAIT=(peer,on)=>{try{document.querySelectorAll(".olw").forEach(x=>x.remove());clearTimeout(window.__owt);if(!on||!OL.on||!OL.st&&!(H&&H.started))return;let nk="";try{if(H&&H.slots)RS().forEach(k=>{const sl=H.slots[k];if(sl&&sl.peer===peer)nk=sl.nick||""})}catch(e){__ce(e)}try{RS().forEach(k=>{const r=OL.rem&&OL.rem[k];if(r&&r.peer===peer)nk=r.nick||nk})}catch(e){__ce(e)}const e=document.createElement("div");e.className="olw";e.innerHTML='<i class="olws"></i><span>'+(nk?"<b>"+esc(nk)+"</b> bekleniyor…":"Bir oyuncu bekleniyor…")+"<small>Bağlantı yeniden kuruluyor</small></span>";document.body.appendChild(e);window.__owt=setTimeout(()=>e.remove(),25000)}catch(e){__ce(e)}};
const menu=()=>$("menu");
const KR=["1234567890","qwertyuıopğü","asdfghjklşi","zxcvbnmöç"];let KT=null,KC=false,vk=null;
function closeKb(){if(vk){vk.remove();vk=null}KT=null;menu().classList.remove("kb")}
function renderKb(){const sym=!!(KT&&KT.dataset.sym),k=c=>`<button data-k="${c}" class="ks">${c}</button>`,L=c=>KC?c.toLocaleUpperCase("tr"):c,row=(r,x)=>`<div class="kr">${x&&x.pre||""}${[...r].map(c=>`<button data-k="${c}">${L(c)}</button>`).join("")}${x&&x.post||""}</div>`;
 vk.innerHTML=row(KR[0],{post:'<button data-k="⌫" class="kdel">⌫ Sil</button>'})+row(KR[1])+row(KR[2])+row(KR[3],{pre:'<button data-k="⇧" class="kw">⇧</button>'})+'<div class="kr">'+(KT&&KT.dataset.paste?'<button data-k="📋" class="kw kpa">📋 Yapıştır</button>':"")+(sym?["!","_","-"].map(k).join(""):k(","))+'<button data-k=" " class="ksp">boşluk</button>'+(sym?[".","@","+"].map(k).join(""):k("."))+'<button data-k="✔" class="kw kok">Tamam</button></div>';
 vk.querySelectorAll("button").forEach(b=>{if(b.dataset.k==="📋")b.onclick=e=>{e.preventDefault();sfx("tus");kpaste()};else b.onpointerdown=e=>{e.preventDefault();kpress(b.dataset.k)}})}
function kpaste(){const el=KT;if(!el)return;const fail=()=>{const er=document.getElementById("er");if(er)er.textContent="Yapıştırılamadı. Çıkan ‘Yapıştır’ onayına dokunmayı dene veya kodu tuşlarla yaz."};try{navigator.clipboard.readText().then(t=>{if(!KT)return;t=String(t||"").trim();if(el.id==="cd")t=t.replace(/\D/g,"");t=t.slice(0,+el.maxLength||99);if(!t)return fail();el.value=t;KC=false;renderKb()}).catch(fail)}catch(e){fail()}}
function kpress(k){sfx("tus");if(!KT)return;if(k=="📋")return kpaste();if(k=="✔")return closeKb();if(k=="⇧"){if(!KT.dataset.nc)KC=!KC;return renderKb()}let v=KT.value;if(k=="⌫")v=v.slice(0,-1);else if(v.length<(+KT.maxLength||99)){v+=KC?k.toLocaleUpperCase("tr"):k;KC=false}KT.value=v;renderKb()}
function bindKb(root){root.querySelectorAll("input.in").forEach(i=>{i.readOnly=false;i.removeAttribute("inputmode");i.onclick=null;if(i.dataset.na||i.dataset.nc||i.dataset.sym||i.type=="password"){i.setAttribute("autocapitalize","none");i.setAttribute("autocorrect","off");i.spellcheck=false}if(/@|posta/i.test(i.placeholder||"")){i.setAttribute("inputmode","email");i.setAttribute("autocomplete","email")}i.setAttribute("enterkeyhint","done");i.addEventListener("keydown",e=>{if(e.key=="Enter")i.blur()});i.addEventListener("focus",()=>setTimeout(()=>{try{i.scrollIntoView({block:"center"})}catch(e){__ce(e)}},350))})}
// başlık (t) ve alt yazı (sub) düz metindir, kaçışı burada yapılır; body HTML'dir, içindeki her değişken çağıranda esc() ile yazılır
function shell(t,sub,body){closeKb();const m=menu();mnUst(t);m.style.display="flex";m.innerHTML=`<div class="mh"><img class="mlogo" alt="" src="${cu("o")}"><div class="mtt">${esc(t)}</div><div class="msb">${esc(sub||"")}</div><div class="mver">${document.title.replace(/^.*[–-]\s*/,"")}</div></div><div class="mb ol">${body||""}</div>`;const r=m.querySelector(".mb");bindKb(r);return r}
(()=>{const m=document.getElementById("menu");if(!m)return;const f=()=>m.querySelectorAll("button.mi:not(.bkb)").forEach(b=>{const i=b.querySelector(".ic");if(i&&(i.textContent.trim()=="‹"||i.querySelector(".i-chevL")))b.classList.add("bkb")});new MutationObserver(f).observe(m,{childList:true,subtree:true})})();
function rKbFit(){const m=menu(),b=m&&m.querySelector(".mb.rmb");if(!b)return;b.style.transform="";const a=document.activeElement,vv=window.visualViewport;if(!vv||!a||!a.matches||!a.matches(".rmb input")||vv.height>innerHeight-60)return;const r=(a.closest(".rcd,.rin")||a).getBoundingClientRect(),lo=vv.offsetTop+vv.height-10,hi=vv.offsetTop+6;let d=0;if(r.bottom>lo)d=r.bottom-lo;if(r.top-d<hi)d=r.top-hi;if(d>0)b.style.transform="translateY("+(-Math.round(d))+"px)"}
function rKbOn(){if(window.__rkb)return;window.__rkb=1;const f=()=>{rKbFit();[120,350,700].forEach(t=>setTimeout(rKbFit,t))};document.addEventListener("focusin",f);document.addEventListener("focusout",()=>setTimeout(rKbFit,60));try{const vv=window.visualViewport;if(vv){vv.addEventListener("resize",rKbFit);vv.addEventListener("scroll",rKbFit)}}catch(e){__ce(e)}}
function rCss(){rKbOn();if(document.getElementById("rmcss"))return;const e=document.createElement("style");e.id="rmcss";e.textContent=".rmb{width:min(94%,720px)!important;gap:9px!important;overflow:visible!important}#menu.rm{padding-top:max(10px,var(--sit))!important;padding-bottom:max(10px,var(--sib))}.rmb .rhid{display:none!important}.rmb .rh{display:flex;align-items:center;gap:12px;margin-bottom:2px}.rmb .rh h1{margin:0;font-size:clamp(20px,calc(5*var(--vh)),26px);font-weight:900;line-height:1.1}.rmb .rh small{display:block;opacity:.7;font-size:12px;margin-top:2px}.rmb .rbk{flex:none;height:42px;min-width:42px;box-sizing:border-box;border-radius:12px;border:1px solid #ffffff30;background:#ffffff14;display:flex;align-items:center;justify-content:center;gap:5px;padding:0 13px 0 8px;color:#fff;font:inherit;font-weight:800;font-size:13.5px;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s}.rmb .rbk.sq{padding:0}.rmb .rbk svg{width:22px;height:22px}.rmb .rbk:active,.rmb .rmd button:active{transform:scale(.97)}.rmb .rl2{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#ffd54a}.rmb .rl2 em{font-style:normal;letter-spacing:0;text-transform:none;font-weight:600;color:#fff;opacity:.6}.rmb .rmd{display:grid;grid-template-columns:1fr 1fr;gap:10px}.rmb .rmd button{position:relative;display:flex;align-items:center;gap:12px;padding:10px 34px 10px 10px;border-radius:16px;border:1.5px solid #ffffff28;background:linear-gradient(180deg,#ffffff1c,#ffffff0a);color:#fff;font:inherit;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s,border-color .2s,background-color .2s}.rmb .rmd button.on{border-color:#ffd54a;background:linear-gradient(180deg,#ffd54a30,#ffd54a0a)}.rmb .rart{flex:none;width:clamp(58px,11vw,76px);height:auto}.rmb .rmd b{display:block;font-size:16px;font-weight:900}.rmb .rmd small{display:block;opacity:.7;font-size:12px;margin-top:1px}.rmb .rck{position:absolute;top:50%;right:10px;width:20px;height:20px;margin-top:-10px;border-radius:50%;border:1.5px solid #ffffff55;box-sizing:border-box;display:grid;place-items:center;transition:background-color .2s,border-color .2s}.rmb .rck svg{width:12px;height:12px;opacity:0;transition:opacity .2s}.rmb .on .rck{background:#ffd54a;border-color:#ffd54a;color:#3a2a00}.rmb .on .rck svg{opacity:1}.rmb .rrow{display:flex;gap:10px;align-items:stretch}.rmb .rin{flex:1;min-width:0;display:flex;align-items:center;gap:9px;padding:0 13px;border-radius:14px;border:1px solid #ffffff28;background:#00000038;transition:border-color .2s}.rmb .rin:focus-within{border-color:#ffd54aa0}.rmb .rin>svg{flex:none;width:18px;height:18px;opacity:.6}.rmb .rin .in{flex:1;min-width:0;width:auto;margin:0;border:0;background:none;padding:0;height:48px;font-size:16px;font-weight:700}.rmb .rin .in::placeholder{color:#ffffff70;font-weight:600}.rmb .mi.main{flex:none;width:auto;min-width:min(200px,40%);margin:0;min-height:50px;border:0;border-radius:14px;background:linear-gradient(180deg,#2ec76a,#1b9a49);box-shadow:0 3px 0 #146b34,0 6px 14px #0007;gap:10px}.rmb .mi.main:active{transform:translateY(3px);box-shadow:0 1px 0 #146b34}.rmb .mi.main .ic{width:32px;height:32px;min-width:32px;border-radius:50%;background:#00000026;display:grid;place-items:center;font-size:18px}.rmb .mi.main b{font-size:15.5px;font-weight:900}.rmb .mi.main small{display:block;font-size:11.5px}.rmb .mi.main:disabled{filter:grayscale(.55);opacity:.55!important;box-shadow:none}.rmb .mi.rsm{flex:none;width:auto;margin:0;min-height:50px;border-radius:14px;padding:0 14px 0 10px;gap:8px;background:#ffffff14}.rmb .mi.rsm .ic{width:30px;height:30px;font-size:18px;display:grid;place-items:center}.rmb .mi.rsm small{display:none}.rmb .mi.rsm b{font-size:14px}.rmb .err{margin:-2px 2px 0}.rmb .err:empty{display:none}.rmb .rcd{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(6px,1.6vw,12px);cursor:text}.rmb .rcd i{position:relative;line-height:1;overflow:hidden;box-sizing:border-box;display:grid;place-items:center;height:clamp(52px,calc(16*var(--vh)),68px);border-radius:14px;border:1.5px solid #ffffff2e;background:#00000038;font-style:normal;font-size:clamp(26px,calc(8.5*var(--vh)),36px);font-weight:900;transition:border-color .15s,background-color .15s,transform .15s}.rmb .rcd i.f{border-color:#ffffff60;background:#ffffff14}.rmb .rcd i.rc{border-color:#ffd54a;box-shadow:0 0 0 3px #ffd54a2a}.rmb .rcd i.rc:empty::after{content:'';position:absolute;left:50%;top:30%;width:2px;height:40%;margin-left:-1px;background:#ffd54a;animation:rcur 1s steps(1) infinite}@keyframes rcur{50%{opacity:0}}.rmb .rcd .in{position:absolute;inset:0;width:100%;height:100%;opacity:0;font-size:16px;padding:0;border:0;color:transparent;caret-color:transparent;z-index:1}.rmb .rg{display:grid;grid-template-columns:minmax(170px,.8fr) 1.2fr;gap:12px;align-items:start}.rmb .rg>div{display:flex;flex-direction:column;gap:8px;min-width:0}.rmb .rcard{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:12px 12px 13px;border-radius:18px;border:1px solid #ffffff28;background:radial-gradient(120% 90% at 50% 0,#ffd54a1f,#0000 60%),linear-gradient(180deg,#ffffff1c,#ffffff08)}.rmb .rcard .rl2{justify-content:center}.rmb .rcard .code{width:100%;box-sizing:border-box;font-size:clamp(30px,calc(10*var(--vh)),44px);letter-spacing:.18em;padding:4px 0 4px .18em;border:0;background:none;color:#fff;text-shadow:0 3px 14px #0008}.rmb .rcard>small{opacity:.7;font-size:12px;line-height:1.3}.rmb .rpw{display:flex;align-items:center;gap:7px;margin-top:2px;padding:6px 12px;border-radius:999px;background:#00000038;font-size:12.5px}.rmb .rpw svg{width:15px;height:15px;opacity:.7}.rmb .rpw span{opacity:.7}.rmb .rps{display:flex;align-items:center;gap:10px;min-height:44px;padding:6px 10px 6px 6px;box-sizing:border-box;border-radius:14px;border:1px solid #ffffff24;background:linear-gradient(180deg,#ffffff1c,#ffffff0a);animation:rpin .35s cubic-bezier(.2,1.3,.4,1) backwards}@keyframes rpin{from{opacity:0;transform:translateY(6px) scale(.98)}}.rmb .rps>b{flex:1;min-width:0;text-align:left;color:#fff;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:14.5px;font-weight:800}.rmb .rav{flex:none;width:32px;height:32px;border-radius:10px;display:grid;place-items:center;font-weight:900;font-size:15px;color:#fff;background:hsl(var(--h,210) 55% 42%);box-shadow:inset 0 -2px 0 #0003}.rmb .rav svg{width:16px;height:16px}.rmb .rtg{flex:none;font-style:normal;font-size:11px;font-weight:800;padding:3px 8px;border-radius:999px;background:#ffffff1f}.rmb .rtg.h{background:#ffd54a;color:#3a2a00}.rmb .rps.e{border-style:dashed;border-color:#ffffff30;background:#ffffff08;animation:none}.rmb .rps.e .rav{background:#ffffff10;border:1.5px dashed #ffffff40;box-shadow:none;color:#ffffff90}.rmb .rps.e>b{font-weight:700;opacity:.6}.rmb .rdt{flex:none;display:flex;gap:4px;margin-right:4px}.rmb .rdt i{width:5px;height:5px;border-radius:50%;background:#fff;opacity:.25;animation:rdt 1.2s ease-in-out infinite}.rmb .rdt i:nth-child(2){animation-delay:.2s}.rmb .rdt i:nth-child(3){animation-delay:.4s}@keyframes rdt{30%{opacity:.9;transform:translateY(-2px)}}.rmb .rwt{display:flex;align-items:center;justify-content:center;gap:10px;padding:11px 14px;border-radius:14px;background:#00000030;font-size:13px;font-weight:700}.rmb .rwt span{opacity:.8}.rmb .rg .rrow .mi.main{flex:1;min-width:0}.rmb .rsp{flex:none;width:18px;height:18px;border-radius:50%;border:2.5px solid #ffffff30;border-top-color:#ffd54a;animation:rsp .8s linear infinite}@keyframes rsp{to{transform:rotate(360deg)}}.rmb .tmw{margin:0}.rmb .sr{padding:9px 12px}body.lite .rmb .rps,body.lite .rmb .rdt i{animation:none}";document.head.appendChild(e)}
const RIC=p=>"<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\">"+p+"</svg>",RLK=RIC('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>');
function rshell(t,sub,body){rCss();const b=shell(t,sub,body),m=b.parentNode;m.classList.add("wd","rm");b.classList.add("rmb");
 const bk=[...b.querySelectorAll("button.mi")].find(x=>{const i=x.querySelector(".ic");return i&&i.textContent.trim()=="‹"}),lb=bk?(bk.querySelector("b")||{}).textContent||"":"",sq=!lb||lb=="Geri";
 if(bk){bk.classList.add("rhid");const h=document.createElement("button");h.className="mi bkb rbk";h.innerHTML=`<span class="ic">${RIC('<path d="m15 5-7 7 7 7"/>')}</span><span><b>${esc(sq?"Geri":lb)}</b></span>`;h.onclick=()=>bk.click();m.appendChild(h)}return b}
const rHue=n=>{let h=0;for(const c of String(n||""))h=(h*31+c.codePointAt(0))%360;return h};
const rIni=n=>{const c=[...String(n||"").trim()][0];return c?esc(c.toLocaleUpperCase("tr")):""};
const rSlot=(n,tags)=>n==null?`<div class="rps e"><span class="rav">${RIC('<path d="M12 6v12M6 12h12"/>')}</span><b>Oyuncu bekleniyor</b><i class="rdt"><i></i><i></i><i></i></i></div>`:n===""?`<div class="rps e"><span class="rav"></span><b>Bağlanıyor</b><i class="rdt"><i></i><i></i><i></i></i></div>`:`<div class="rps"><span class="rav" style="--h:${rHue(n)}">${rIni(n)}</span><b>${esc(n)}</b>${(tags||[]).map(x=>`<em class="rtg${x=="Oda sahibi"?" h":""}">${x}</em>`).join("")}</div>`;
const rBot=()=>`<div class="rps"><span class="rav" style="--h:200">${RIC('<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/>')}</span><b>Bot</b></div>`;
const rCode=(c,pw,hint)=>`<div class="rcard"><div class="rl2">Oda Kodu</div><div class="code">${esc(String(c||"").toUpperCase())}</div>${hint?`<small>${hint}</small>`:""}${pw?`<div class="rpw">${RLK}<span>Şifre</span><b>${esc(pw)}</b></div>`:""}</div>`;
/* Kullanıcı adında küfür denetimi. Sunucudaki nick_temiz (supabase-v307.sql) aynı metinleri kullanır: biri değişirse öbürü de değişir, tests/ad-testi.py ikisini karşılaştırır.
   Harf oyunları çözülür (SİKEN, s1k3n, s.i.k.e.n, siiiken, süslü ve Kiril harfler). Kalıplarda S ş'dir, I noktasız ı, O ö, C ç: Aşık, Işık Eren, Sıkı, Götür, Askerim, Şehitler gibi adlar serbest kalır. */
const NKA="âîûşıöçğüаеоркхутмнісѕјԁɡαειοκρτυχνᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘʀꜱᴛᴜᴠᴡʏᴢłøđ@$€!|",NKB="aiuSIOCguaeopkxytmhicsjdgaeiokptuxvabcdefghijklmnoprstuvwyzlodaseii",
 NKR=new RegExp(["s[iI]k(er|en|ey|ec|t[iI]r|i[sS])","sik(em|ic|ik|im|iy|it|ie|ii|in[ie]|t[iI]|d[iI]|me|mi|se|sin|ler|ko|ben|kaf|esi|il(esi|m[iI]S))"," sik(i|t|m|ip|in|inde|inden|li|siz|sok)? ",
" s[iI]?kt[iI]*r"," sk(er[iI]?m|ec[ae]m|ey[iI]m|mek|t[iI]+m)","s[iI]kd[iI]r","s[iI]q(er|en|ey|i[sS]|t[iI]r|im)"," [zx][iI]k(er[iI]m|ey|t[iI]r|i+[sSmk] )",
" g[iI]b(er[iI]m|t[iI]|mek|ey|[iI][sS] )"," (has+)?s[iI]tt[iI]r ","hsktr"," S(ikt[iI]r|[iI]k(er |ey[iI]m|en |i[sS] ))","[^t]orospu"," oros(p|b|top)"," orus[pb]"," ors[pb]"," oropsu",
"[^i]yarr+a+[kgq]"," yarr+a+[mn]"," yara[kq]( |l[iI]|lar|s[iI]z|[iI]m|t)"," yarag[iI]","(dal|at|kara|koca)yara[kq]"," y[ae]?rr[ae]?k","[ aeiIou]amc[iIu][kg]"," amc[iI] ",
"am[iI]?na(ko[^r]|go|so)","am[iI]na [kg]oy(a[rcy]|[iI]*m)"," amI(na|n|n[iI]|s[iI]n[aiI]) "," amInogl"," am(k|salak|yala|dele|biti |q |s[iI]k)","[aeiIouOntkygv]amk ","(ral|ter|ler|lar)amk ",
" awk "," aq ","anan[iI](n[iI]? ?am[iI]|n[iI]?am|s[iI]k|z[iI]s[iI]k|z[iI]n ?am[iI])","anas[iI]n[iI]n ?am[iI]"," anan[iI](z[iI])? ","avrad[iI]n"," koy[iI]+m "," sok(ay[iI]m|ar[iI]m|am )",
"[kg]odu(g|gu|u)?mun ","pezeve[nk]"," pezo ","yavu?[sS]a[kg]","kah[pb]e"," kanc[iI]k","surtu[kg]"," [gk]ava[td] "," gavat","kaltak","keva[sS]e","fahi[sS]e","[^e]kerh?ane",
"genelev( |ler|ci|de)","[kg]ulampara"," ib[iI]?ne"," ipne","[iI]bne "," puSt( |lar|luk|um|un|t)"," pust( |lar|luk)","g[oO]tver"," gtver"," g[oO]t ",
" g[oO]t(e?lek|[oO][sS] |cu |un[ue] |unde|s[iI]k|lala|une?(ko|gir|sok))"," gOt(?!ur|z|eb|al|h)"," piC"," pic( |ler |lik )","pickuru"," oC( |ocu)"," Cuk ",
" [td]a[sS]+a(k( |l[iI]|lar|s[iI]z)|g[iI]( |[mn]))","dalta[sS]+ak"," porn","[^as]porno","pornhub"," seks(?!en|e[kg]|iyon|an|tan)","seks "," sex(?!ta|to)","(grup|oral|anal|cam)sex",
"sev[iI](Sel[iI]m|[sS]me[kl ])","[^yk]azg[iI]n"," azd[iI](m |r([ae]n|[iI]c[iI]))"," abazan","ma[sS]turb","otuzbirc","tecavuz","pedo(f|ph)il","subyanc[iI]"," oglanc[iI] "," va[jg][iI]na",
"[kc]l[iI]tor[iI]s"," sakso(?!f|n)","es[ck]ort"," domal( |[ae]n|t|d[iI]|m|s)"," malafat","e[sS]og?l?u?l?e[sS]e[kg]","itoglu ?it"," [sS]erefs[iI]z"," hays[iI]yets[iI]z"," c[iI]b[iI]l+[iI]yets",
" namus+uz"," ger[iI]zekal"," [vw]eled[iI]?z[iI]na","dumbuk","dey+us"," godo[sS]"," bok( |tan|cu |lu |lar|yiyen|um )"," bombok"," os+ur(u|g|m|a| )","s[iI][cC](ar[iI]m|ay[iI]m)",
" s[iI][cC](t[iI][mnkg]|m[iI]k)","d[oO]l[iI]sraf"," [sS][iI]ll[iI]k ","fuck","fuxk","phuck"," fcuk"," fuk(er)? ","motherf","madafaka"," shit(?!ak)","(bul+|hol+y|dog|horse|dip)shit","bitch",
"biatch"," pus+y ","as+hole","arsehole","(blow|hand)job","cumshot","creampie","gangbang","xvideos","xhamster","redtube","brazzers","onlyfans","faggot","nigger","nigga"," hitler",
"(adolf|heil|hayl) ?hitler","erot[iI][kc]","hentai","whore"," bastard(s|o)? "," (dick|cock|cunt|slut|twat|milf|tits|boobs?|rapist|anal|anus|cum|wanker|xnxx|dildo|penis) "].join("|")),
 NKX=/^(aq|o[cC]|pi[cC]|g[oO]t|s[iI]k|sik([iI]|en|er([iI]m)?|ey[iI]m|i[sSkm]|ici|t[iI]r(git)?)|pu[sS]t|kaSar|orospu(cocugu)?|yarak|amc[iI]k|[iI][bp]ne|pezevenk|surtuk|yav[sS]ak|kah[pb]e|kaltak|gavat|ta[sS]ak|fahi[sS]e|azg[iI]n|porno(cu)?|fuck)$/,/* adın tamamı */
 NKS=/(?:sikke(?= |ci|li|ler|m |si|den |de )| sikender| (?:(?:oz|gun|ay)?[iI]|a|ba|be|de|deg[iI]|e|ek|fa|ka|ke|kla|k[iI]|mu|p|p[iI]|ten|tev|tok|ant[iI]tok)[sS][iI]k)/g,NKI=/S[iI]k(?!t[iI]r|er |ey[iI]m|en |i[sS] )/g,/* serbest "sik"ler: ışık, aşık, klasik, kaşık, sikke */
 NK31=/(^|[^0-9])31 ?(c[iı]|[cç]ek(en|er)?)($|[^a-zçğıöşü])/;
function nkBad(v){const h=String(v||"").trim();if(/^Oyuncu_[0-9a-f]{3,4}(_[0-9a-f]{3})?$/.test(h))return false;/* sunucunun ürettiği ad */
 const tr=(t,a,b)=>{const A=[...a];return[...t].map(c=>{const i=A.indexOf(c);return i<0?c:b[i]}).join("")},k=h.normalize("NFKC").replace(/([a-zçğıöşü])([A-ZÇĞİÖŞÜ])/g,"$1 $2").replace(/[İI]/g,"i").toLowerCase();if(NK31.test(k))return true;
 const u=tr(tr(k,NKA,NKB).normalize("NFKD").replace(/[\u0300-\u036f]/g,""),NKA,NKB),bos=t=>" "+t.replace(/[^a-zSIOC]+/g," ").trim()+" ",tek=t=>t.replace(/([a-zA-Z])\1+/g,"$1"),ser=t=>t.replace(NKS," #").replace(NKI,"#");
 /* rakamlar harf sayılarak (yalnızca harf içeren parçada) ve ayraç sayılarak iki kez bakılır; x: ad + noktalı parçaları birleşik + tek tek yazılan harfleri birleşik */
 return[u.replace(/[^ _.\-]+/g,t=>/[a-zSIOC]/.test(t)?tr(t,"013457","oieast"):t),u].some(t=>{const s=bos(t),j=s.replace(/ /g,""),
  x=ser(s+bos(t.replace(/[_.\-]+(?=[a-zA-Z0-9][a-zA-Z0-9])/g,""))+s.replace(/ ([a-zA-Z]{1,2})(?= )/g,"_$1_").replace(/__/g,"").replace(/_/g," "));
  return NKR.test(x)||NKR.test(ser(tek(x)))||NKX.test(j)||NKX.test(tek(j))})}
window.nkBad=nkBad;
const btn=(ic,t,d,cls)=>`<button class="mi ${cls||""}"><span class="ic">${ic}</span><span><b>${t}</b>${d?`<small>${d}</small>`:""}</span></button>`;
function wire(root,map){[...root.querySelectorAll("button.mi")].forEach((b,i)=>{const f=map[i];if(f)b.onclick=()=>{sfx("tikla");f()}})}
const back=()=>{showMenu()};
const bosD=(ic,t,p)=>`<div class="bosd"><i>${RIC(ic)}</i><b>${t}</b><p>${p}</p></div>`,BOI={ag:'<path d="M2.500 8.500a15 15 0 0 1 19 0M5.800 12a10 10 0 0 1 12.400 0M9 15.500a5 5 0 0 1 6 0M12 19h.01M4 3l16 18"/>',kilit:'<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'};
function unavailable(msg,bk){const g=/giriş yap/.test(msg||"");const b=shell("Online Oyna","",bosD(g?BOI.kilit:BOI.ag,g?"Giriş Gerekli":"Bağlantı Yok",esc(msg||"Online mod şu an kullanılamıyor."))+btn("‹","Geri"));wire(b,[bk||back])}
let LBK=null;
const lback=()=>{const f=LBK;LBK=null;(f||back)()};
function needLogin(fb,bk){if(offNow()){tstShow(NETMSG,2600);return Promise.resolve(false)}LBK=bk||null;return needLogin0(fb).finally(()=>{LBK=null})}
// ===== GİRİŞ EKRANI (v6.28) =====
// Oturumu olmayan oyuncu arayüze ulaşamaz: showMenu() oturum yoksa girAc()'ı çağırır. Arka plan menününkiyle aynıdır ve o anki günün vaktini gösterir (gok.js, gkEv); girişten sonra yerinde kalır.
// Adımlar (data-s): sec = Google / misafir, ad = misafir adı, yuk = bekleme. Ölçü birimi --m, stiller css/oyun.css sonunda.
const GR={e:null,r:[],b:0,oyn:0},
 GRK=RIC('<circle cx="12" cy="8" r="3.600"/><path d="M4.800 20c.4-4 3.300-6.200 7.200-6.200s6.800 2.200 7.200 6.200"/>'),
 GRH=t=>[...t].map((c,i)=>`<span style="--i:${i}">${c}</span>`).join(""),
 grLi=()=>`<p class="gr-t">Devam ederek <a href="${PRIVU}" target="_blank" rel="noopener">Gizlilik Politikası</a>’nı okuduğunu kabul edersin.</p>`,
 grEr=t=>{const x=$("er");if(x)x.textContent=t||""},
 grHe=()=>GR.e&&GR.e.querySelector(".gr-a");
const GRS={
 sec(){const G=gOn(),n=window.FA_SRV.__supa.guestSaved();return`<div class="gr-b">${G?`<button class="gr-g" id="gsb" type="button">${GLOGO}<span>Google ile Devam Et</span></button>`:`<button class="gr-m gr-e" id="grp" type="button"><span>E-posta ile Giriş Yap</span></button>`}<button class="gr-m" id="grm" type="button"><u>${GRK}</u><span>${n?`${esc(n)} ile Devam Et`:"Misafir Olarak Oyna"}</span></button></div><div class="err" id="er" role="alert"></div>${grLi()}`},
 ad(){return`<form class="gr-f"><button class="gr-x" id="grx" type="button" aria-label="Geri">${RIC('<path d="m15 5-7 7 7 7"/>')}</button><b>Kullanıcı Adını Seç</b><div class="gr-r"><input class="in" id="nk" data-na="1" maxlength="14" autocomplete="off" placeholder="3-14 karakter" aria-label="Kullanıcı adı"><button class="gr-o" id="gro" type="submit"><span>Başla</span></button></div><div class="err" id="er" role="alert"></div><p>Misafir hesabı yalnızca bu cihazda açılır. Google'a bağlarsan her cihazdan girebilirsin.</p></form>`},
 yuk(){return`<div class="gr-w"><i></i><span>Giriş yapılıyor</span></div>`}};
function grAdim(s,msg){const a=grHe();if(!a)return;const SB=window.FA_SRV.__supa,e=GR.e;closeKb();e.dataset.s=s;e.classList.remove("kb");if(a.firstChild)a.classList.add("ac");a.innerHTML=`<div class="gr-i">${GRS[s]()}</div>`;if(msg)grEr(msg);bindKb(a);
 const on=(id,f)=>{const b=$(id);if(b)b.onclick=ev=>{ev.preventDefault();sfx("tikla");f()}},mes=v=>{a.classList.toggle("mes",!!v)};
 on("grx",()=>grAdim("sec"));
 on("gsb",async()=>{if(offNow())return grEr(NETMSG);const er=$("er");mes(1);try{sessionStorage.setItem("fa_gd",String(Date.now()))}catch(x){__ce(x)}try{await gGo(er,ok=>{if(ok)girTamam()})}finally{mes(0)}});
 on("grp",()=>{e.classList.add("gizli");supaLogin0(0).then(ok=>{if(ok==="unut"){GR.e=null;e.remove();return}e.classList.remove("gizli");if(ok)girTamam();else{$("menu").style.display="none";gkKoy()}})});
 on("grm",async()=>{if(offNow())return grEr(NETMSG);if(!SB.guestSaved())return grAdim("ad");mes(1);grEr("Bağlanıyor…");try{window.faSetRem(true);if(await SB.guestResume())return girTamam();grAdim("ad")}catch(x){__ce(x);grAdim(SB.guestSaved()?"sec":"ad",String(x&&x.message||x))}finally{mes(0)}});
 const f=a.querySelector("form");if(f)f.onsubmit=async ev=>{ev.preventDefault();if(a.classList.contains("mes"))return;const v=$("nk").value.trim();if(nkMsg(v))return grEr(nkMsg(v));if(window.nkBad(v))return grEr("Bu kullanıcı adı alınamaz.");
  if(offNow())return grEr(NETMSG);sfx("tikla");mes(1);try{document.activeElement.blur()}catch(x){__ce(x)}grEr("Hesabın hazırlanıyor…");window.faSetRem(true);
  try{egtIste(1);await SB.guestNew(v);girTamam()}catch(x){egtIste(0);mes(0);grEr(String(x&&x.message||x))}};
 if(f&&matchMedia("(pointer:fine)").matches)setTimeout(()=>{const x=$("nk");x&&x.focus()},60)}
function girAc(o){o=o||{};const m=$("menu");if(GR.e){if(o.msg)grEr(o.msg);return}GR.b=0;closeKb();gOff();if(m){m.style.display="none";m.className="";m.innerHTML=""}
 let bk=0;try{bk=/access_token=|[?&]code=/.test(location.hash+location.search)||Date.now()-(+sessionStorage.getItem("fa_gd")||0)<9e4;sessionStorage.removeItem("fa_gd")}catch(x){__ce(x)}
 const e=document.createElement("div");e.id="gir";if(GR.oyn||window.__gqo)e.className="hiz";GR.oyn=1;
 e.innerHTML=`<div class="gr-n" aria-hidden="true">${gkHTML()}<div class="gr-d"></div></div>
<div class="gr-l"><svg viewBox="-34 -34 68 68" aria-hidden="true">${GCD}${GCI.kilic}</svg><h1 aria-label="Fetih Arenası"><b aria-hidden="true">${GRH("FETİH")}</b> <b aria-hidden="true">${GRH("ARENASI")}</b></h1><hr></div><div class="gr-a"></div><div class="mver">${document.title.replace(/^.*[–-]\s*/,"")}</div>`;
 const kb=v=>{if(matchMedia("(pointer:coarse)").matches)e.classList.toggle("kb",v)};let kt=0;e.addEventListener("focusin",ev=>{if(ev.target.matches("input")){clearTimeout(kt);kb(true)}});e.addEventListener("focusout",()=>{clearTimeout(kt);kt=setTimeout(()=>kb(false),180)});
 document.body.appendChild(e);GR.e=e;gkKoy();
 const om=o.msg||(window.__otk?"Oturumun kapandı. Yeniden giriş yap.":"");window.__otk=0;grAdim(bk?"yuk":"sec",om);if(bk)setTimeout(()=>{if(GR.e===e&&e.dataset.s=="yuk"&&!GR.b&&!$("gacv"))grAdim("sec")},9000);
 document.documentElement.classList.add("rdy");music("menu");setTimeout(chkUpd,300);setTimeout(()=>{if(GR.e===e)try{gqOto()}catch(x){__ce(x)}},4200)}
window.girAc=girAc;
// çıkış yapıldı: giriş ekranı zaten açıksa (ad seçimi, bekleme) "Giriş yapılıyor" yazısında kalmaz, yarım kalan giriş bırakılır ve seçeneklere dönülür
window.girSec=()=>{if(!GR.e||GR.b||GR.e.dataset.s!="yuk")return;acDone(false);gOff();GR.e.classList.remove("adk");grAdim("sec")};
// oturum açıldı ve ad tamam: hazırlıkları bitir, ilk hesapta eğitime, değilse menüye geç
async function girTamam(){const e=GR.e;if(!e||GR.b)return;GR.b=1;try{sessionStorage.removeItem("fa_gd")}catch(x){__ce(x)}grAdim("yuk");const bek=(p,t)=>Promise.race([p,new Promise(r=>setTimeout(r,t))]);
 try{await bek((async()=>{const us=await window.FA_SRV.use("user"),v=await us.me();localStorage.setItem("fa_adm",v&&v.isOwner?"1":"");localStorage.setItem("fa_bkok",v&&v.isOwner?"1":"")})(),4000);await bek(window.lkPre(window.__au),1500)}catch(x){__ce(x)}
 const q=GR.r;GR.r=[];GR.e=null;e.classList.add("son");if(q.length)q.forEach(f=>f(true));else if(egtLazim())egtAc(1);else showMenu();
 const s=$("menu").querySelector(".anm-s");if(s)s.classList.add("dur");setTimeout(()=>e.remove(),750)}
// eski çağrılar: giriş isteyen her yer aynı ekranı açar
function supaLogin(){return new Promise(r=>{GR.r.push(r);girAc()})}
function needLogin0(){if(window.girVar()){tstShow(NETMSG,2600);return Promise.resolve(false)}return supaLogin()}
// E-postayla giriş yalnızca Google girişi uzaktan kapatılırsa (version.json google:0) sunulur. Yeni hesap burada açılmaz: misafir girişi giriş ekranındadır.
function supaLogin0(){return new Promise(async res=>{
 const SB=window.FA_SRV.__supa;let s=null;try{s=await SB.session()}catch(e){__ce(e)}
 if(s)return res(true);
 const b=shell("Giriş Yap","Hesabınla online oyna",`<input class="in" id="em" data-paste="1" data-sym="1" data-na="1" maxlength="60" placeholder="E-posta"><input class="in" id="pw1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Şifre"><label class="rem"><input type="checkbox" id="rem" checked><span>Bu cihazda hatırla</span></label><div class="err" id="er"></div>${btn("✔","Giriş Yap","","main")}${btn("✉","Şifremi unuttum")}${btn("‹","Geri")}`);
 b.classList.add("ath");
 wire(b,[async()=>{const em=$("em").value.trim().toLowerCase(),pw=$("pw1").value,er=$("er");
   if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return er.textContent="Geçerli bir e-posta yaz.";
   if(pw.length<6)return er.textContent="Şifre en az 6 karakter olmalı.";
   window.faSetRem(($("rem")||{}).checked!==false);er.textContent="Bağlanıyor…";
   try{await SB.signIn(em,pw);res(true)}catch(e){er.textContent=String(e&&e.message||e)}},
   ()=>{const e0=$("em").value.trim().toLowerCase();res("unut");forgot(e0)},()=>{res(false);lback()}])})}
function forgot(e0,msg){const SB=window.FA_SRV.__supa;
 if(SB.isGuestEmail&&SB.isGuestEmail(e0))e0="";
 const b=shell("Şifremi Unuttum","E-postana bir kod gönderilecek",`<input class="in" id="em" data-paste="1" data-sym="1" data-na="1" maxlength="60" placeholder="E-posta" value="${esc(e0||"")}"><div class="err" id="er">${esc(msg||"")}</div>${btn("✉","Kod Gönder","","main")}${btn("‹","Geri")}`);
 wire(b,[async()=>{const em=$("em").value.trim().toLowerCase(),er=$("er");if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return er.textContent="Geçerli bir e-posta yaz.";er.textContent="Gönderiliyor…";try{await SB.reset(em);forgotCode(em)}catch(e){er.textContent=String(e&&e.message||e)}},()=>open()])}
function forgotCode(em,msg){const SB=window.FA_SRV.__supa;
 const b=shell("Kodu Gir","E-postana gelen kodu yaz",`<div class="sr">${esc(em)} adresine kod gönderdik. Gelmezse spam klasörüne bak.</div><input class="in" id="cd" data-paste="1" data-na="1" maxlength="10" placeholder="Kod"><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Doğrula","","main")}${btn("↻","Kodu Tekrar Gönder")}${btn("‹","Geri")}`);
 wire(b,[async()=>{const c=$("cd").value.trim(),er=$("er");if(c.length<4)return er.textContent="Kodu yaz.";er.textContent="Doğrulanıyor…";try{await SB.verifyCode(em,c);recoveryScreen()}catch(e){er.textContent=String(e&&e.message||e)}},async()=>{const er=$("er");er.textContent="Gönderiliyor…";try{await SB.reset(em);er.textContent="Yeni kod gönderildi."}catch(e){er.textContent=String(e&&e.message||e)}},()=>forgot(em)])}
function recoveryScreen(msg){window.__faRecovery=false;const SB=window.FA_SRV.__supa;
 const b=shell("Yeni Şifre","Yeni şifreni belirle",`<input class="in" id="np1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Yeni şifre (en az 6 karakter)"><input class="in" id="np2" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Yeni şifre (tekrar)"><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Şifreyi Kaydet","","main")}${btn("‹","Vazgeç")}`);
 wire(b,[async()=>{const a=$("np1").value,c=$("np2").value,er=$("er");if(a.length<6)return er.textContent="Şifre en az 6 karakter olmalı.";if(a!==c)return er.textContent="İki şifre aynı değil.";er.textContent="Kaydediliyor…";
  try{await SB.setPassword(a);try{history.replaceState(null,"",location.pathname)}catch(e){__ce(e)}open()}catch(e){er.textContent=String(e&&e.message||e)}},()=>{try{history.replaceState(null,"",location.pathname)}catch(e){__ce(e)}back()}])}
if(window.FA_SRV&&window.FA_SRV.__supa){addEventListener("fa-recovery",()=>recoveryScreen());setTimeout(()=>{if(window.__faRecovery)recoveryScreen()},1500)}
// ===== GOOGLE İLE GİRİŞ =====
const GLOGO='<svg viewBox="0 0 48 48" width="20" height="20" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>';
const PRIVU=window.FetihNative?"https://kulivert.github.io/fetih-arenasi/gizlilik.html":"https://fetiharenasi.com/gizlilik.html";
const gBtn=(id,t)=>{try{const S=gSB();if(S&&S.gPrep)setTimeout(()=>S.gPrep().catch(e=>__ce(e)),60)}catch(e){__ce(e)}return gBtn0(id,t)};
const gBtn0=(id,t)=>`<button class="gbtn" id="${id}" type="button">${GLOGO}<span>${t}</span></button>`;
const gSB=()=>window.FA_SRV&&window.FA_SRV.__supa&&window.FA_SRV.__supa.gHas?window.FA_SRV.__supa:null;
const gOn=()=>{const SB=gSB();return!!(SB&&SB.gMode())};
const gOld=()=>!!window.FetihNative&&typeof window.FetihNative.gsi!=="function";
function gUpd(){try{const F=window.FetihNative;if(F&&F.pv&&F.pv()&&F.playUpdate)return F.playUpdate();if(typeof apkBlock=="function")return apkBlock()}catch(e){__ce(e)}toast("Uygulamayı güncelle.")}
const gJpeg=url=>new Promise((res,rej)=>{const im=new Image();im.crossOrigin="anonymous";im.referrerPolicy="no-referrer";im.onload=()=>{try{res(photoJpeg(im,im.naturalWidth,im.naturalHeight))}catch(e){rej(e)}};im.onerror=()=>rej(new Error("Google resmi alınamadı."));im.src=/=s\d+(-c)?$/.test(url)?url.replace(/=s\d+(-c)?$/,"=s256-c"):url});
async function gPhoto(u){const SB=gSB();if(gPhoto.p||!SB)return;const url=SB.gPic(u);if(!url||(u.user_metadata&&u.user_metadata.gp))return;gPhoto.p=1;
 try{const d=await gJpeg(url);try{localStorage.setItem("fa_gph_"+u.id,d)}catch(e){__ce(e)}if(await lookSave(null,d))await SB.metaSet({gp:1})}catch(e){__ce(e)}finally{gPhoto.p=0}}
async function gGo(er,res){if(gGo.b)return;gGo.b=1;try{await gGo0(er,res)}finally{gGo.b=0}}
async function gGo0(er,res){const SB=gSB();if(gOld()){er.textContent="Google ile giriş için uygulamayı güncellemen gerekiyor.";gUpd();return}
 er.textContent="Google açılıyor…";window.faSetRem(true);
 try{const r=await SB.googleIn();if(r==="git")return;er.textContent="";if(!r)return;res(await acChk(1))}catch(e){er.textContent=String(e&&e.message||e)}}
async function gLinkVol(){const SB=gSB();if(!SB)return;if(gOld()){toast("Google'a bağlamak için uygulamayı güncellemen gerekiyor.");gUpd();return}
 try{if(await SB.googleLink()===true){toast("Hesabın Google'a bağlandı.");acChk()}}catch(e){toast(String(e&&e.message||e))}}
function gOv(k,h){let e=$("gacv");if(!e){e=document.createElement("div");e.id="gacv";document.body.appendChild(e)}e.dataset.k=k;e.innerHTML='<div class="cfb">'+h+'</div>';bindKb(e);return e}
function gOff(){const e=$("gacv");if(e)e.remove()}
let ACW=[];const acDone=v=>{const w=ACW;ACW=[];w.forEach(f=>f(v))};const ACN={};
function gQuit(){acDone(false);gOff();api.logout()}
async function nkHas(u){if(u.user_metadata&&u.user_metadata.nick||ACN[u.id])return true;
 try{const D=await FA_SRV.use("db"),p=await D.doc("players/"+u.id).get();if(p.exists&&p.data().nick){ACN[u.id]=1;try{localStorage.setItem("fa_nick",p.data().nick)}catch(e){__ce(e)}return true}return false}catch(e){__ce(e);return true}}
function gNickOv(u,msg){if(!GR.e)girAc();grAdim("yuk");GR.e.classList.add("adk");gOv("ad",`<div class="gr-f"><b>Kullanıcı Adını Seç</b><div class="gr-r"><input class="in" id="gnk" data-na="1" maxlength="14" autocomplete="off" placeholder="3-14 karakter" aria-label="Kullanıcı adı"><button class="gr-o" id="gok" type="button"><span>Başla</span></button></div><div class="err" id="gerr" role="alert">${esc(msg||"")}</div><p>Diğer oyuncular seni bu adla görür.</p><button class="gr-y" id="glo" type="button">Çıkış Yap</button></div>`);
 $("gok").onclick=async()=>{sfx("tikla");const v=$("gnk").value.trim(),er=$("gerr"),bt=$("gok");if(nkMsg(v))return er.textContent=nkMsg(v);if(window.nkBad(v))return er.textContent="Bu kullanıcı adı alınamaz.";er.textContent="Kaydediliyor…";bt.disabled=true;
  try{const SB=gSB();if(!(await SB.nickFree(v)))throw new Error("Bu kullanıcı adı alınmış. Başka bir ad dene.");const D=await FA_SRV.use("db");await D.doc("players/"+u.id).set({nick:v,ts:Date.now()});ACN[u.id]=1;egtIste(1);try{localStorage.setItem("fa_nick",v)}catch(x){__ce(x)}ME.nick=v;SB.metaSet({nick:v}).catch(x=>__ce(x));gOff();try{acctDraw()}catch(x){__ce(x)}acDone(true);acChk()}catch(x){er.textContent=String(x&&x.message||x);bt.disabled=false}};
 $("glo").onclick=()=>{sfx("tikla");gQuit()}}
function gLinkOv(msg){const old=gOld();gOv("bag",`<b>Hesabını Google'a Bağla</b><p>E-postayla giriş kaldırıldı. Hesabını Google'a bağla, bundan sonra Google ile gir. Kupaların, altının ve tüm ilerlemen korunur.</p>${GBB()}${old?'<p>Bunun için önce uygulamayı güncellemen gerekiyor.</p><div class="tbn"><button class="nx" id="gup" type="button">Uygulamayı Güncelle</button></div>':gBtn("gok","Google ile Bağla")}<div class="err" id="gerr">${esc(msg||"")}</div><button class="glo" id="glo" type="button">Çıkış Yap</button>`);
 if(old)$("gup").onclick=()=>{sfx("tikla");gUpd()};
 else $("gok").onclick=async()=>{sfx("tikla");const er=$("gerr");er.textContent="Google açılıyor…";try{const r=await gSB().googleLink();if(r==="git")return;er.textContent="";if(!r)return;gOff();toast("Hesabın Google'a bağlandı.");acChk()}catch(x){er.textContent=String(x&&x.message||x)}};
 $("glo").onclick=()=>{sfx("tikla");gQuit()}}
let ACT=0;
async function acChk(wait){const SB=gSB();if(!SB)return true;let s=null;try{s=await SB.session()}catch(e){__ce(e)}
 const oe=SB.oauthErr(),om=oe?oe.m:"";
 if(!s||!s.user){gOff();acDone(false);if(GR.e){if(GR.e.dataset.s=="yuk"&&!GR.b||GR.e.dataset.s=="sec"&&!!$("gsb")!==gOn())grAdim("sec",om);else if(om)grEr(om)}else if(!window.girVar()&&$("menu").style.display!="none")showMenu();else if(om)toast(om);return true}
 if(document.body.classList.contains("ing")&&!GR.e&&!wait){clearTimeout(ACT);ACT=setTimeout(acChk,3000);return true}/* maç sürerken pencere açılmaz, bitince bakılır */
 const u=s.user,G=SB.gHas(u),need=!G&&SB.gMode()&&(!SB.isGuestEmail(u.email)||!SB.guestOwn(u))?"bag":G&&!(await nkHas(u))?"ad":"",cur=$("gacv");
 if(G&&SB.guestOwn(u))SB.guestForget();
 if(G&&window.__gbTry!==u.id){window.__gbTry=u.id;SB.googleBonus().then(r=>{if(r&&r.granted)gBonusShow(r.added||100)}).catch(__ce)}
 if(!need){if(cur)gOff();acDone(true);if(om)toast(om);if(G)gPhoto(u);girTamam();return true}
 if(!cur||cur.dataset.k!==need||om){if(need=="bag")gLinkOv(om);else gNickOv(u)}
 return wait?new Promise(r=>ACW.push(r)):false}
window.acChk=acChk;
function sonOnay(){return new Promise(r=>{const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>Son Onay</b><p>Hesabın, kupaların, altının ve tüm ilerlemen kalıcı olarak silinecek. Bu işlem geri alınamaz. Emin misin?</p><div class="tbn"><button class="sk" type="button">Vazgeç</button><button class="go" type="button">Evet, Sil</button></div></div>`;document.body.appendChild(e);const k=v=>{e.remove();r(v)};e.querySelector(".sk").onclick=()=>k(false);e.querySelector(".go").onclick=()=>k(true)})}
const GBB=()=>`<div class="gbr"><i class="gbc">${GC(24)}</i><span><b>100 altın hediye</b><small>Google'a bağlayınca hesabına eklenir</small></span></div>`;
const GBN=()=>`<span class="gbn">${GC(15)}<b>+100</b></span>`;
function gBonusShow(n){if(document.body.matches(".egm,.tutm")||!($("menu").classList.contains("mm")&&$("menu").style.display=="flex"))return setTimeout(()=>gBonusShow(n),2500);try{NTF({ic:"ok",t:"+"+n+" altın kazandın",s:"Google hesabın için hediye hesabına eklendi",snd:"ok"});walLoad(true)}catch(e){__ce(e)}}
async function gstChk(why){const SB=gSB();if(!SB)return false;let s=null;try{s=await SB.session()}catch(e){__ce(e)}const u=s&&s.user;if(!u||!SB.isGuestEmail(u.email)||SB.gHas(u))return false;gstOv(why);return true}
function gstOv(why){document.querySelectorAll(".cfm.gst").forEach(x=>x.remove());const e=document.createElement("div");e.className="cfm gst";e.innerHTML=`<div class="cfb"><b>Google Hesabı Gerekli</b><p>${esc(why)} Hesabını Google'a bağla, ilerlemen korunsun.</p>${GBB()}${gBtn("gwb","Google'a Bağla")}<div class="tbn"><button class="sk" type="button">Kapat</button></div></div>`;
 document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector("#gwb").onclick=async()=>{sfx("tikla");e.remove();await gLinkVol();api.account()}}
function gOutWarn(){const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>Misafir Hesabından Çık</b><p>Çıkış yaparsan bu misafir hesabına bir daha giremezsin. Hesabını Google'a bağlarsan her cihazdan girebilirsin.</p>${gBtn("gwb","Google'a Bağla")}<div class="tbn"><button class="sk" type="button">Vazgeç</button><button class="go" type="button">Çıkış Yap</button></div></div>`;
 document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector(".go").onclick=()=>cikYap(e);e.querySelector("#gwb").onclick=async()=>{sfx("tikla");e.remove();await gLinkVol();api.account()}}
// çıkıştan önce kaydedilmemiş ilerleme sunucuya yazılır (en çok 3 sn)
async function cikYap(e){const b=e.querySelector(".go");if(b.disabled)return;sfx("tikla");e.querySelectorAll("button").forEach(x=>x.disabled=true);b.textContent="Çıkış Yapılıyor";try{clearTimeout(FAT);FAB=0;await Promise.race([faSync(),new Promise(r=>setTimeout(r,3000))])}catch(x){__ce(x)}e.remove();api.logout()}
function cikSor(n){const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>Hesaptan Çıkış Yap</b><p>${n?`Misafir hesabına yalnızca bu cihazdan dönebilirsin. Giriş ekranında "${esc(n)} ile Devam Et" düğmesine dokunman yeterli.`:"Bu cihazdaki oturumun kapanır. İlerlemen hesabında kalır, yeniden giriş yaparak devam edebilirsin."}</p><div class="tbn"><button class="sk" type="button">Vazgeç</button><button class="go" type="button">Çıkış Yap</button></div></div>`;
 document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector(".go").onclick=()=>cikYap(e)}
async function gAsk(n){n=n||0;const m=$("menu");if(document.body.matches(".egm,.tutm")||!m||!m.classList.contains("mm")||document.body.classList.contains("ing")||$("gask")||!gOn()||gOld())return;
 const busy=()=>{if(!document.querySelector(".cfm,#gacv,#bk")&&!avAsk.p)return false;if(n<4)setTimeout(()=>gAsk(n+1),3500);return true};if(busy())return;
 const SB=gSB();let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s||!s.user||!SB.isGuestEmail(s.user.email)||SB.gHas(s.user))return;
 const k="fa_gask_"+s.user.id;let t=0;try{t=+localStorage.getItem(k)||0}catch(e){__ce(e)}if(Date.now()-t<3*864e5||!m.classList.contains("mm")||$("gask")||busy())return;
 try{localStorage.setItem(k,String(Date.now()))}catch(e){__ce(e)}
 const e=document.createElement("div");e.id="gask";e.innerHTML=`<span class="gai">${GLOGO}</span><span class="gat"><b>Hesabını Google'a bağla</b><small>${GBN()} 100 altın kazan, ilerlemen korunur.</small></span><button class="gab" type="button">Bağla</button><button class="gax" type="button" aria-label="Kapat"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>`;
 m.appendChild(e);const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),260)};
 e.querySelector(".gax").onclick=()=>{sfx("tikla");cl()};e.querySelector(".gab").onclick=()=>{sfx("tikla");cl();gLinkVol()};setTimeout(()=>{if(e.isConnected)cl()},12000)}
window.gAsk=gAsk;
if(window.__girB)setTimeout(()=>{if(!window.girVar())girAc();else showMenu()},0);
async function open(){
 shell(GOADM?"Yönetim Paneli":"Online Oyna","Bağlanıyor…","");
 try{API.room=await FA_SRV.use("room");API.db=await FA_SRV.use("db");API.user=await FA_SRV.use("user")}catch(e){__ce(e)}
 if(!API.room||!API.db||!API.user){const eksik=[["oda",API.room],["veritabanı",API.db],["kimlik",API.user]].filter(x=>!x[1]).map(x=>x[0]).join(", ");__ce(new Error("online eksik: "+eksik));return unavailable(netErr(null)?NETMSG:"Online mod şu an kullanılamıyor. Lütfen biraz sonra tekrar dene.")}
 if(window.FA_SRV.__supa){const t=++LTK;const okl=await((await window.FA_SRV.__supa.session().catch(()=>null))?true:needLogin());if(!okl||t!==LTK)return}
 try{ME.id=await API.user.id();const v=await API.user.me();ME.name=(v&&v.name)||"";ME.admin=!!(v&&v.isOwner);try{localStorage.setItem("fa_adm",ME.admin?"1":"");localStorage.setItem("fa_bkok",ME.admin?"1":"")}catch(e){__ce(e)}}catch(e){__ce(e)}try{localStorage.setItem("fa_adm",ME.admin?"1":"")}catch(e){__ce(e)}repFlush();
 if(!ME.id)return unavailable("Online oyun için giriş yapman gerekir.");
 gate()}
async function gate(){
 let pd=null,ad=null;
 try{pd=await API.db.doc("players/"+ME.id).get();ad=await API.db.doc("approved/"+ME.id).get()}catch(e){__ce(e);return unavailable(netErr(e)?NETMSG:"Veriler şu an alınamıyor. Lütfen biraz sonra tekrar dene.")}
 if(!pd.exists)return register();
 ME.nick=pd.data().nick;try{localStorage.setItem("fa_nick",ME.nick)}catch(e){__ce(e)}
 const a=ad.exists?ad.data():null;
 if(a&&a.ok===false)return blocked();
 if(a&&a.ok===true||ME.admin){if(ME.admin&&!(a&&a.ok===true)){try{await API.db.doc("approved/"+ME.id).set({ok:true,nick:ME.nick,ts:Date.now()})}catch(e){__ce(e)}}return home()}
 home()}
function register(msg){
 const pre=(ME.nick||ME.name||"").split(" ")[0].slice(0,14);
 const b=shell("Giriş","Kullanıcı adını seç",`<input class="in" id="nk" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)" value="${esc(pre)}"><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Kaydol / Giriş Yap","","main")}${btn("‹","Geri")}`);
 wire(b,[async()=>{const v=$("nk").value.trim();if(nkMsg(v))return $("er").textContent=nkMsg(v);if(window.nkBad(v))return $("er").textContent="Bu kullanıcı adı alınamaz.";
  try{await API.db.doc("players/"+ME.id).set({nick:v,ts:Date.now()});ME.nick=v;try{localStorage.setItem("fa_nick",v)}catch(e){__ce(e)}gate()}catch(e){$("er").textContent="Kayıt yapılamadı: "+(e&&e.message||e)}},back])}
const VER=(document.title.match(/v(\d+\.\d+)/)||[])[1]||"";
function blocked(){const b=shell("Erişim Kapalı","",`${bosD(BOI.kilit,"Erişim Kapalı","Hesabın online oyundan engellenmiş.")}${btn("‹","Geri")}`);wire(b,[back])}
// oyun modu sahnesi: ana menü sahnesinden kesit (--anz), kaleler haritadaki yerinde durur. m: 3 üç kişilik, 4 takım savaşı, 0 geniş sahne (Odaya Katıl)
const mdS=m=>{const kl=(k,x,y,w)=>`<img alt="" src="data:image/webp;base64,${IM3[k][0].split(",").pop()}" style="left:${x}%;top:${y}%;width:${w}%">`;return`<span class="oz${m?"":" gn"}"><span class="oza"><i class="zr"${m==4?` style="background-image:url(${ANZ.t})"`:""}></i>${m==4?kl("b",24.4,57.6,10)+kl("b",38,60.6,12.6)+kl("r",75.4,57.4,10)+kl("r",61.6,60.6,12.6)+`<svg viewBox="-34 -34 68 68" style="width:19%">${GCD}${GCI.kilic}</svg>`:ANK.map(([k,x,y,w])=>kl(k,x*100,y*100,m?w*1.28:w)).join("")}</span><i class="gl"></i></span>`};
function home(){if(GOADM){GOADM=false;if(ME.admin)return adminHub()}if(GOCREATE){GOCREATE=false;return createScreen()}if(RES){const r=RES;RES=null;return joinRoom(r.c,r.pw,1)}
 const b=shell("Online Oyna","",""),m=b.parentNode;m.classList.add("wd");
 const I=p=>`<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`,fr=!!SBX(),
  kart=(a,m,t,d)=>`<button class="oc" data-a="${a}">${mdS(m)}<span class="oy"><span><b>${t}</b><small>${d}</small></span><i>Eşleş</i></span></button>`;
 b.outerHTML=`<div class="mb onl"><div class="wt"><b>Online</b><small>${esc(ME.nick)}</small></div>
<div class="hero">${kart("q3",3,"3 Kişilik","Herkes tek başına")}${kart("q4",4,"Takım Savaşı","2 takım, 4 oyuncu")}</div>
<div class="ol2"><span>Arkadaşlarınla oyna</span></div>
<div class="tiles${fr?"":" t2"}"><button class="ot2" data-a="mk"><span class="tic">${I('<path d="M12 5v14M5 12h14"/>')}</span><span><b>Oda Kur</b><small>Kod oluştur, arkadaşını çağır</small></span></button><button class="ot2" data-a="jn"><span class="tic">${I('<path d="M14 3h5a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1h-5M10 8l4 4-4 4M14 12H3"/>')}</span><span><b>Odaya Katıl</b><small>Oda kodunu yaz</small></span></button>${fr?`<button class="ot2" data-a="fr"><span class="tic">${I('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M17 14c2.8 0 5 2.2 5 5"/>')}</span><span><b>Arkadaşlarım</b><small>Çevrimiçi arkadaşını davet et</small></span></button>`:""}</div>${btn("‹","Geri")}</div>`;
 m.querySelector(".onl>.mi").dataset.a="bk";
 const go=(a,f)=>{const e=m.querySelector('[data-a="'+a+'"]');if(e)e.onclick=()=>{sfx("tikla");f()}};
 go("bk",back);go("q3",()=>quickMatch(false));go("q4",()=>quickMatch(true));go("mk",()=>createScreen());go("jn",joinScreen);go("fr",()=>friendsScreen("play"));
 if(fr){frLoad().then(l=>{const sm=m.querySelector('[data-a="fr"] small');const n=l.filter(f=>f.rel=="friend"&&frOn(f)).length;const iq=l.filter(f=>f.rel=="in").length;if(sm)sm.textContent=(n?n+" arkadaşın çevrimiçi":"Çevrimiçi arkadaşını davet et")+(iq?" · "+iq+" yeni istek":"")})}}
// ---------- host ----------
function createScreen(...a){gstChk("Özel oda kurmak için Google hesabı gerekir.").then(b=>{if(!b)createScreen0(...a)})}
function createScreen0(msg){
 let mode=3;const ck=RIC('<path d="m5 12 5 5 9-10"/>'),md=(m,t,d)=>`<button class="oc${m==3?" on":""}" data-m="${m}">${mdS(m)}<i class="rck">${ck}</i><span class="oy"><span><b>${t}</b><small>${d}</small></span></span></button>`;
 const b=rshell("Oda Kur","Arkadaşlarınla özel oda aç",`<div class="onl"><div class="hero" id="md">${md(3,"3 Kişilik","Herkes tek başına")}${md(4,"Takım Savaşı","2 takım, 4 oyuncu")}</div></div><div class="rpl"><div class="rl2">Oda Şifresi<em>İsteğe bağlı</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifresiz oda"></label>${btn("▶","Odayı Aç","","main")}</div></div><div class="err" id="er">${esc(msg||"")}</div>${btn("‹","Geri")}`);
 b.querySelectorAll("#md button").forEach(x=>x.onclick=()=>{sfx("tikla");mode=+x.dataset.m;b.querySelectorAll("#md button").forEach(y=>y.classList.toggle("on",y===x))});
 wire(b,[()=>{H4N=+((location.search.match(/dev22=(\d)/)||[])[1]||3);hostRoom(mode,$("pw").value.trim())},home])}
let QM4=false,QN=3,QT=0,QC=0,QS={n:1,at:0};
let H4N=3,QDF=1,QOK=0,QBJ=0;
// Sırayı sunucu tutar (es_ara): bekleyenleri, sürelerini ve kurulan odayı o söyler. QG: arama sayacı (iptal edilen aramanın geç gelen yanıtı sırayı yeniden başlatmasın).
let QG=0;const qGiz=()=>document.hidden&&matchMedia("(pointer:coarse)").matches,qBye=son=>{try{API.room&&API.room.araCik(son)}catch(e){__ce(e)}};
// sayfası kapanan haber verir: sıradayken sıradan, oyun başlamamış odada odadan çıkar (başlamış maçta verilmez, 9 sn içinde dönerse kaldığı yerden sürer)
window.addEventListener("pagehide",()=>{if(QT)qBye(1);else if(room&&OL.on&&(OL.g?!OL.st:H&&!H.started))try{room.emit("m",{t:OL.g?"bye":"hbye",s:++seq}).catch(()=>{});room.cik(1)}catch(e){__ce(e)}});
document.addEventListener("visibilitychange",()=>{if(!QT)return;if(qGiz())qBye(1);else if(!document.hidden)QTK&&QTK()});
let QTK=null,CKB=null,JG=0;/* CKB: süren çıkış isteği; aynı odaya hemen dönülürse önce o biter, yoksa geç kalan çıkış yeni girişi siler *//* JG: odaya bağlanma sayacı, vazgeçilen bağlantı sonradan odayı açmasın */
function qStop(){QG++;JG++;QTK=null;if(QT)qBye();clearInterval(QT);QT=0;clearInterval(QC);QC=0}
async function quickMatch(m4){
 QM4=!!m4;QN=QM4?4:3;qStop();QDF=1;QOK=0;QBJ=0;const bas=Date.now(),g=QG;
 QS={n:1,at:bas,L:[{by:ME.id,nick:ME.nick}]};
 let ln="",mesgul=0;const draw=()=>{const L=(QS.L||[]).slice(0,QN),n=L.length,key=L.map(x=>x.by).join("|");if(key===ln)return;ln=key;const S=[{n:"Sen",n0:ME.nick,me:1}].concat(L.filter(x=>x.by!==ME.id).map(x=>({n:x.nick,u:x.by})));while(S.length<QN)S.push(null);S.length=QN;
  const b=shell("Eşleşme Aranıyor",QM4?"Takım Savaşı":"3 Kişilik",`<div class="esl${n>1&&n<QN?" iki":""}">${snR(S,"Aranıyor",QM4?o=>o.me?snRk(0):"#6b52b8":0)}<div class="esl-p"><div class="qcd" id="qcd"></div><div id="qok"></div><div id="qdf"></div><div id="qbo"></div></div></div>${btn("‹","Aramayı İptal Et")}`);wire(b,[()=>{qStop();home()}]);snLk(S);cd()};
 const sec=(t,L,k)=>`<div class="sr"><span>${t}</span><div class="seg">${L.map((x,i)=>`<button data-${k}="${i}">${x}</button>`).join("")}</div></div>`;
 const cd=()=>{const el=$("qcd");if(!el)return;const n=QS.n,due=n>=2&&n<QN,r=due?Math.max(0,Math.min(20,Math.ceil((20000-(Date.now()-QS.at))/1000))):0,k=n>=QN?"f":n<2?"s":(r>0?"c":"x")+n;
  if(el.dataset.k!==k){el.dataset.k=k;el.innerHTML=k=="f"?"<b>Oyuncular bulundu</b><small>Oyun başlıyor</small>":k=="s"?`<b>Rakip aranıyor</b><small>${QN} oyuncu tamamlanınca oyun hemen başlar</small>`:r>0?`<div class="qn"></div><small>${n+1}. oyuncu aranıyor</small><div class="qbar"><i></i></div>`:`<b>${n+1}. oyuncu bulunamadı</b><small>Beklemeye devam edebilir ya da botla başlayabilirsiniz</small>`}
  if(r>0){const q=el.querySelector(".qn");if(q.textContent!==String(r)){q.textContent=r;el.querySelector(".qbar i").style.transform=`scaleX(${r/20})`}}
  // hızlı başlama onayı: onaylayanın sancağında tik görünür
  (QS.L||[]).forEach(x=>document.querySelectorAll(".san-r .san").forEach(e=>{if(e.dataset.b===(x.by===ME.id?"ben":x.by))e.classList.toggle("onay",!!(due&&x.ok))}));
  const qo=$("qok"),ky=due?QOK+"|"+n:"";if(qo.dataset.k!==ky){qo.dataset.k=ky;qo.innerHTML=!due?"":`<span><b>${n} kişi + ${QN-n} bot ile başlansın mı?</b><small>${QOK?"Onayladın, diğer oyuncu bekleniyor":(n==2?"İkiniz de":"Hepiniz")+" onaylayınca oyun hemen başlar"}</small></span>${QOK?'<i class="rsp"></i>':'<button class="hzb">Hızlı Başla</button>'}`;const bb=qo.querySelector(".hzb");if(bb)bb.onclick=()=>{sfx("tikla");QOK=1;(QS.L||[]).forEach(x=>{if(x.by===ME.id)x.ok=1});tick();cd()}}
  const qd=$("qdf");if(n==2&&!QM4){if(!qd.firstChild){qd.innerHTML=sec("Bot zorluğu",["Kolay","Orta","Zor"],"i")+sec("Bot joker kullansın",["Hayır","Evet"],"j");qd.querySelectorAll("button").forEach(x=>x.onclick=()=>{sfx("tikla");if(x.dataset.j!=null)QBJ=+x.dataset.j;else QDF=+x.dataset.i;cd()})}qd.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x.dataset.j!=null?+x.dataset.j===QBJ:+x.dataset.i===QDF))}else if(qd.firstChild)qd.innerHTML="";
  const bo=$("qbo");if(n==1&&Date.now()-bas>=30000){if(!bo.firstChild){bo.innerHTML='<span><b>Rakip çıkmadı</b><small>Botlarla oynanan maçta kupa verilmez</small></span><button class="hzb">Botlarla Oyna</button>';bo.querySelector("button").onclick=()=>{sfx("tikla");qStop();const t4=QM4;macKap(()=>{$("menu").style.display="none";if(t4)M4REQ=true;start()})}}}else if(n>1)bo.innerHTML=""};
 // yanıt gelmeden yeni soru gitmez; onay bu sırada verildiyse hemen ardından bir kez daha sorulur
 const tick=async()=>{if(g!==QG||qGiz())return;if(mesgul)return void(mesgul=2);mesgul=1;let y=null;try{y=await API.room.ara(QM4?4:3,QOK)}catch(e){__ce(e);hataN++}
  const yine=mesgul===2;mesgul=0;if(g!==QG){/* arama iptal edildi: yolda kalan istek bizi yeniden sıraya yazmış olabilir */if(y&&y.kod)y.cik();else if(!QT&&!room)qBye();return}
  if(!y){if(hataN==4&&QS.n==1&&!$("qcd"))unavailable("Eşleşme sırasına bağlanılamadı.");return}hataN=0;
  if(y.kod){clearInterval(QT);QT=0;clearInterval(QC);QC=0;QTK=null;QG++;JG++;return eslOda(y)}
  if(Array.isArray(y.bekle)){const L=y.bekle.map(x=>({by:String(x.u||""),nick:String(x.ad||"Oyuncu").slice(0,14),ok:x.ok?1:0,y:Math.max(0,+x.y||0)}));if(!L.some(x=>x.by===ME.id))L.unshift({by:ME.id,nick:ME.nick,ok:QOK,y:0});
   if(L.length<2)QOK=0;const T=L.map(x=>x.y).sort((a,b)=>b-a);/* süre ikinci oyuncunun geldiği andan başlar */QS={L,n:L.length,at:Date.now()-(T[1]||0)};draw();cd()}
  if(yine)tick()};let hataN=0;
 draw();QT=setInterval(tick,1500);QC=setInterval(cd,250);QTK=tick;tick()}
// eşleşen oyuncuların odası: ilk sıradaki oda sahibidir
function eslOda(r){const m=r.hal.mod;if(r.ev()){hostRoom(m,"",true,r);if(m==4){H.need=r.hal.uye.length-1;H.qord=r.hal.uye.slice(1).map(x=>x.u)}else if(m==2){H.df=QDF;H.bj=QBJ}return}OL.auto=true;joinRoom("","",0,r)}
const TMC=["#3b82f6","#ef4444"];
const tmCnt=t=>(H.hT===t?1:0)+RS().filter(x=>H.slots[x]&&H.slots[x].nick&&H.slots[x].tm===t).length;
// ===== OYUNCU SANCAKLARI (v6.28): eşleşme, oda ve bekleme ekranları =====
// o: {n: ad, u: kimlik, me, bot, t: alt yazı}; null: beklenen yer (w yazısı). Kumaş maç geçişlerindekiyle aynıdır (.gc-k).
const snRk=i=>cv(CL[(window.PMN||[0,1,2])[i%3]]).trim(),snBt='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V5M9.500 13h.01M14.500 13h.01M9.500 16.200h5M3 12.500v3M21 12.500v3"/></svg>',
 snAv=o=>o.bot?snBt:o.me?avMe(96,o.n0||o.n):avH(LOOK[o.u]||null,96,o.n),
 snKy=o=>o?o.me?"ben":o.u||o.n:"",
 snMd=o=>`<span class="gc-m"><i class="sq-a${o.bot?" bos":""}"${o.u&&!o.me?` data-snu="${esc(o.u)}" data-n="${esc(o.n)}"`:""}>${snAv(o)}</i></span>`,
 snAd=n=>`<b${[...String(n)].length>9?' class="uz"':""}>${esc(n)}</b>`,
 snBk=w=>`<span class="san-b"><i></i><u>?</u></span><b class="bk">${w}</b>`;
// ekrandaki sancaklar: yalnızca yeni gelenin sancağı iner
const snEs=()=>{const e=document.querySelector(".san-r");return e?(e.dataset.k||"").split("|"):null};
function snR(L,w,c){const es=snEs();let j=0;const rk=o=>snRk(o.me?0:++j);return`<div class="san-r n${L.length}" data-k="${esc(L.map(snKy).join("|"))}">${L.map((o,i)=>`<div class="san${o?"":" bos"}${!es||o&&!es.includes(snKy(o))?" yeni":""}"${o?` data-b="${esc(snKy(o))}"`:""} style="--i:${i}${o?";--c:"+(c?c(o,i):rk(o)):""}"><div class="gc-k"></div><div class="san-i">${o?snMd(o)+snAd(o.n)+(o.t?`<small>${o.t}</small>`:""):snBk(w)}</div></div>`).join("")}</div>`}
// başka oyuncuların profil resimleri sonradan gelir
function snLk(L){const q=L.filter(o=>o&&o.u&&!o.me&&!LOOK[o.u]).map(o=>o.u);if(q.length)looksLoad(q).then(()=>document.querySelectorAll("[data-snu]").forEach(e=>{const l=LOOK[e.dataset.snu];if(l)e.innerHTML=avH(l,96,e.dataset.n)})).catch(()=>{})}
// takım savaşı: iki büyük sancak, dokunulan takım seçilir. P: [ad, takım, ben mi, kimlik]
function tmHtml(P,mine,bots){const es=snEs(),o=x=>({n:x[2]?"Sen":x[0],n0:x[0],me:x[2],u:x[3]}),S=[0,1].map(t=>P.filter(x=>x[1]===t).map(o)),k=x=>snKy(x);window.setTimeout(()=>snLk([].concat(...S)),0);return`<div class="san-r tk" data-k="${esc([].concat(...S).map(k).join("|"))}">${S.map((L,t)=>`<div class="san tmc${mine===t?" me":""}${es?"":" yeni"}" data-t="${t}" role="button" style="--i:${t};--c:${window.PMN&&mine!=null?cv(CL[window.PMN[mine===t?0:1]]):TMP?cv(CL[TMP[t]]):TMC[t]}"><div class="gc-k"></div><div class="san-i"><h5>Takım ${t+1}</h5><div class="san-2">${[0,1].map(i=>`<span class="san-p${L[i]&&es&&!es.includes(k(L[i]))?" gir":""}">${L[i]?snMd(L[i])+snAd(L[i].n):snBk(bots?"Bot":"Boş")}</span>`).join("")}</div><em>${mine===t?"Senin takımın":L.length<2?"Bu takıma geç":"Dolu"}</em></div></div>`).join("")}</div>`}
// oda sahibinin gördüğü sıra: önce kendisi, sonra yerler
const snH=()=>{const L=[{n:"Sen",n0:ME.nick,me:1,t:H.auto?"":"Oda sahibi"}].concat(RS().slice(0,H.need).map(s=>H.slots[s]&&H.slots[s].nick?{n:H.slots[s].nick,u:H.slots[s].by}:null));if(H.mode==2)L.push({n:"Bot",bot:1});window.setTimeout(()=>snLk(L),0);return L};
let LBU=[];
function tmOvl(msg,sub,yes,no,fy,fn){if(!document.getElementById("tmocss")){const c=document.createElement("style");c.id="tmocss";c.textContent=".tmo{position:fixed;inset:0;z-index:9000;background:#000b;display:flex;align-items:center;justify-content:center;padding:18px;pointer-events:auto;animation:tmoi .25s ease-out}.tmo .tmk{width:min(360px,100%);box-sizing:border-box;padding:22px 20px 18px;border-radius:22px;text-align:center;color:#fff;background:linear-gradient(160deg,#17517f,#0b2a47 70%);border:1px solid #ffffff2e;box-shadow:0 18px 50px #000a,inset 0 1px 0 #ffffff22;display:flex;flex-direction:column;align-items:center;gap:8px;animation:tmop .35s cubic-bezier(.2,1.2,.3,1)}.tmo .tmg{width:54px;height:54px;border-radius:50%;background:#ffffff14;border:1px solid #ffffff33;display:flex;align-items:center;justify-content:center;margin-bottom:2px}.tmo .tmg svg{width:30px;height:30px;fill:none;stroke:#ffd45a;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.tmo b{font-size:18px;line-height:1.25}.tmo p{margin:0;font-size:13.5px;opacity:.8;line-height:1.4}.tmo button{width:100%;justify-content:center;margin:0}.tmo .tmb{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:8px}@keyframes tmoi{from{opacity:0}to{opacity:1}}@keyframes tmop{from{opacity:0;transform:translateY(14px) scale(.94)}to{opacity:1;transform:none}}";document.head.appendChild(c)}
 const e=document.createElement("div");e.className="tmo";e.innerHTML='<div class="tmk"><div class="tmg"><svg viewBox="0 0 24 24"><rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V5M9.5 13h.01M14.5 13h.01M9 16.5h6M3 13v3M21 13v3"/><circle cx="12" cy="4" r="1"/></svg></div><b>'+esc(msg)+'</b><p>'+esc(sub)+'</p><div class="tmb"><button class="mi main" id="tmy">'+esc(yes)+'</button><button class="mi" id="tmn">'+esc(no)+'</button></div></div>';document.body.appendChild(e);e.querySelector("#tmy").onclick=()=>{sfx("tikla");e.remove();fy()};e.querySelector("#tmn").onclick=()=>{sfx("tikla");e.remove();fn&&fn()};return e}
function triBotAsk(now){if(!H||H.started||H.mode!=3||document.getElementById("tmbq"))return;const n=1+RS().filter(x=>H.slots[x]&&H.slots[x].nick).length;if(n!=2){if(!now&&n<3)H.botT=window.setTimeout(triBotAsk,60000);return}tmOvl("Boş yer botla doldurulsun mu?","2 oyuncu hazır, kalan 1 yer bot ile doldurulur.","Botla Başla","Oyuncu Beklemeye Devam Et",()=>startHost(true),()=>{H&&(H.botT=window.setTimeout(triBotAsk,60000))}).id="tmbq"}
function tmBotAsk(){if(!H||H.started||!M4ON||document.getElementById("tmbq"))return;const n=1+RS().filter(x=>H.slots[x]&&H.slots[x].nick).length;if(n<2||n>=4)return;tmOvl("Takım botlarla tamamlansın mı?",n+" oyuncu hazır, kalan "+(4-n)+" yer bot ile doldurulur.","Botlarla Başla","Oyuncu Beklemeye Devam Et",()=>startHost(true),()=>{H&&(H.botT=window.setTimeout(tmBotAsk,60000))}).id="tmbq"}
// eşleşme odası: sahibi maç açılana dek 1,5 sn'de bir "la" gönderir; konuk 6 sn hiç ses duymazsa (interneti kesildi, oyunu kapandı) sıraya döner.
// Konuk süreyi değil kendi tiklerini sayar: arka plandan dönen telefon yanlışlıkla ayrılmasın.
function odaBen(h,r){let n=0;const t=setInterval(()=>{if(H!==h||room!==r||h.started&&++n>12)return clearInterval(t);r.emit("m",{t:"la"}).catch(()=>{})},1500)}
let LAN=0;function odaDinle(hp){LAN=0;const t=setInterval(()=>{if(!OL.auto||OL.st||hostPeer!==hp)return clearInterval(t);if(++LAN>4){clearInterval(t);hostGone()}},1500)}
async function hostRoom(mode,pw,auto,r0){
 sessSet(null);if(r0)room=r0;else{const j=++JG;let r1=null;try{r1=await API.room.ac(mode,pw)}catch(e){__ce(e)}if(j!==JG){if(r1&&r1.kod)r1.cik();return}if(!r1||!r1.kod)return createScreen("Oda açılamadı. Biraz sonra yeniden dene.");room=r1}
 OL.on=true;OL.g=false;OL.rem=[null,null,null];M4ON=mode==4;H={code:room.kod,mode,pw,need:mode==4?(H4N||3):mode==2?1:2,slots:{1:null,2:null,3:null},started:false,auto:!!auto,hT:0};
 if(M4ON&&!auto)H.botT=window.setTimeout(tmBotAsk,60000);if(mode==3&&!auto)H.botT=window.setTimeout(triBotAsk,60000);
 hostDinle();
 if(auto)odaBen(H,room);hostLobby();if(PENDINV.length&&!auto){const l=PENDINV;PENDINV=[];l.forEach(f=>sendInv(f))}}
// oda sahibi: üyelerin iletileri, bağlantısı kopanlar ve sunucudaki oda bilgisi
function hostDinle(){const r=room;subs.forEach(u=>{try{u()}catch(e){__ce(e)}});subs=[r.on("m",hostMsg),r.onPeers(ch=>ch.left.forEach(p=>peerLeft(p.peer))),r.onHal(x=>{if(room!==r||!H)return;
  if(x.hata||!r.ev())return H.started?rejoin(H.code,H.pw):hostGone();
  RS().forEach(s=>{const q=H.slots[s],u=q&&r.uye(q.peer);if(q&&(!u||u.d!=="var"))peerLeft(q.peer,u&&u.t)})})]}
function hostLobby(){
 if(!H)return;
 if(M4ON&&!H.auto){const P=[[ME.nick,H.hT,1]].concat(RS().filter(x=>H.slots[x]&&H.slots[x].nick).map(x=>[H.slots[x].nick,H.slots[x].tm,0,H.slots[x].by])),n=P.length;
  const b=rshell("Oda Hazır","Takım Savaşı",`<div class="rg"><div>${rCode(H.code,H.pw,"Kodu arkadaşlarına söyle")}</div><div>${tmHtml(P,H.hT,false)}<div class="rrow">${btn("▶","Oyunu Başlat",n>=2?(n<4?"Boş yerlere bot gelir":""):"En az 2 oyuncu gerekli","main")}${SBX()?btn("👥","Davet Et","","rsm"):""}</div></div></div>${btn("‹","Odayı Kapat")}`);
  const st=b.querySelector("button.mi.main");if(n<2){st.disabled=true;st.style.opacity=.5}
  b.querySelectorAll(".tmc").forEach(c=>c.onclick=()=>{const t=+c.dataset.t;if(H.hT===t||tmCnt(t)>=2){sfx("no");return}sfx("tikla");H.hT=t;hostLobby()});
  wire(b,SBX()?[()=>startHost(false),()=>friendsScreen("lobby"),back]:[()=>startHost(false),back]);lobbySend();return}
 const n=RS().filter(s=>H.slots[s]&&H.slots[s].nick).length;
 if(H.auto){
  const b=rshell("Oyuncular Bağlanıyor","",`${snR(snH(),"Bağlanıyor")}<div class="rwt"><i class="rsp"></i><span>Oyun kendiliğinden başlayacak</span></div>${btn("‹","Ayrıl")}`);
  const h=H;wire(b,[back]);if(n>=H.need&&!H.started&&!H.autoT)H.autoT=window.setTimeout(()=>{if(H===h)startHost(true)},1500);
  if(!H.fbT)H.fbT=window.setTimeout(()=>{if(H===h&&!H.started)qGeri()},20000);
  lobbySend();return}
 const b=rshell("Oda Hazır",H.mode==3?"3 Kişilik":"2 oyuncu + bot",`<div class="rg"><div>${rCode(H.code,H.pw,"Kodu arkadaşlarına söyle")}</div><div>${snR(snH(),"Bekleniyor")}${H.mode==2?`<div class="sr"><span>Bot zorluğu</span><div class="seg" id="odf">${["Kolay","Orta","Zor"].map((n,i)=>`<button data-i="${i}" class="${i==(H.df==null?1:H.df)?"on":""}">${n}</button>`).join("")}</div></div><div class="sr"><span>Bot joker kullansın</span><div class="seg" id="obj">${["Hayır","Evet"].map((n,i)=>`<button data-j="${i}" class="${i==(H.bj||0)?"on":""}">${n}</button>`).join("")}</div></div>`:""}<div class="rrow">${btn("▶","Oyunu Başlat",n>=H.need?"":(H.mode==3&&n>=1?"Boş yer bot ile doldurulur":"Oyuncular bekleniyor"),"main")}${SBX()?btn("👥","Davet Et","","rsm"):""}</div></div></div>${btn("‹","Odayı Kapat")}`);
 const st=b.querySelector("button.mi.main");if(n<(H.mode==3?1:H.need)){st.disabled=true;st.style.opacity=.5}
 document.querySelectorAll("#odf button").forEach(x=>x.onclick=()=>{H.df=+x.dataset.i;sfx("tikla");document.querySelectorAll("#odf button").forEach(y=>y.classList.toggle("on",y===x))});document.querySelectorAll("#obj button").forEach(x=>x.onclick=()=>{H.bj=+x.dataset.j;sfx("tikla");document.querySelectorAll("#obj button").forEach(y=>y.classList.toggle("on",y===x))});
 wire(b,SBX()?[startHost,()=>friendsScreen("lobby"),back]:[startHost,back]);if(H.auto&&n>=H.need&&!H.started&&!H.autoT)H.autoT=window.setTimeout(startHost,2500);
 lobbySend()}
// eşleşen oyunculardan biri oyun başlamadan ayrıldı ya da bağlanamadı: oda kapanır, kalanlar yeniden sıraya girer
function qGeri(){leave();shell("Eşleşme Aranıyor","Yeniden aranıyor","");window.setTimeout(()=>{if(ME.id&&!OL.on&&$("menu").style.display=="flex"&&!$("menu").classList.contains("mm"))quickMatch(QM4)},400)}
// Online maçı yarıda bırakan ya da sayfası kapanan oyuncu "Oturuma Devam Et" ile döner. Konuğun oturumu odaya girerken yazılır; oda sahibininki burada, odada başka oyuncu varken tutulur.
function hostSess(){if(!H||OL.g)return;if(H.started&&H.code&&ph!="over"&&!RV&&RS().some(s=>OL.rem[s])){SESS={c:H.code,pw:H.pw||"",t:Date.now()};sessSet(SESS);sessTut()}else sessSet(null)}
const sessTut=()=>{if(!window.__sk)window.__sk=setInterval(()=>{if(OL.on&&SESS&&sessGet())sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()})},20000)};
function startHost(ok4){if(!H||H.started)return;const n=RS().filter(s=>H.slots[s]&&H.slots[s].nick).length;
 if(M4ON){if(n<1)return;if(n<3&&!ok4)return tmBotAsk();clearTimeout(H.botT);document.querySelectorAll("#tmbq").forEach(e=>e.remove());
  const A=RS().filter(x=>H.slots[x]&&H.slots[x].nick&&H.slots[x].tm===H.hT),B=RS().filter(x=>H.slots[x]&&H.slots[x].nick&&H.slots[x].tm!==H.hT),NS={1:null,2:null,3:null},NR=[null,null,null,null],mv=(o,t)=>{NS[t]=H.slots[o];NR[t]=OL.rem[o]};
  if(A[0]!=null)mv(A[0],2);if(B[0]!=null)mv(B[0],1);if(B[1]!=null)mv(B[1],3);
  H.slots=NS;OL.rem=NR;OL.rem.length=4;}
 else if(n<H.need){if(H.mode==3&&n>=1&&!H.auto){if(ok4!==true)return triBotAsk(true);H.mode=2;H.need=1;clearTimeout(H.botT);document.querySelectorAll("#tmbq").forEach(e=>e.remove())}else return}H.started=true;room.basla();if(window.__DF0==null)window.__DF0=DF;let vr=null;if(H.mode==2){const gv=Object.values(H.vv||{})[0]||{df:1,bj:0},sl=RS().find(x=>H.slots[x]&&H.slots[x].nick),rd=voteRes(H.df==null?1:H.df,gv.df==null?1:gv.df,3),rb=voteRes(H.bj?1:0,gv.bj?1:0,2);H.df=rd.v;H.bj=rb.v;vr={d:rd,b:rb,n:[ME.nick,sl?H.slots[sl].nick:""]}}DF=H.mode==2&&H.df!=null?H.df:1;if(window.__BJ0==null)window.__BJ0=BJ;BJ=H.mode==2?(H.bj||0):0;const go=()=>macKap(()=>{if(!H)return bulAc();menu().style.display="none";startResync();start()});if(vr){const ms=voteFx(vr,0);RS().forEach(k=>OL.rem[k]&&send(k,{t:"vfx",a:[vr]}));window.setTimeout(go,ms)}else go()}
function lobbySend(){if(!H)return;if(M4ON&&!H.pc)H.pc=rnd([0,1,2]);if(M4ON)TMP=H.pc;const names=[ME.nick].concat(RS().map(s=>H.slots[s]&&H.slots[s].nick||null)),tm=M4ON?[H.hT].concat(RS().map(s=>H.slots[s]?H.slots[s].tm:null)):undefined;RS().forEach(s=>{const r=H.slots[s];if(r&&r.nick&&r.peer)room.emit("m",{t:"lobby",to:r.peer,names,u:[ME.id].concat(RS().map(s=>H.slots[s]&&H.slots[s].by||null)),tm,pc:M4ON?H.pc:undefined,mode:H.mode,auto:H.auto?1:0,s:++seq}).catch(()=>{})})}
async function hostMsg(m){
 const d=m.data;if(!d||!H)return;
 if(d.t=="hz"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s){OL.rem[s].kac=0;if(BKW&&d.n===BKW.n&&!BKW.w[s])BKW.w[s]=performance.now()}return}
 if(d.t=="hello")return admit(m,d);
 if(d.t=="team"){if(!H||H.started||!M4ON)return;const s=RS().find(x=>H.slots[x]&&H.slots[x].peer===m.peer);if(s&&H.slots[s].nick&&(d.x===0||d.x===1)&&H.slots[s].tm!==d.x&&tmCnt(d.x)<2){H.slots[s].tm=d.x;hostLobby()}return}
if(d.t=="vote"){const s=H&&RS().find(x=>H.slots[x]&&H.slots[x].peer===m.peer);if(s){H.vv=H.vv||{};H.vv[s]={df:[0,1,2].includes(d.df)?d.df:1,bj:d.bj===1?1:0}}return}
const pe=()=>{const p=PEND[d.id],r=p&&OL.rem[p.slot];return p&&r&&r.peer===m.peer&&p.gid===GID?p:null};
if(d.t=="jk"){const p=pe();if(p&&Number.isInteger(d.k))jkAl(p,d.id,d.k);return}
if(d.t=="gr"){const p=pe();if(p&&p.al==null)srGel(p,d.id);return}
if(d.t=="mj"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(!s)return;const x=typeof d.x=="number"?d.x:null;if(d.k==12)KUMA[s]=d.v?1:0;else if(d.k==11)DBL2[s]=x;else if(d.k==10&&x!=null)trapSet(s,x);else if(d.k==16&&x!=null)shlSet(s,x);return}if(d.t=="arm"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&window.JSR&&typeof d.i=="number")armAl(s,d.i);return}if(d.t=="hd"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&typeof d.k=="number")OLH.hdYol(s,d.k);return}
if(d.t=="jl"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&window.JSR)JSR(s,jlOk(d.jl));return}if(d.t=="chat"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&/^[peqf]$/.test(d.k)&&window.CHATSHOW){CHATSHOW(s,d.k,+d.i);RS().forEach(x=>{if(x!=s&&OL.rem[x])send(x,{t:"chat",a:[pq(s,x),d.k,d.i|0]})})}return}if(d.t=="cj"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&JK[s]&&JK[s][7])ARM[s]=d.v?1:0;return}
if(d.t=="rvi"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&RV)rvAdd(s);return}
if(d.t=="s2"){const p=PEND[d.id],r=p&&OL.rem[p.slot];if(p&&r&&r.peer===m.peer&&p.gid===GID&&p.s2)p.s2();return}
if(d.t=="pk"){const p=pe();if(p&&d.c!=null)SKS[p.slot]=0;if(p&&p.k=="mc")mcSec(p,d.id,d.c);return}
 if(d.t=="a"){const p=pe();if(!p)return;if(p.k=="num"){if(d.v!=null)SKS[p.slot]=0;return numAl(p,d.id,d.v,d.v2)}if(p.k=="mc"&&!p.bit)mcBit(p,d.id,null);
  clearTimeout(p.tm);delete PEND[d.id];const v=d.v;p.cb(typeof v=="number"&&isFinite(v)?v:typeof v=="string"?v.slice(0,40):undefined);return}
 if(d.t=="bye")peerLeft(m.peer,d.tes)}
/* ---------- soruların değerlendirilmesi (oda sahibinde) ----------
   Karşı telefona soru ve alfabetik sıradaki şıklar gider, hangisinin doğru olduğu gitmez. O telefon yalnızca seçtiği şıkkı ya da yazdığı sayıyı yollar;
   doğruluğu, süreyi ve cevaba bağlı jokerleri (jr) burası hesaplar. Doğru cevap, soru kapanınca "rv" ile gider.
   PEND[id]: {slot,k,q,opp,dfr,el: elenen şıklar, dbl: çift şans, bit: cevap kesinleşti, ok: doğru mu, a: sayı sorusunun cevabı, son: süre sınırı, al: sorunun karşı ekrana geldiği an} */
const qSade=q=>[q[0]].concat(q.slice(1).map(String).sort((a,b)=>a<b?-1:a>b?1:0));
function mcSec(E,id,c){if(E.bit)return;c=typeof c=="string"&&E.q.slice(1).some(x=>String(x)===c)&&!E.el.includes(c)?c:null;
 if(c!=null&&E.dbl==1){E.dbl=2;const ok=c===String(E.q[1]);send(E.slot,{t:"jr",id,k:2,x:ok?null:c});if(!ok){E.el.push(c);return}}
 mcBit(E,id,c)}
function mcBit(E,id,c){if(E.bit)return;E.bit=1;E.ok=c!=null&&c===String(E.q[1]);clearTimeout(E.sn);
 if(!E.dfr)send(E.slot,{t:"rv",id,a:[{a:String(E.q[1]),picks:(c!=null?[[0,c]]:[]).concat(E.opp.map(o=>[pm(o.c,E.slot),o.pk]))}]});
 E.onpk&&E.onpk(E.ok,c)}
const mcSn=(E,id,ms)=>{clearTimeout(E.sn);if(!E.dfr)E.sn=window.setTimeout(()=>{if(PEND[id]===E)mcBit(E,id,null)},ms)};
/* Süre, soru ya da bölge seçimi karşı ekranda görününce başlar (v7.17): telefon "gr" ile haber verir, yolda ve ekran açılırken geçen süre (en çok GEC ms) sınırlara eklenir.
   Eskiden süre gönderildiği anda başlıyordu: sorusu geç gelen oyuncunun ekranında zaman varken verdiği cevap sayılmıyordu. ek: eklenen süre. Şıklı soruda T'ye iki kez eklenir, çünkü sonuç da aynı yoldan gidip gelir. */
const GEC=10000,srKur=(E,id)=>{const el=performance.now()-E.t0;clearTimeout(E.tm);E.tm=window.setTimeout(E.to,Math.max(100,E.T-el));if(E.k=="mc")mcSn(E,id,Math.max(100,E.T-3500-(E.ek|0)-el))};
function srGel(E,id){E.al=performance.now()-E.t0;const ek=E.ek=Math.round(Math.min(E.al,GEC)),D=DFR;E.T+=E.k=="mc"?2*ek:ek;srKur(E,id);
 if(E.k=="mc"&&E.dfr&&D&&D.ps.includes(E.slot)&&ek>D.ek){D.T+=ek-D.ek;D.ek=ek;clearTimeout(D.tm);D.tm=window.setTimeout(dreveal,Math.max(100,D.T-(performance.now()-D.t0)))}
 if(E.k=="sel"&&ek>1500&&E.gs)E.gs()/* öbür ekranlardaki sayaç da baştan başlar */}
/* sayı sorusunda süre: sorunun gönderilmesinden cevabın gelmesine kadar geçen süreden, yolda ve ekran açılırken geçen kısım (en çok 700 ms) düşülür */
const numMs=E=>Math.max(0,performance.now()-E.t0-Math.min(E.al||0,700));
function numAl(E,id,v,v2){const s=x=>typeof x=="number"&&isFinite(x)?x:null,a=+E.a;let ms=numMs(E);v=s(v);v2=s(v2);if(E.iki&&v!=null&&v2!=null&&Math.abs(v2-a)<Math.abs(v-a))v=v2;if(ms-Math.max(0,(E.ek|0)-700)>E.son+2500)v=null;
 clearTimeout(E.tm);delete PEND[id];E.cb(v,Math.min(ms,E.son))}
const JKMC=[0,1,2,3,4,8,9],JKNM=[1,5,6,13,14,15,18];
function jkAl(E,id,k){const p=E.slot;if(E.bit||E.k=="mc"&&!JKMC.includes(k)||E.k=="num"&&!JKNM.includes(k)||E.k!="mc"&&E.k!="num")return;if(E.k=="mc"&&k==8&&!E.dfr&&!E.opp.length)return;
 let x;if(E.k=="mc"&&k==0)x=rnd(E.q.slice(2).map(String).filter(c=>!E.el.includes(c))).slice(0,2);if(!jkUse(p,k,id,x))return;const yan=x=>send(p,{t:"jr",id,k,x});
 if(E.k=="num"){if(k==18)E.iki=1;else if(k==15)yan(jkAra(E.a));else if(k==6)yan(jkYak(E.a));else if(k==5){yan(+E.a);numAl(E,id,+E.a)}return}
 if(k==0){E.el.push(...x);yan(x)}else if(k==2)E.dbl=1;else if(k==4){yan(String(E.q[1]));mcBit(E,id,String(E.q[1]))}else if(k==8&&!E.dfr)E.opp.forEach(o=>send(p,{t:"spy",a:[pm(o.c,p),o.pk]}));else if(k==9&&!E.dfr)mcDeg(E,id)}
// tek kişinin yanıtladığı soruda "soru değiştir": yeni soru, botun yeni cevabı ve yeni süre
function mcDeg(E,id){const o=E.q,nq=d1(Q,asked,CATM.get(o[0]))||d1(Q,asked);E.q=nq;E.el=[];E.dbl=0;E.opp=E.opp.map(x=>({c:x.c,pk:x.pk===String(o[1])?String(nq[1]):String(rnd(nq.slice(2))[0])}));
 E.T=performance.now()-E.t0+26000+2*(E.ek|0);srKur(E,id);send(E.slot,{t:"qsw",a:[qSade(nq)]});sqYeni(nq,[E.slot])}
// soru değişince izleyenlerin ekranı da değişir
function sqYeni(nq,ps){const L=api.sqL;if(!L||!api.sqE||!api.sqE.includes(ps[0]))return;const ii=L.t.indexOf('<span class="qq">'),nt=(ii<0?"":L.t.slice(0,ii))+'<span class="qq">'+nq[0]+'</span>';L.t=nt;api.sqQ=nq;[0].concat(RS()).forEach(s=>{if(api.sqE.includes(s))return;if(s==0)specQ(nt,nq,L.p,L.vs);else if(OL.rem[s])send(s,{t:"sq",a:[nt,qSade(nq),pq(L.p,s),vsMap(L.vs,s)]})})}
/* Odaya giren üye "hello" yollar: koltuğu, maç sürüyorsa kendi yeri verilir. Üyeliği, adı, şifreyi ve sürümü sunucu denetlemiştir. d.ot: üyenin bu bağlantısı (aynı bağlantının yinelenen isteğine yalnızca yanıt verilir). */
function admit(m,d){
 const rep=o=>room.emit("m",Object.assign({to:m.peer,s:++seq},o)).catch(()=>{}),deny=w=>rep({t:"deny",why:w}),u=room.uye(m.peer);
 if(!H||!m.by||!u)return;const ot=String(d.ot||"").slice(0,20);
 const ex=RS().find(s=>H.slots[s]&&H.slots[s].peer===m.peer);if(ex&&H.slots[ex].ot===ot)return rep({t:"welcome",slot:ex,mode:H.mode,v:VER});
 if(H.started){const g=H.gone&&H.gone[m.by],s0=ex||(g&&g.s);if(tesMi(m.by,g))return deny(ODH.teslim);if(ph=="over"&&!ex)return deny("Maç sona erdi.");if(!s0)return deny("Oyun çoktan başladı.");
  const nick=(ex?H.slots[ex].nick:g.nick)||"Oyuncu";if(H.gone)delete H.gone[m.by];const sn=seenDec(d.sn);H.slots[s0]={peer:m.peer,by:m.by,nick,sn,ot};OL.rem[s0]={peer:m.peer,by:m.by,nick,sn};BOT[s0]=false;NM[s0]=nick;barNm();
  Object.keys(PEND).forEach(id=>{const p=PEND[id];if(p.slot===s0){clearTimeout(p.tm);clearTimeout(p.sn);delete PEND[id];p.cb(undefined)}});
  hostSess();rep({t:"welcome",slot:s0,mode:H.mode,resume:1,v:VER});
  window.setTimeout(()=>{if(!H||!OL.rem[s0])return;{const pl=initM(s0);pl.a[0].jk=JK[s0]?JK[s0].slice():null;pl.a[0].trp=Object.keys(TRP).filter(k=>TRP[k]===s0).map(Number);send(s0,pl)}RS().forEach(x=>OL.rem[x]&&x!=s0&&send(x,nmM(x)));note("📡",nick.toLocaleUpperCase("tr")+" GERİ DÖNDÜ","Oyuna devam ediyor","#3fb950",2400);dirty=true;flush();window.JSJOIN&&JSJOIN(s0)},400);return}
 let s=ex||RS().slice(0,H.need).find(x=>!H.slots[x]);if(!ex&&M4ON&&H.qord){const qi=H.qord.indexOf(m.by);s=qi<0||H.slots[qi+1]?0:qi+1}if(!s)return deny("Oda dolu.");
 const nick=String(u.ad||"Oyuncu").slice(0,14),sn=seenDec(d.sn);
 H.slots[s]={peer:m.peer,by:m.by,nick,sn,ot,tm:ex?H.slots[ex].tm:M4ON?(H.qord?s&1:(tmCnt(0)<=tmCnt(1)&&tmCnt(0)<2?0:1)):0};OL.rem[s]={peer:m.peer,by:m.by,nick,sn};
 if(H.auto&&d.oy&&H.mode==2)(H.vv=H.vv||{})[s]={df:[0,1,2].includes(d.oy.df)?d.oy.df:1,bj:d.oy.bj===1?1:0};
 rep({t:"welcome",slot:s,mode:H.mode,v:VER});hostLobby()}
function peerLeft(peer,tes){
 if(!H)return;const s=RS().find(x=>H.slots[x]&&H.slots[x].peer===peer);if(!s)return;
 if(!H.started){H.slots[s]=null;OL.rem[s]=null;return H.auto?qGeri():hostLobby()}
 const nick=OL.rem[s]?OL.rem[s].nick:"";const by0=H.slots[s].by;(H.gone=H.gone||{})[by0]={s,nick,el:M4ON&&elim[s]?1:0,at:Date.now(),tes:+tes==1?1:tes?2:0};H.slots[s]=null;OL.rem[s]=null;hostSess();const el=M4ON&&elim[s];if(!el){BOT[s]=true;NM[s]=bnm(s)}/* kalesi düşmüş oyuncunun yerine bot geçmez, adı ve resmi kalır */window.JSLEFT&&JSLEFT(s);RNK[s]=nick;barNm();
 Object.keys(PEND).forEach(id=>{const p=PEND[id];if(p.slot===s){clearTimeout(p.tm);clearTimeout(p.sn);delete PEND[id];p.cb(undefined)}});
 RS().forEach(x=>OL.rem[x]&&send(x,nmM(x)));
 if(RV)rvLeft(s,nick);else{const y=NM[s];note("📡",nick.toLocaleUpperCase("tr")+(tes?" TESLİM OLDU":" AYRILDI"),el?"Kalesi düşmüştü, maç sürüyor":rkOf(y)?"Yerine "+y+" oynuyor":"Yerine bot devam ediyor","#8a8f98",2400)}}
/* ---------- teslim olma ve rakipsiz kalma (v1.0; kurallar kullanıcıyla kararlaştırıldı, onaysız değiştirme) ----------
   Teslim Ol: online maçta oyun menüsünde "Menüye Dön" yerine durur. Basan çıkar ve aynı maça dönemez; dönüşü sunucu kapatır (oda_teslim).
   3. savaş turu bittikten sonra geride olan (3 kişilikte iki oyuncu kalınca) cezasız teslim olur ve yenilen ödülünü alır; erken ya da öndeyken bırakan 20 altın kaybeder.
   Rakipsiz kalma: karşıda savaşan gerçek oyuncu kalmadıysa maç biter. Hepsi teslim olduysa hemen, çıkanlar varsa RKS sonra (dönmezlerse). Kararı oda sahibi verir. */
let TESL=0,HTS=0,RKB=0;const RKS=32500,RKM=160000;
const tesSun=u=>{const x=room&&u&&room.hal.uye.find(x=>x.u===u);return x?+x.t||0:0},tesMi=(u,g)=>g&&g.tes||tesSun(u);/* 0 hayır, 1 teslim oldu, 2 erken bıraktı */
function tesOlur(){if(!OL.on||RV||!room||ph=="over"||elim[0])return false;const b=room.uye(room.peer);return !!b&&b.t!=null}/* sunucuda v315 yoksa "Menüye Dön" kalır */
const tesHak=()=>ph=="war"&&round>3&&(M4?TSC(0)<TSC(1):kalan()==2&&OWN().some(k=>k&&!elim[k]&&SC(k)>SC(0)));
function tesSor(){if(document.querySelector(".cfm")||!tesOlur())return;const es=M4&&!elim[2]&&!BOT[2],hak=tesHak(),e=document.createElement("div");e.className="cfm";
 e.innerHTML=`<div class="cfb"><b>Teslim olmak istiyor musun?</b><p>Maçı kaybetmiş sayılırsın, geri dönemezsin.${es?" Takım arkadaşın maça devam eder.":""} ${hak?"Altın kaybetmezsin, maç ödülünü alırsın.":"20 altın kaybedersin."}</p><div class="tbn"><button class="sk">Oyuna Dön</button><button class="nx go">Teslim Ol</button></div></div>`;
 document.body.appendChild(e);const g=e.querySelector(".go"),s=e.querySelector(".sk");s.onclick=()=>{sfx("tikla");e.remove()};
 g.onclick=async()=>{sfx("tikla");if(!tesOlur()){e.remove();return}
  const cz=!tesHak();if(hak&&cz){e.remove();tesSor();return}/* pencere açıkken durum değişti: koşul yeniden gösterilir */
  const R=room;g.disabled=s.disabled=true;const ok=await R.teslim(cz);if(!ok){e.remove();if(room===R&&ph!="over"){toast("Bağlantı kurulamadı.");askExit()}return}/* internet yoksa eski çıkış yolu açık kalır */
  e.remove();if(room===R&&ph!="over")tesBit(cz)}}
// teslim olan: oturum kaydı silinir, cezasızsa ödülünü yenilmiş olarak hemen alır
function tesBit(cz){const b=MBL,m4=!!M4,ms=(OL.g?sySay((window.STG||[])[0]):STS[0])||{},o={m4,es:m4?(OL.g?GU:seatU(0))[2]||null:null,place:2,el:false,rg:RG.filter(r=>r.o===0).length,fe:+ms.rg||0,ok:+ms.ok||0,dw:+ms.dw||0,d:dlDay()};MBL=null;
 if(!cz)try{dlRecord(OL.g?ms:null,false);dlToast()}catch(e){__ce(e)}
 sessSet(null);TESL=cz?2:1;try{exqDraw({});showMenu()}finally{TESL=0}
 if(cz){window.walPen(20).then(r=>{if(r&&r.lost>0)toast("Oyundan ayrıldığın için "+r.lost+" altın kaybettin")});return}
 (async()=>{const sb=SBX();let s=null;try{s=sb&&sb.matchClose&&await sb.session()}catch(e){__ce(e)}if(!s||!b||!b.id)return;const r=await mbKapat(s.user.id,b.id,o);if(r)mbGoster(r,0)})()}
// oda sahibi: karşıda savaşan gerçek oyuncu kaldı mı
function rakBak(){if(!OL.on||OL.g||!H||!H.started||RV||!["setup","war"].includes(ph)||document.querySelector(".jsel")){RKB=0;return}
 if(!room||!room.ev()||!room.taze())return;
 const var_=s=>!s||!!OL.rem[s],Y={};Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(!g.el&&!elim[g.s])Y[g.s]={at:g.at||0,tes:tesMi(u,g),ad:g.nick}});
 const L=OWN().filter(k=>!elim[k]);let w=-1,A=[];
 if(M4)[0,1].forEach(t=>{const T=L.filter(k=>(k&1)==t);if(!T.some(var_)&&T.some(k=>Y[k])&&L.some(k=>(k&1)!=t&&var_(k))){w=1-t;A=T.filter(k=>Y[k])}});
 else{const P=L.filter(var_),G=L.filter(k=>Y[k]);if(G.length&&P.length==1){w=P[0];A=G}/* tek gerçek oyuncu kaldı, botlara karşı sürdürülmez */
  else if(!P.length&&L.length==2&&G.length==1&&Y[G[0]].tes){w=L.find(k=>k!=G[0]);A=G}}/* elenen izliyor, kalan rakip bot */
 if(w<0||!RG.some(r=>r.o>=0&&(M4?(r.o&1)==w:r.o==w))){RKB=0;return}
 const tes=A.every(k=>Y[k].tes),son=Math.max(...A.map(k=>Y[k].at)),t=Date.now(),bit=tes?son+1800:Math.max(son+RKS,(MJ[OL.mid]&&MJ[OL.mid].t||0)+RKM);/* teslimde maç hemen biter (kullanıcı kararı); 150 saniyeden kısa maça sunucu ödül vermez */
 if(t>=bit)return macBitir(w,A,tes?1:0,A.map(k=>Y[k].ad));
 if(!tes&&!RKB&&bit-t<=30500){RKB=1;note("📡",A.length>1?"RAKİPLER AYRILDI":"RAKİP AYRILDI","30 saniye içinde dönen olmazsa maç biter","#8a8f98",3200)}}
LOOP(rakBak,1000);
function macBitir(w,A,tes,ad){RKB=0;Object.keys(PEND).forEach(id=>{clearTimeout(PEND[id].tm);clearTimeout(PEND[id].sn);delete PEND[id]});if(DFR){clearTimeout(DFR.tm);DFR=null}PSS=null;BNON=false;
 const kz=s=>M4?(s&1)==w:s==w;RS().forEach(s=>OL.rem[s]&&send(s,{t:"mbit",a:[ad,tes,kz(s)?1:0]}));macKes();showBn(null);
 // çıkanların puanı kazananı geçiyorsa sıfırlanır: sıralama, kupa ve ödül aynı sonucu gösterir
 const m=M4?TSC(w):SC(w);if(M4){if(TSC(1-w)>=m)OWN().forEach(k=>{if((k&1)!=w)bonus[k]-=SC(k)})}else A.forEach(k=>{if(SC(k)>=m)bonus[k]-=SC(k)});
 ph="over";draw();rakKart([ad,tes,kz(0)?1:0]);macSon(w,m)}
function rakKart(a){const L=(Array.isArray(a[0])?a[0]:[]).slice(0,2).map(x=>String(x).slice(0,14));window.setTimeout(()=>NTF({ic:"ok",key:"rak",t:L.join(" ve ")+(a[1]?" teslim oldu":" oyundan ayrıldı"),s:a[2]?"Maçı kazandın":"Maç sona erdi",ms:5000}),900)}
/* ---------- rövanş ----------
   Maç bitince (showEnd) kurulur, yeni maç başlayınca silinir. Maçtaki herkes "Rövanş"a basınca aynı kişilerle yeni maç başlar.
   ok: kabul edenler, all: kalan oyuncular (null: ev sahibinin listesi henüz gelmedi), gone: [koltuk, ad, maç sırasında mı] ayrılanlar.
   Biri ayrıldıysa rövanş yoktur: düğme soluk durur, basınca kimlerin ayrıldığı söylenir.
   Koltuklar her cihazın kendi sırasıyla yazılır (0 = bu cihaz); listeyi ev sahibi tutar ve "rvs" ile dağıtır. */
let RV=null;
const rvE=()=>document.querySelector(".ovl.end"),rvN=s=>!OL.g&&OL.rem[s]?OL.rem[s].nick:String(NM[s]||"Oyuncu"),
 rvNo=()=>RV&&(RV.off||RV.gone.length>0||(RV.all&&RV.all.length<2)),
 rvClr=()=>document.querySelectorAll('#ntfs .ntf[data-k^="rv"]').forEach(x=>x.remove()),
 rvOn=n=>{if(!RV.ok.includes(0))NTF({ic:"ok",key:"rv"+n,t:n+" rövanş istiyor",s:"Kabul etmek için Rövanş düğmesine bas",snd:"ok"})},
 rvOut=()=>{rvClr();const n=RV.gone.map(x=>String(x[1]));NTF({ic:"no",key:"rvx",t:n.length?n.slice(0,-1).join(", ")+(n.length>1?" ve ":"")+n[n.length-1]+" ayrıldı":"Bağlantı koptu",s:"Rövanş yapılamıyor"})};
function rvOpen(){RV=OL.on?{ok:[],all:OL.g?null:[0].concat(RS().filter(s=>OL.rem[s])),gone:OL.g||!H?[]:Object.values(H.gone||{}).filter(g=>!OL.rem[g.s]).map(g=>[g.s,g.nick||"Oyuncu",1]),go:0,off:0}:null;rvSend();rvDraw()}
function rvSend(){if(RV&&!OL.g)RS().forEach(k=>OL.rem[k]&&send(k,{t:"rvs",a:[RV.ok.map(x=>pq(x,k)),RV.all.map(x=>pq(x,k)),RV.gone.map(([x,n,m])=>[pq(x,k),n,m]),RV.go]}))}
function rvDraw(){const e=rvE();if(!e||!RV)return;const b=e.querySelector(".b1"),no=rvNo(),me=RV.ok.includes(0),k=RV.ok.length,n=RV.all?RV.all.length:0;
 b.disabled=!no&&!!(me||RV.go);b.textContent=no?"Rövanş":RV.go?"Başlıyor…":me?"Bekleniyor"+(n?` ${k}/${n}`:""):"Rövanş"+(k&&n?` ${k}/${n}`:"");b.classList.toggle("ist",!no&&!me&&k>0);b.classList.toggle("yok",!!no);b.setAttribute("aria-disabled",no?"true":"false");
 e.querySelectorAll(".mskv[data-p]").forEach(v=>{const p=+v.dataset.p,g=RV.gone.some(x=>x[0]==p&&!x[2]),c=g?"rvg":RV.ok.includes(p)&&!no?"rvk":"";let i=v.querySelector(".rvp");v.classList.toggle("ayrl",g);if(!c){if(i)i.remove();return}
  if(!i){i=document.createElement("i");v.appendChild(i)}if(i.dataset.c!=c){i.dataset.c=c;i.className="rvp "+c;i.textContent=g?"Ayrıldı":"Rövanş"}})}
// ev sahibi: s koltuğu kabul etti
function rvAdd(s){if(!RV||RV.go||rvNo()||!RV.all.includes(s)||RV.ok.includes(s))return;RV.ok.push(s);if(s)rvOn(rvN(s));
 if(RV.ok.length==RV.all.length){RV.go=1;gt(()=>{if(!RV||!RV.go||!H||!H.started)return;macKap(()=>{if(!H||!H.started)return bulAc();RVN=rvAd();start()})},1100)}
 rvSend();rvDraw()}
// ev sahibi: s koltuğundaki oyuncu maç bittikten sonra ayrıldı
function rvLeft(s,nick){RV.all=RV.all.filter(x=>x!=s);RV.gone.push([s,nick||"Oyuncu",0]);RV.ok=[];RV.go=0;rvOut();rvSend();rvDraw()}
// konuk: ev sahibinin listesi (4 sn'de bir yinelenir, kaybolan istek yeniden gönderilir)
function rvMsg(a){if(!rvE()&&ph!="over")return;/* geç gelen eski liste yeni maça karışmasın */if(!Array.isArray(a[0])||!Array.isArray(a[1])||!Array.isArray(a[2]))return;const o=RV||{ok:[],gone:[]};if(o.off)return;RV={ok:a[0],all:a[1],gone:a[2],go:a[3]?1:0,off:0};
 if(o.ok.includes(0)&&!RV.ok.includes(0)&&!rvNo()){RV.ok.push(0);rvAsk()}
 if(a[2].filter(x=>!x[2]).length>o.gone.filter(x=>!x[2]).length)rvOut();if(rvE())RV.ok.forEach(s=>{if(s&&!o.ok.includes(s))rvOn(rvN(s))});rvDraw()}
const rvAsk=()=>{if(room)room.emit("m",{t:"rvi",s:++seq}).catch(()=>{})};
// konuk: ev sahibi gitti ya da bağlantı koptu; sonuç ekranı açık kalır
function rvOff(s){if(!RV||RV.off)return;RV.off=1;RV.ok=[];if(s!=null)RV.gone.push([s,rvN(s),0]);rvOut();rvDraw()}
const RNK={},bnm=s=>rkYer(NM[s],NM);
const nmFor=G=>don(NM,G).map((n,i)=>i==0?"Sen":(i+G)%KN()==0?ME.nick:n),botFor=G=>don(BOT,G),nmM=G=>({t:"nm",a:[nmFor(G),botFor(G),seatU(G)]}),
 // maç başlangıcı ve maça dönüş iletisi (ton: 2v2 renk tonları)
 initM=G=>({t:"init",a:[{m4:M4ON?1:0,G,df:DF,bj:BJ,pm:H.pm||[0,1,2],nm:nmFor(G),bot:botFor(G),ton:M4ON?don(TON,G):null,arma:M4ON?don(ARMA,G):null,ord:ord.map(x=>pm(x,G)),u:seatU(G),mid:OL.mid}]});
function startResync(){clearInterval(resync);let n=0;resync=setInterval(()=>{if(OL.on&&!OL.g&&H&&H.started){if(++n%3==0)SNJ={};dirty=true;flush();rvSend();if(room)room.hal.uye.forEach(u=>{const p=String(u.n);if(p!==room.peer&&u.d=="var")room.emit("m",{t:"hb",to:p,yok:RS().some(x=>OL.rem[x]&&OL.rem[x].peer===p)?0:1,s:++seq}).catch(()=>{})})}},4000)}
const send=(slot,o)=>{const r=OL.rem[slot];if(!r||!room)return;if(o.t=="init"||o.t=="nm")SNJ[slot]="";room.emit("m",Object.assign({s:++seq,to:r.peer},o)).catch(()=>{})};
const ev=(t,a)=>RS().forEach(s=>OL.rem[s]&&send(s,{t,a:MA[t]?MA[t](a,s):a}));
const MA={
 note:(a,G)=>[a[0],a[1],mapTok(a[2],G),a[3],a[4]],
 atkAnim:(a,G)=>[pm(a[0],G),pm(a[1],G)],
 atkMark:(a,G)=>[pm(a[0],G),a[1],a[3]],
 castleFall:(a,G)=>[a[0],pm(a[1],G),a[2],a[3]],
 // 2v2'de kazanan takım numarasıdır (0: bu ekrandaki oyuncunun takımı)
 showEnd:(a,G)=>[M4ON?a[0]^(G&1):pm(a[0],G),a[1],!!elim[G],M4ON?[TSC(G&1),TSC(1-(G&1))]:[0,1,2].map(i=>SC((i+G)%3))],
 siraEkr:(a,G)=>[a[0].map(x=>[pm(x[0],G)].concat(x.slice(1))),a[1]],
 watch:(a,G)=>[a[0],pm(a[1],G),pm(a[2],G),a[3],a[4],a[5]],
 jkBadge:(a,G)=>[pq(a[0],G),a[1],0],
 goldAnim:(a,G)=>[a[0].map(x=>pm(x,G))],
 duelCue:(a,G)=>[a[0].map(x=>pq(x,G)),a[1]||null],
 bn:(a,G)=>[a[0]==null?null:mapTok(a[0],G)]};
/* Sonraki adımdan önce bütün konuklar beklenir (bk → hz): ms, en yavaş telefonun haritayı gördüğü andan sayılır; toplam en çok BKE kadar uzar.
   ms 0 ise (soru hemen önce) harita değişmemiştir, yalnızca saldırı sahnesinin bitmesi beklenir. Üst üste iki kez cevap vermeyen telefon (uygulama arkada, bağlantı kopuk) yeniden cevap verene kadar beklenmez. */
let BKW=null,BKN=0;const BKE=2500;
function bek(ms,f){flush();const g=GID,t0=performance.now(),L=RS().filter(x=>OL.rem[x]),W=BKW={n:++BKN,w:{}};L.forEach(x=>send(x,{t:"bk",n:W.n,h:ms?1:0}));
 const bak=()=>{if(g!==GID)return;const B=L.filter(x=>OL.rem[x]&&!((OL.rem[x].kac|0)>1)),h=performance.now(),e=B.filter(x=>!W.w[x]),son=h>=t0+ms+BKE;
  if(!son&&(e.length||h<Math.max(t0,...B.map(x=>W.w[x]))+ms))return void window.setTimeout(bak,30);
  L.forEach(x=>{if(OL.rem[x]&&!W.w[x])OL.rem[x].kac=(OL.rem[x].kac|0)+1});if(BKW===W)BKW=null;f()};bak()}
function snap(){if(!OL.on||OL.g||!H||!H.started)return;dirty=true;if(!dTm)dTm=setTimeout(()=>{dTm=null;flush()},40)}
/* SNJ: her koltuğa en son giden harita bilgisi. Değişmediyse yeniden gönderilmez (iletiler artık kaybolmuyor); ad listesi ya da maç baştan gidince ve 12 sn'de bir yine de gönderilir. */
let SNJ={};
function flush(){if(!dirty)return;dirty=false;if(dTm){clearTimeout(dTm);dTm=null}
 RS().forEach(G=>{if(!OL.rem[G])return;const L=x=>pm(x,G),A=a=>don(a,G);
  const m={t:"snap",a:[{st:A(STS),ph,round,oi,turn:L(turn),ord:ord.map(L),elim:A(elim),bonus:A(bonus),lr,R:RG.map(r=>[L(r.o),r.cap?1:0,r.hp||0,r.v||0,L(r.ruin),r.km?1:0,r.sh?1:0,r.hz?1:0]),jk:A(JK),trp:Object.keys(TRP).map(k=>[+k,L(TRP[k])]),dn:[TDN,TDK,RB0],ar:M4ON?A(ARMA):0}]},j=JSON.stringify(m);if(SNJ[G]!==j){send(G,m);SNJ[G]=j}})}
function ask(slot,pl,T,cb){flush();const r=OL.rem[slot],gid=GID;if(!r){window.setTimeout(()=>gid===GID&&cb(undefined),0);return}
 const id=++AID,p=PEND[id]={slot,cb,gid};p.t0=performance.now();p.T=T;p.to=()=>{if(PEND[id]){delete PEND[id];if(gid===GID)cb(undefined)}};p.tm=window.setTimeout(p.to,T);send(slot,Object.assign({t:"ask",id},pl))}
function bn(ex,text){BNON=text!=null;
 if(text==null){showBn(null);RS().forEach(s=>OL.rem[s]&&send(s,{t:"bn",a:[null]}));return}
 if(!ex.includes(0))showBn(text);else showBn(null);
 RS().forEach(s=>OL.rem[s]&&(ex.includes(s)?send(s,{t:"bn",a:[null]}):send(s,{t:"bn",a:[mapTok(text,s)]})))}
// bekleme satırı: adı geçen oyuncular portreleriyle, yapılan iş yanında
function bnHt(t){const P=[],y=NX(String(t).replace(M4?/\u0002(\d)\u0002/g:/[\u0001\u0002](\d)[\u0001\u0002]/g,(_,s)=>{P.push(+s);return""})).replace(/^(?:⚔|🎯|→|·|\s)+/u,"");
 return P.slice(0,2).map(s=>`<i class="sq-a" style="--c:${cv(COL[s])}">${avP(s)}</i><b>${xe(String(s?m4n(s):"Sen"))}</b>`).join(ICO("swords"))+`<em>${xe(y.charAt(0).toLocaleUpperCase("tr")+y.slice(1))}</em><i class="sq-bk"><u></u><u></u><u></u></i>`}
function showBn(t){if(t==null){if(bnEl){bnEl.remove();bnEl=null}return}if(!bnEl){bnEl=document.createElement("div");bnEl.className="wtb";document.body.appendChild(bnEl)}bnEl.style.top=ustY()+4+"px";bnEl.innerHTML=bnHt(t)}
let SPQ=0,DFR=null,PSS=null,SWS=[],SPYW=null;
function psShow(l){const b=sqPs(l||null);let e=$("pst");if(bnEl)bnEl.style.display=l?"none":"";if(!l||b){if(e)e.remove();return}if(!e){e=document.createElement("div");e.id="pst";document.body.appendChild(e)}if(e.parentNode!==document.body)document.body.appendChild(e);e.innerHTML=l.filter(x=>x[0]!=0).map(([w,d])=>`<span class="jrp${d?" on":""}" style="--c:${cv(COL[w])}"><i class="sq-a">${avP(w)}</i><span><b>${esc(m4n(w))}</b><small>${d?"Cevapladı":"Düşünüyor"}</small></span></span>`).join("")}
function psSend(){psShow(PSS);RS().forEach(s=>OL.rem[s]&&send(s,{t:"ps",a:[PSS?PSS.map(x=>[pq(x[0],s),x[1]]):null]}))}
function dreveal(){const D=DFR;if(!D)return;SPYW=null;clearTimeout(D.tm);DFR=null;Object.values(PEND).forEach(E=>{if(E.k=="mc"&&D.ps.includes(E.slot)&&!E.bit){E.bit=1;E.ok=false}});OLH.psEnd();const a=D.q[1],picks=D.ps.map(x=>[x,D.pk[x]==null?null:D.pk[x]]).filter(x=>x[1]!=null);
 D.ps.forEach(p=>{if(p==0)window.RVL&&window.RVL({a,picks});else if(OL.rem[p])send(p,{t:"rv",a:[{a,picks:picks.map(x=>[pq(x[0],p),x[1]])}]})});
 [0].concat(RS()).forEach(s=>{if(D.ps.includes(s))return;if(s==0)specE(a,picks);else if(OL.rem[s])send(s,{t:"sqe",a:[a,picks.map(x=>[pq(x[0],s),x[1]])]})});jkAc()}
function specQ(tt,q,who,vs){seenAdd(q[0]);const d=$("q"),o=karistir(q.slice(1)),i=tt.indexOf('<span class="qq">'),tok=++SPQ,w=vs||{r:"w",l:[who]},qa=sqMC(d,w,sqFz(w,i<0?"":tt.slice(0,i)),q,i<0?tt:tt.slice(i),o);
 tbRun($("tf"),20000);specTap(d,qa,vsNm(vs,who));
 window.__spk=tok;specTimer(d);{const nw=Date.now(),qq=SJQ.filter(z=>nw-z[2]<4000);SJQ=[];qq.forEach(z=>specJ(z[0],z[1],1))}}
let SJQ=[];function specJ(k,x,q){const d=$('q'),qa=$('qa');if(!window.__spk||!d||!qa||d.style.display=='none'){if(!q)SJQ.push([k,x,Date.now()]);return}if(k==0&&Array.isArray(x))[...qa.children].forEach(b=>{if(x.includes(b.dataset.a)){b.disabled=true;b.classList.add('el')}});}
function specExt(){const tf=$("tf");if(!window.__spk||!tf)return;const el=performance.now()-SPT0;SPX+=10000;tbRun(tf,20000+SPX,el);stopTick();const q=$("q");sqHn(q,"sure",JSV(1)+"<span>Ek süre kullanıldı · +10 sn</span>");setTimeout(()=>sqHn(q,"sure",null),2600)}
function specTimer(d){clearInterval(SPI);stopTick();SPX=0;const tm=d.querySelector(".tm"),t0=SPT0=performance.now();if(tm)tm.textContent="20";SPI=setInterval(()=>{if(d.style.display=="none"||tm&&!tm.isConnected){clearInterval(SPI);stopTick();return}const r=Math.max(0,20000+SPX-(performance.now()-t0));if(tm){setTxt(tm,Math.ceil(r/1000));if(r<=5000)tmLo(tm,true)}if(r<=5960&&r>0)startTick();if(r<=0){clearInterval(SPI);stopTick()}},100)}
function specN(tt,who,vs){const d=$("q"),tok=++SPQ;sqAc(d);d.innerHTML=sqH(vs||{r:"g",l:who})+`<div class="sq-m">${sqR(tt,"İzliyorsun")}<h2 class="sq-t">${tt}</h2><div class="sq-en"><small>En yakın cevabı veren kazanır</small></div></div>`;
 sqFit(d);sqPs();tbRun($("tf"),20000);window.__spk=tok;specTimer(d)}
function specE(ok,picks){const tok=window.__spk;if(!tok||tok!==SPQ)return;{const q0=$("qa");q0&&q0.classList.add("rv")}clearInterval(SPI);stopTick();{const hs=(picks||[]).filter(x=>!BOT[x[0]]),g=hs.some(x=>x[1]===ok);sfx(g?"ok":hs.length?"no":"sure_doldu")}const d=$("q"),bs=[...d.querySelectorAll("#qa button")];bs.forEach(x=>{const cs=(picks||[]).filter(p=>p[1]==x.dataset.a).map(p=>p[0]);x.classList.add(x.dataset.a==ok?"good":cs.length?"bad":"dim");if(cs.length)x.insertAdjacentHTML("beforeend",sqPk(cs))});{const r={};(picks||[]).forEach(([w,c])=>r[w]=c===ok);vsMark(r)}const tf=$("tf");if(tf)tf.style.animationPlayState="paused";window.setTimeout(()=>{if(SPQ===tok){d.style.display="none";window.__spk=0}},1500)}
function rseen(s,t){const r=OL.rem[s],i=QIDS.get(t);if(r&&r.sn&&i!=null)r.sn.add(i)}
const REPK="fa_rep",repQ=()=>{try{return JSON.parse(localStorage.getItem(REPK)||"[]")}catch(e){return[]}},repSave=a=>{try{localStorage.setItem(REPK,JSON.stringify(a.slice(-200)))}catch(e){__ce(e)}};
async function repSend(r){const db=API.db||await FA_SRV.use("db"),us=API.user||await FA_SRV.use("user");if(!db||!us)throw 0;const uid=ME.id||await us.id();await db.doc("reports/"+r.i+"_"+uid).set({i:r.i,q:r.q,u:uid,n:ME.nick||ME.name||(()=>{try{return localStorage.getItem("fa_nick")||""}catch(e){return""}})()||"Bilinmeyen oyuncu",ts:r.ts,note:String(r.note||"").slice(0,200)})}
async function report(i,tx,note){const r={i,q:String(tx).slice(0,300),ts:Date.now(),note:note||""};try{await repSend(r);repFlush()}catch(e){const a=repQ().filter(x=>x.i!=i);a.push(r);repSave(a)}}
async function repFlush(){const a=repQ();if(!a.length)return;const rest=[];for(const r of a){try{await repSend(r)}catch(e){rest.push(r)}}repSave(rest)}

// ---------- arkadaşlar ----------
const SBX=()=>window.FA_SRV&&window.FA_SRV.__supa&&window.FA_SRV.__supa.friends?window.FA_SRV.__supa:null;window.SBX=SBX;
let FR={list:[],t:0},FRT=0,PENDINV=[],INV=null,INVM=null;
const toast=t=>tstShow(t,3500);
async function frLoad(force){const sb=SBX();if(!sb)return FR.list;if(!force&&Date.now()-FR.t<8000)return FR.list;try{FR.list=await sb.friends();FR.t=Date.now();FR.list.filter(f=>f.rel=="in"&&blkHas(f.id)).forEach(f=>{sb.friendRespond(f.id,false).catch(()=>{})});FR.list=FR.list.filter(f=>!(f.rel=="in"&&blkHas(f.id)))}catch(e){FR.t=Date.now()-6000}return FR.list}
const frOn=f=>!!f.last&&f.srv-f.last<150000;
const frAgo=f=>{if(!f.last)return"Henüz görülmedi";const m=Math.max(0,Math.floor((f.srv-f.last)/60000));if(m<1)return"Son görülme: az önce";if(m<60)return"Son görülme: "+m+" dk önce";const h=Math.floor(m/60);if(h<24)return"Son görülme: "+h+" saat önce";const d=Math.floor(h/24);return d<7?"Son görülme: "+d+" gün önce":"Son görülme: "+new Date(f.last).toLocaleDateString("tr-TR")};
async function frAuth(){if(await gstChk("Arkadaş eklemek için Google hesabı gerekir."))return false;const sb=SBX();if(!sb){unavailable("Arkadaş özelliği bu görünümde kullanılamıyor.");return false}let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s){if(!(await needLogin(2)))return false;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return false}
 try{API.room=API.room||await FA_SRV.use("room")}catch(e){__ce(e)}try{if(!ME.nick)ME.nick=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}ME.id=ME.id||s.user.id;return true}
function frStop(){clearInterval(FRT);FRT=0}
async function friendsScreen(ctx){
 if(await gstChk("Arkadaş eklemek için Google hesabı gerekir."))return;
 shell("Arkadaşlarım","Yükleniyor…","");frStop();
 if(!(await frAuth())){ctx=="lobby"?hostLobby():ctx=="play"?home():back();return}
 const goBack=()=>{frStop();ctx=="lobby"?hostLobby():ctx=="play"?home():back()};
 const b=shell("Arkadaşlarım","",`<div class="wt"><b>Arkadaşlarım</b><small id="frs"></small></div><div class="fbar">${btn("➕","Arkadaş Ekle")}${btn("🏆","Sıralama")}</div><div class="pl" id="frl" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);b.parentNode.classList.add("wd","frw");
 wire(b,[()=>{frStop();addFriendScreen("",ctx,0)},()=>{frStop();rankScreen("f","fr")},goBack]);
 const draw=()=>{const fl=$("frl");if(!fl)return;fl.style.maxHeight=Math.max(110,($("menu").clientHeight||360)-170)+"px";const L=FR.list;
  const sb=$("frs");if(sb)sb.textContent=L.filter(f=>f.rel=="friend").length+" arkadaş"+(L.some(f=>f.rel=="in")?" · yeni istek var":"");
  if(!L.length){fl.innerHTML='<div class="pr2 em">'+ICO("users").replace('class="ico','class="bos ico')+'<b>Henüz arkadaşın yok</b><small>Arkadaş Ekle ile kullanıcı adı yazarak ekleyebilirsin</small></div>';return}
  fl.innerHTML="";const rank=f=>f.rel=="in"?0:f.rel=="friend"?(frOn(f)?1:2):3;
  L.slice().sort((x,y)=>rank(x)-rank(y)||(y.last||0)-(x.last||0)||x.nick.localeCompare(y.nick,"tr")).forEach(f=>{const c=document.createElement("div");c.className="fcard";
   const on=f.rel=="friend"&&frOn(f);
   c.innerHTML=`${avL(f.id,LOOK[f.id],40,f.nick)}<div class="fh"><b>${esc(f.nick)}${FBR[f.id]&&f.rel=="friend"?`<span class="kcp2">${badgeSvg(FBR[f.id].tier,16)}${FBR[f.id].cups}</span>`:""}</b><small>${f.rel=="in"?"Arkadaşlık isteği gönderdi":f.rel=="out"?"İstek gönderildi · yanıt bekleniyor":on?'<span class="fon">●</span> Çevrimiçi':esc(frAgo(f))}</small></div><div class="fa"></div>`;
   if(f.rel=="friend"){const go=()=>{sfx("tikla");frStop();vitrinScreen(f.id,"fr")};c.classList.add("fgo");[c.querySelector(".pfa"),c.querySelector(".fh")].forEach(el=>{if(el){el.style.cursor="pointer";el.onclick=go}})}
   const ac=c.querySelector(".fa"),add=(t,cl,fn)=>{const x=document.createElement("button");x.textContent=t;if(cl)x.className=cl;x.onclick=async()=>{sfx("tikla");x.disabled=true;try{await fn(x)}catch(e){toast(String(e&&e.message||e))}x.disabled=false};ac.appendChild(x)};
   const re=async()=>{await frLoad(true);draw()};
   if(f.rel=="in"){add("Kabul Et","ok",async()=>{await SBX().friendRespond(f.id,true);frAccNotify(f.id);await re()});add("Reddet","",async()=>{await SBX().friendRespond(f.id,false);await re()})}
   else if(f.rel=="out"){add("İptal Et","",async()=>{await SBX().friendRemove(f.id);await re()})}
   else{add(on?"Davet Et":"Çevrimdışı",on?"ok":"off",async x=>{if(!on)return;await inviteTo(f,ctx)});
    add("Kaldır","",async x=>{if(x.dataset.s!="1"){x.dataset.s="1";x.textContent="Emin misin?";return}await SBX().friendRemove(f.id);await re()})}
   fl.appendChild(c)})};
 try{SBX().friendBoard&&SBX().friendBoard().then(D=>{(D.rows||[]).forEach(r=>FBR[r.id]=r);draw()}).catch(()=>{})}catch(e){__ce(e)}
 await frLoad(true);draw();looksLoad(FR.list.map(x=>x.id)).then(()=>{if($("frl"))draw()});FRT=setInterval(async()=>{if(!$("frl")){frStop();return}if(!agAcik())return;await frLoad(true);draw()},15000)}
async function inviteTo(f,ctx){
 if(!H){PENDINV=[f];GOCREATE=true;frStop();return open()}
 const ok=await sendInv(f);if(!ok)toast("Davet gönderilemedi")}
async function sendInv(f){try{API.room=API.room||await FA_SRV.use("room");if(!room||!H||!(await API.room.davet(room.id,f.id)))return false;NTF({ic:"inv",t:"Davet gönderildi",s:f.nick+" yanıt verdiğinde burada görünecek",snd:"ok"});return true}catch(e){__ce(e);return false}}
function addFriendScreen(msg,ctx,ok){
 const b=shell("Arkadaş Ekle","Kullanıcı adını yaz. ID ile eklerken başına # koy.",`<input class="in" id="fn" maxlength="16" data-na="1" placeholder="Kullanıcı adı veya #ID"><div class="err" id="er" ${ok?'style="color:#7be495"':""}>${esc(msg||"")}</div>${btn("✔","İstek Gönder","","main")}${btn("‹","Geri")}`);
 wire(b,[async()=>{const v=$("fn").value.trim(),er=$("er");if(v.length<3)return er.textContent="Kullanıcı adını ya da # ile başlayan ID'yi yaz.";er.style.color="";er.textContent="Gönderiliyor…";closeKb();
  try{const o0=(FR.list||[]).filter(x=>x.rel=="out").map(x=>x.id),r=await SBX().friendAdd(v);FR.t=0;NTF({ic:"ok",t:r=="accepted"?v+" ile arkadaş oldunuz":"Arkadaşlık isteği gönderildi",s:r=="accepted"?"":v+" kabul edince listene eklenecek",snd:"ok"});if(r!="accepted")frNotifyPeer(v,o0);addFriendScreen(r=="accepted"?"Artık arkadaşsınız.":"İstek gönderildi. Kabul edince arkadaş olacaksınız.",ctx,1)}catch(e){const e2=$("er");if(e2){const m=String(e&&e.message||e);e2.style.color="";e2.textContent=/bulunamadı/.test(m)?(v[0]=="#"?"Bu ID ile oyuncu bulunamadı.":/^[A-Za-z0-9]{7}$/.test(v)?"Bu adla oyuncu bulunamadı. ID ile ekliyorsan başına # koy.":m):m}}},
  ()=>ctx===false?back():friendsScreen(ctx)])}
// ---- v2.75 üstten inen bildirim kartı ----
const NTFI={fr:'<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.6"/><path d="M2.5 20c.6-4 3.2-6 6.5-6s5.9 2 6.5 6"/><path d="M19 7v6M16 10h6"/></svg>',inv:'<svg viewBox="0 0 24 24"><path d="M5 19L19 5M14 5h5v5M5 5l4 4M15 19l4-4M9 15l-4 4"/></svg>',ok:'<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',no:'<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'};
(()=>{if(document.getElementById("ntfcss"))return;const st=document.createElement("style");st.id="ntfcss";st.textContent=`#ntfs{position:fixed;left:50%;top:max(8px,var(--sit));transform:translateX(-50%);width:min(430px,94vw);z-index:95;display:flex;flex-direction:column;gap:8px;pointer-events:none}
.ntf{position:relative;overflow:hidden;pointer-events:auto;display:flex;align-items:center;gap:11px;padding:10px 12px;border-radius:16px;color:#fff;background:linear-gradient(135deg,#17365a,#0b1b30);border:1.5px solid #ffd54a88;box-shadow:0 12px 30px #000a,inset 0 1px 0 #ffffff25;animation:ntfIn .5s cubic-bezier(.2,1.25,.4,1) backwards}
.ntf.out{animation:ntfOut .32s ease forwards}
.ntf:before{content:"";position:absolute;inset:0;background:linear-gradient(105deg,transparent 35%,#ffffff22 50%,transparent 65%);transform:translateX(-120%);animation:ntfG 1.4s .35s ease forwards}
.ntf .ni{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,#ffe27a,#e0a800);color:#3a2a00;box-shadow:0 0 0 0 #ffd54a88;animation:ntfP 1.6s .5s ease-out 2}
.ntf .ni svg{width:23px;height:23px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.ntf .nx{flex:1;min-width:0}.ntf .nx b{display:block;font-size:14px;line-height:1.2}.ntf .nx small{display:block;font-size:11.5px;opacity:.8;margin-top:2px}
.ntf .nb{flex:none;display:flex;gap:6px}.ntf .nb button{padding:7px 12px;border-radius:10px;font-weight:800;font-size:12.5px;border:1px solid #ffffff40;background:#ffffff1c;color:#fff}.ntf .nb button.ok{background:linear-gradient(180deg,#3fbf62,#1f8f43);border-color:#8be8a5}.ntf .nb button:active{transform:scale(.94)}
.ntf .nt{position:absolute;left:0;bottom:0;height:3px;background:#ffd54a;transform-origin:left;animation:ntfT linear forwards}
@keyframes ntfIn{from{transform:translateY(-130%) scale(.92);opacity:0}to{transform:none;opacity:1}}@keyframes ntfOut{to{transform:translateY(-130%);opacity:0}}@keyframes ntfG{to{transform:translateX(120%)}}@keyframes ntfP{0%{box-shadow:0 0 0 0 #ffd54aaa}100%{box-shadow:0 0 0 14px #ffd54a00}}@keyframes ntfT{from{transform:scaleX(1)}to{transform:scaleX(0)}}`;document.head.appendChild(st)})();
function NTF(o){let h=document.getElementById("ntfs");if(!h){h=document.createElement("div");h.id="ntfs";document.body.appendChild(h)}
 if(o.key)h.querySelectorAll('.ntf[data-k="'+o.key+'"]').forEach(x=>x.remove());
 const e=document.createElement("div");e.className="ntf";if(o.key)e.dataset.k=o.key;
 e.innerHTML=`<span class="ni">${NTFI[o.ic]||NTFI.ok}</span><div class="nx"><b>${esc(o.t||"")}</b>${o.s?`<small>${esc(o.s)}</small>`:""}</div>${o.btns&&o.btns.length?'<div class="nb"></div>':""}`;
 const ms=o.ms||(o.btns&&o.btns.length?60000:3200);let tm=0;
 const rm=()=>{clearTimeout(tm);if(!e.isConnected)return;e.classList.add("out");window.setTimeout(()=>e.remove(),340)};
 (o.btns||[]).forEach(b=>{const x=document.createElement("button");x.textContent=b.l;if(b.c)x.className=b.c;x.onclick=ev=>{ev.stopPropagation();sfx("tikla");rm();try{b.fn&&b.fn()}catch(er){__ce(er)}};e.querySelector(".nb").appendChild(x)});
 const t=document.createElement("i");t.className="nt";t.style.animationDuration=ms+"ms";e.appendChild(t);
 h.appendChild(e);sfx(o.snd||"sira");tm=window.setTimeout(rm,ms);if(!(o.btns&&o.btns.length))e.onclick=rm;return rm}
window.NTF=NTF;
const FRSEEN={};
function frIncoming(f,force){if(!f||f.rel!=="in"||(FRSEEN[f.id]&&!force))return;FRSEEN[f.id]=1;
 NTF({key:"fr"+f.id,ic:"fr",t:f.nick+" arkadaşlık isteği gönderdi",s:"Kabul edersen arkadaş listene eklenecek",btns:[{l:"Reddet",fn:async()=>{try{await SBX().friendRespond(f.id,false);FR.t=0}catch(e){toast(String(e&&e.message||e))}}},{l:"Kabul Et",c:"ok",fn:async()=>{try{await SBX().friendRespond(f.id,true);FR.t=0;frAccNotify(f.id);NTF({ic:"ok",t:f.nick+" ile arkadaş oldunuz",snd:"ok"})}catch(e){toast(String(e&&e.message||e))}}}]})}
async function frNotifyPeer(nick,o0){try{await frLoad(true);const nw=FR.list.filter(x=>x.rel=="out"&&!(o0||[]).includes(x.id)),f=String(nick)[0]=="#"?(nw.length==1?nw[0]:null):FR.list.find(x=>x.nick.toLowerCase()===String(nick).toLowerCase()&&x.rel=="out");if(!f)return;API.room=API.room||await FA_SRV.use("room");await API.room.haber(f.id)}catch(e){__ce(e)}}
async function frAccNotify(id){try{API.room=API.room||await FA_SRV.use("room");await API.room.haber(id)}catch(e){__ce(e)}}
async function frPollIn(){try{blkSync();if(!SBX()||!INV)return;if(OL.on||menu().style.display=="none")return;const l=await frLoad();Object.keys(FRSEEN).forEach(k=>{if(!l.some(f=>f.id===k&&f.rel=="in"))delete FRSEEN[k]});l.filter(f=>f.rel=="in").forEach(f=>frIncoming(f))}catch(e){__ce(e)}}
// istek ve kabuller kişisel kanaldan anında gelir (frq, fra); bu yoklama yedektir
LOOP(()=>{agAcik()&&frPollIn()},60000);window.setTimeout(frPollIn,4000);document.addEventListener("visibilitychange",()=>{if(!document.hidden)window.setTimeout(frPollIn,1200)});
// kişisel bildirimler (davet, davet yanıtı, arkadaşlık): kanala yalnızca sunucu yazar, gönderenin kimliğini de o koyar
function invStop(){const i=INV;INV=null;if(i&&i.rm){try{i.rm.leave()}catch(e){__ce(e)}}}
async function invStart(){if(INV||!SBX())return;const me=INV={};try{const s=await SBX().session();if(!s){if(INV===me)INV=null;return}me.id=s.user.id;const R=await FA_SRV.use("room");const rm=R&&await R.kisi(invMsg);if(INV!==me){rm&&rm.leave();return}if(!rm){INV=null;return}INV={rm,id:rm.id}}catch(e){if(INV===me)INV=null}}
const invReply=(oda,ok,why)=>FA_SRV.use("room").then(R=>R.yanit(oda,ok,why)).catch(e=>__ce(e));
const inBusy=()=>menu().style.display=="none"||OL.on;
async function invMsg(d){if(!d||typeof d.by!="string")return;
 if(d.t=="fra"){const l=await frLoad(true);const f=l.find(x=>x.id===d.by&&x.rel=="friend");if(f)NTF({ic:"ok",t:f.nick+" ile arkadaş oldunuz",s:"Arkadaşlık isteğin kabul edildi",snd:"ok"});return}
 if(d.t=="frq"){const l=await frLoad(true);frIncoming(l.find(x=>x.id===d.by&&x.rel=="in"),true);return}
 if(d.t=="inv"){await frLoad(true);const f=FR.list.find(x=>x.id===d.by&&x.rel=="friend");if(!f)return;const code=String(d.code||"");if(!/^[a-z0-9]{5}$/.test(code))return;
  if(inBusy())return invReply(d.oda,false,"busy");invModal(f,code,d.oda)}
 else if(d.t=="invr"){await frLoad();const f=FR.list.find(x=>x.id===d.by);NTF({ic:d.ok?"ok":"no",t:(f?f.nick:"Arkadaşın")+(d.ok?" daveti kabul etti":d.why=="busy"?" şu an oyunda":" davetini reddetti"),snd:d.ok?"ok":"tikla"})}}
function invModal(f,code,oda){if(INVM)try{INVM()}catch(e){__ce(e)}
 INVM=NTF({key:"inv",ic:"inv",t:f.nick+" seni oyuna davet ediyor",s:"Oda "+code.toUpperCase(),ms:60000,btns:[{l:"Reddet",fn:()=>{INVM=null;invReply(oda,false,"red")}},{l:"Kabul Et",c:"ok",fn:()=>{INVM=null;invReply(oda,true);RES={c:code,pw:""};open()}}]})}
// oyun içi "+ arkadaş ekle"
function frMarks(){const bar=$("bar");if(!bar||!OL.on||!SBX())return;frLoad();
 [...bar.children].forEach(c=>{const k=+c.dataset.k,n=String(NM[k]||"");let x=c.querySelector(".frb");const known=FR.list.some(f=>f.nick.toLowerCase()===n.toLowerCase());
  const want=k!=0&&!BOT[k]&&n&&!/\(Bot\)$/.test(n)&&!known;
  if(!want){if(x&&!x.classList.contains("ok"))x.remove();return}
  if(x&&x.dataset.n===n)return;if(x)x.remove();
  x=document.createElement("button");x.className="frb";x.dataset.n=n;x.innerHTML="<b>+</b>";x.setAttribute("aria-label","Arkadaş ekle");x.title="Arkadaş ekle";
  x.onclick=async e=>{e.stopPropagation();sfx("tikla");x.disabled=true;try{const r=await SBX().friendAdd(n);FR.t=0;await frLoad(true);NTF({ic:"ok",t:r=="accepted"?n+" ile arkadaş oldunuz":"Arkadaşlık isteği gönderildi",s:r=="accepted"?"":n+" kabul edince listene eklenecek",snd:"ok"});if(r!="accepted")frNotifyPeer(n);x.className="frb ok";x.innerHTML="<b>✓</b>";window.setTimeout(()=>{try{x.remove()}catch(e){__ce(e)}},1300)}catch(er){toast(String(er&&er.message||er));x.disabled=false}};
  c.appendChild(x)})}
LOOP(frMarks,1800);
window.setInterval(async()=>{if(document.hidden||INV&&INV.id===window.__au)return;const sb=SBX();if(!sb)return;try{const s=await sb.session();if(INV&&(!s||s.user.id!==INV.id))invStop();if(!INV&&s)invStart()}catch(e){__ce(e)}},8000);window.setTimeout(invStart,2500);
let DMS=0;
 async function devMsgs(){const sb=SBX();if(DMS||!sb||!sb.msgMine)return;let a=[];try{a=await sb.msgMine()}catch(e){__ce(e)}if(!a.length||DMS||$("menu").style.display=="none")return;DMS=1;const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>✉ Geliştiriciden bir mesaj var</b><div style="max-height:46vh;overflow:auto;margin:10px 0;text-align:left">${a.map(m=>`<p style="margin:8px 0;padding:10px 12px;border-radius:12px;background:#ffffff1a;font-size:14px;line-height:1.4">${esc(m.msg)}</p>`).join("")}</div><div class="tbn"><button class="sk">Tamam</button></div></div>`;document.body.appendChild(e);sfx("badge");e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove();sb.msgDone(a.map(m=>m.id)).catch(()=>{}).then(()=>{DMS=0})}}
 let ADMN=0,ADMS=null,ERRN=0;
 function hubPaint(){const N=ADMN+ERRN,bd=(b,n)=>{if(!b)return;const o=b.querySelector(".bdg");if(!n){if(o)o.remove();return}if(o)o.textContent=n;else{const i=document.createElement("i");i.className="bdg";i.textContent=n;b.appendChild(i)}};bd([...document.querySelectorAll("#menu button.mi")].find(x=>{const t=x.querySelector("b");return t&&t.textContent=="Bildirimler"}),N);document.querySelectorAll("#menu .ntb button").forEach(x=>{if(x.dataset.t=="e")bd(x,ERRN);else if(x.dataset.t=="r")bd(x,ADMN)})}
 function admPaint(){hubPaint();const b=document.querySelector('#menu button[data-adm="1"]');if(!b)return;const o=b.querySelector(".bdg"),N=ADMN+ERRN;if(!N){if(o)o.remove();return}if(o)o.textContent=N;else{const i=document.createElement("i");i.className="bdg";i.textContent=N;b.appendChild(i)}}
 async function admBadge(){try{if(localStorage.getItem("fa_adm")!=="1")return}catch(e){return}admPaint();if(ADMS)return;try{API.db=API.db||await FA_SRV.use("db");if(!API.db)return;ADMS=API.db.collection("reports").onSnapshot(sn=>{ADMN=new Set(sn.docs.map(d=>d.data().i)).size;admPaint()});API.db.collection("feedback").onSnapshot(sn=>{let sv=0;try{sv=+localStorage.getItem("fa_errseen")||0}catch(e){__ce(e)}ERRN=sn.docs.map(d=>d.data()).filter(d=>String(d.t||"").startsWith("[Otomatik]")&&(+new Date(d.ts)||d.ts||0)>sv).length;admPaint()})}catch(e){__ce(e)}}
 async function frBadge(){try{admBadge()}catch(e){__ce(e)}try{devMsgs()}catch(e){__ce(e)}const sb=SBX();if(!sb)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;try{dlgLogin()}catch(e){__ce(e)}rozBak(s.user.id);const l=await frLoad(true);if(Date.now()-KOT>3e5){KOT=Date.now();kupaOvertake();kupaSeason()}const n=l.filter(f=>f.rel=="in").length;const b=document.querySelector('#menu button[data-fr="1"]');if(b&&n&&!b.querySelector(".bdg")){const i=document.createElement("i");i.className="bdg";i.textContent=n;b.appendChild(i)}}

let FBR={};
// ---- KUPA SİSTEMİ ----
const TIERS=[["acemi","Acemi",0],["bronz","Bronz",1100],["gumus","Gümüş",1250],["altin","Altın",1400],["elmas","Elmas",1600],["efsane","Efsane",1800]];
const tierName=c=>(TIERS.find(t=>t[0]==c)||TIERS[0])[1];
const PAL={acemi:["#a8dcb0","#2f6b47"],bronz:["#f4b07a","#8a4b1f"],gumus:["#f7f9fc","#7d8794"],altin:["#ffe47f","#b3820b"],elmas:["#b5f0ff","#2a7fd1"],efsane:["#ff9fe3","#7a2cc8"],yesil:["#94f2ab","#1f8a4c"],mavi:["#93cdff","#1f5fb0"],turuncu:["#ffc884","#d1561f"],mor:["#dcb9ff","#6a2cb8"]};
const GL={trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 5H5v2a3 3 0 0 0 3 3M16 5h3v2a3 3 0 0 1-3 3M11 13h2v3h-2zM8 19h8v-2H8z"/>',flame:'<path d="M12 3c1 3.5 5 5.5 5 10.2a5 5 0 0 1-10 0c0-2 1-3.2 2-4.2 0 2 1 3 2 3 0-3-1-6 1-9z"/>',bolt:'<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',star:'<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',crown:'<path d="M4 18l-1-9 5 4 4-7 4 7 5-4-1 9zM4 20h16v1H4z"/>',gem:'<path d="M7 4h10l4 6-9 11L3 10zM3 10h18M9 4l-2 6 5 11 5-11-2-6"/>',shield:'<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/>',castle:'<path d="M4 20V8h3v2h2V8h6v2h2V8h3v12zM10 20v-5h4v5"/>',swords:'<path d="M5 4l8 8-2 2-8-8V4zM19 4l-8 8 2 2 8-8V4zM6 17l-2 2 2 1 2-2zM18 17l2 2-2 1-2-2z"/>'};
const BD={acemi:["Acemi","","acemi","castle"],ilk_oyun:["İlk Adım","İlk online maçını oyna","mavi","swords"],ilk_zafer:["İlk Zafer","Bir online maç kazan","yesil","trophy"],g10:["Fatih","10 galibiyet","yesil","t:10"],g50:["Komutan","50 galibiyet","altin","t:50"],g100:["Hükümdar","100 galibiyet","efsane","t:100"],o25:["Savaşçı","25 online maç","mavi","t:25"],o100:["Gazi","100 online maç","mor","t:100"],seri3:["Ateş Hattı","Üst üste 3 galibiyet","turuncu","flame"],seri5:["Durdurulamaz","Üst üste 5 galibiyet","turuncu","bolt"],bronz:["Bronz Lig","1100 kupaya ulaş","bronz","shield"],gumus:["Gümüş Lig","1250 kupaya ulaş","gumus","shield"],altin:["Altın Lig","1400 kupaya ulaş","altin","star"],elmas:["Elmas Lig","1600 kupaya ulaş","elmas","gem"],efsane:["Efsane Lig","1800 kupaya ulaş","efsane","crown"],sezon_katilim:["Sezon Katılımı","Bir sezonu oynayarak bitir","mavi","castle"],sezon_top10:["Sezon İlk 10","Sezonu ilk 10'da bitir","gumus","star"],sezon_top3:["Sezon İlk 3","Sezonu ilk 3'te bitir","altin","trophy"],sezon_sampiyon:["Sezon Şampiyonu","Sezonu 1. bitir","efsane","crown"]};
const SBD=[["altin","Altın Çağ",16,"#ffe27a","#9a5a06"],["kutup","Kutup Fırtınası",11,"#c4f1ff","#22669c"],["firtina","Fırtına",17,"#a9cbff","#27459a"],["deniz","Derin Sular",18,"#8feaf5","#0b6a8c"],["gece","Gece Avcısı",19,"#d3c0ff","#43298f"],["col","Çöl",20,"#ffd592","#a5521a"],["demir","Demir Arena",13,"#e4ebf2","#5a6672"],["ejder","Ejder Ateşi",14,"#ffb27a","#a3241a"],["fetih","Büyük Fetih",12,"#ff9d9d","#971d2a"],["anka","Sezon 1: Anka",15,"#ffd87a","#b8371a"]];
SBD.forEach(([k,n,a,c,d])=>{PAL["s_"+k]=[c,d];BD["set_"+k]=[n,n+" setini tamamla","s_"+k,"star",a]});
const BLIST=["ilk_oyun","ilk_zafer","g10","g50","g100","o25","o100","seri3","seri5","bronz","gumus","altin","elmas","efsane","sezon_katilim","sezon_top10","sezon_top3","sezon_sampiyon"];
let BU=0;
function badgeSvg(code,sz,lk){const d=BD[code]||BD.acemi,p=PAL[d[2]],id="bg"+(++BU),g=d[3];
 const gl=g.startsWith("t:")?`<text x="24" y="30" text-anchor="middle" font-size="${g.length>4?13:16}" font-weight="900" fill="#fff" stroke="${p[1]}" stroke-width=".7" font-family="Arial,sans-serif">${g.slice(2)}</text>`:`<g transform="translate(9 9.2) scale(1.25)" fill="#fff" stroke="${p[1]}" stroke-width=".5" stroke-linejoin="round" stroke-linecap="round">${GL[g]}</g>`;
 return`<svg class="bsv${lk?" lk":""}" viewBox="0 0 48 48" width="${sz}" height="${sz}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${p[0]}"/><stop offset="1" stop-color="${p[1]}"/></linearGradient><radialGradient id="${id}r" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="${p[0]}"/><stop offset="1" stop-color="${p[1]}"/></radialGradient></defs><circle cx="24" cy="24" r="23" fill="url(#${id})"/><circle cx="24" cy="24" r="23" fill="none" stroke="#0005" stroke-width="1"/><circle cx="24" cy="24" r="18" fill="url(#${id}r)" stroke="#fffa" stroke-width="1.4"/><path d="M9.5 20a15.5 15.5 0 0 1 29 0" fill="none" stroke="#fff7" stroke-width="1.6" stroke-linecap="round"/>${gl}</svg>`}
// Sezon adı yalnızca görünümdür: sunucudaki ilk SZP sezon "Sezon Öncesi", sonrası Sezon 1, 2, ...
// Sezon 1'in günü belli değilken sunucuda çok ileri bir tarih durur (v309): szBl(t) o zaman true döner, ekranda gün sayımı yerine "Çok yakında" yazar. SZE: vazgeçilen eski tarih
const SZP=1,SZE=Date.parse("2027-01-01T00:00:00+03:00"),szBl=t=>!t||t==SZE||t-Date.now()>120*864e5,szPre=n=>+n<=SZP,SZA=["","Anka"],szAd=k=>"Sezon "+k+(SZA[k]?": "+SZA[k]:""),szN=n=>szPre(n)?"Sezon Öncesi":szAd(n-SZP);
const kLeftK=(e,n)=>{const x=kLeft(e,n);return x=="bitiyor"?"bitiyor":x+" kaldı"},kLeft=(end,now)=>{let ms=Date.parse(end)-Date.parse(now);if(!(ms>0))return"bitiyor";const m=Math.floor(ms/6e4),d=Math.floor(m/1440),h=Math.floor(m%1440/60);return d>0?d+" gün "+h+" sa":h>0?h+" sa "+(m%60)+" dk":(m%60)+" dk"};
const kFail=(e,f)=>{const b=shell("Kupa Sistemi",String(e&&e.message||e||"Yüklenemedi"),btn("‹","Geri"));wire(b,[f||back])};
let MEID=null;const ME_ID=()=>MEID;
// ---- KARİYER (eski Kupa Vitrini, v5.63) ----
const VMT={acemi:["#46515e","#b4c1cf","#7d8a98","#eaf1f8","#38424d"],bronz:["#6a3210","#e59c64","#b26a34","#ffdcba","#56270b"],gumus:["#66717e","#e6ecf3","#a7b3c0","#ffffff","#56606c"],altin:["#966400","#ffd84f","#dfa012","#fff8cf","#855500"],elmas:["#1b57a5","#94e2ff","#469fe2","#f2fcff","#164a90"],efsane:["#561a99","#f38ae8","#a742d6","#ffe6fc","#43107c"]};
const VGL=Object.assign({},GL,{swords:'<path d="M4 3l3.6.6L17 14.300l-1.7 1.700L4.6 6.600z"/><path d="M20 3l-3.6.600L7 14.300l1.7 1.700L19.4 6.600z"/><path d="M13.2 17.600l4.4-4.4 1.2 1.2-1.6 1.6 3 3-1.2 1.2-3-3-1.6 1.600zM10.8 17.600l-4.4-4.4-1.2 1.2 1.6 1.6-3 3 1.2 1.2 3-3 1.6 1.600z"/>'});
const vGr=(id,m)=>`<linearGradient id="${id}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="${m[0]}"/><stop offset=".2" stop-color="${m[1]}"/><stop offset=".42" stop-color="${m[2]}"/><stop offset=".6" stop-color="${m[3]}"/><stop offset=".78" stop-color="${m[2]}"/><stop offset="1" stop-color="${m[4]}"/></linearGradient>`;
const vMir=s=>s+`<g transform="translate(200 0) scale(-1 1)">${s}</g>`;
const vLeaf=(cx,cy,r,a0,a1,n,f,st)=>{let o="";for(let i=0;i<n;i++){const a=(a0+(a1-a0)*i/(n-1))*Math.PI/180,x=cx+r*Math.cos(a),y=cy+r*Math.sin(a),d=a*180/Math.PI;for(const k of[-1,1])o+=`<path d="M0 0C4-7 12-8 19-3C13 3 6 5 0 0Z" fill="${f}" stroke="${st}" stroke-width=".8" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(d+90+k*38).toFixed(1)}) scale(${(1-.045*i).toFixed(2)})"/>`}return o};
// Lig kupası: her ligin gövdesi, kulpu ve süsü farklı çizilir
function cupSvg(t,cls){const m=VMT[t]||VMT.acemi,u="vc"+(++BU),g=`url(#${u})`,dk=m[4],hi=m[3],p=PAL[t]||PAL.acemi;
 const em=(k,s,y)=>`<g transform="translate(${100-12*s} ${y}) scale(${s})" fill="${dk}" fill-opacity=".62" stroke="${hi}" stroke-opacity=".75" stroke-width=".7" stroke-linejoin="round">${VGL[k]}</g>`;
 const hn=(d,w)=>vMir(`<path d="${d}" fill="none" stroke="${dk}" stroke-width="${w+2.5}" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${m[2]}" stroke-width="${w}" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${hi}" stroke-opacity=".7" stroke-width="${w*.28}" stroke-linecap="round"/>`);
 const gem=(x,y,r,c)=>`<path d="M${x} ${y-r}L${x+r} ${y}L${x} ${y+r}L${x-r} ${y}Z" fill="${c}" stroke="#fff" stroke-opacity=".8" stroke-width=".8"/><path d="M${x} ${y-r}L${x+r*.35} ${y}L${x} ${y+r}Z" fill="#fff" fill-opacity=".4"/>`;
 let back="",bowl,front="",top=40,rx=42;
 const std=`<path d="M58 40H142C142 88 128 117 100 122C72 117 58 88 58 40Z" fill="${g}"/><path d="M58 40H142C142 88 128 117 100 122C72 117 58 88 58 40Z" fill="url(#${u}s)"/><path d="M69 52C70 80 78 100 90 110C81 96 78 76 78 53Z" fill="#fff" fill-opacity=".5"/>`;
 if(t=="acemi"){top=56;rx=33;bowl=`<path d="M67 56H133C133 92 121 116 100 121C79 116 67 92 67 56Z" fill="${g}"/><path d="M67 56H133C133 92 121 116 100 121C79 116 67 92 67 56Z" fill="url(#${u}s)"/><path d="M76 66C77 88 83 102 92 110C85 98 83 82 83 67Z" fill="#fff" fill-opacity=".4"/>`;front=em("shield",1.6,68)}
 else if(t=="bronz"){back=hn("M60 52C34 50 34 84 68 92",7);bowl=std;front=em("swords",1.9,54)}
 else if(t=="gumus"){back=hn("M60 50C26 40 20 82 52 88C64 90 66 80 58 77",6.5);bowl=std;front=em("shield",2,52)+`<path d="M66 92C84 100 116 100 134 92" fill="none" stroke="${dk}" stroke-opacity=".5" stroke-width="2"/>`}
 else if(t=="altin"){back=vMir(vLeaf(100,92,74,122,206,8,m[1],dk))+hn("M60 50C30 38 24 84 66 94",7.5);bowl=std;front=em("star",2.1,50)+`<path d="M66 92C84 101 116 101 134 92" fill="none" stroke="${dk}" stroke-opacity=".5" stroke-width="2.4"/>`}
 else if(t=="elmas"){top=44;back=hn("M60 54L30 50L36 84L70 98",7);bowl=`<path d="M58 44H142L134 90L100 124L66 90Z" fill="${g}"/><path d="M58 44L82 44L78 86L66 90Z" fill="#fff" fill-opacity=".34"/><path d="M82 44H118L122 86L100 124L78 86Z" fill="${m[1]}" fill-opacity=".45"/><path d="M118 44H142L134 90L122 86Z" fill="${dk}" fill-opacity=".45"/><path d="M78 86L100 124L66 90Z" fill="${dk}" fill-opacity=".28"/><path d="M58 44L66 90L100 124L134 90L142 44M82 44L78 86L100 124L122 86L118 44M66 90L78 86H122L134 90" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1.1"/>`;front=`<g class="vfl"><path d="M84 12H116L126 23L100 42L74 23Z" fill="url(#${u}g)" stroke="#fff" stroke-width="1"/><path d="M74 23H126M84 12L92 23L100 42L108 23L116 12M92 23L100 12L108 23" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width=".9"/></g>`}
 else{back=vMir(`<path d="M64 74C40 74 14 56 6 22C22 34 34 38 46 40C34 32 28 22 26 10C38 26 52 34 64 42Z" fill="${g}" stroke="${dk}" stroke-width="1.4"/><path d="M64 92C44 94 24 84 14 66C30 74 48 72 64 68Z" fill="${m[2]}" stroke="${dk}" stroke-width="1.4"/><path d="M60 66C42 62 24 50 14 34M60 86C46 86 34 82 24 75" fill="none" stroke="${hi}" stroke-opacity=".8" stroke-width="1.4"/>`);bowl=std;front=em("flame",2.1,48)+`<path d="M64 88C84 98 116 98 136 88L133 96C115 105 85 105 67 96Z" fill="#ffd54a" stroke="#8a5a00" stroke-width=".8"/>`+gem(100,98.5,4.6,"#5ee0ff")+gem(83,96.5,3.4,"#fff")+gem(117,96.5,3.4,"#fff")+`<g class="vfl"><path d="M72 34L67 8L85 20L100 2L115 20L133 8L128 34C112 39 88 39 72 34Z" fill="url(#${u}k)" stroke="#8a5a00" stroke-width="1.2" stroke-linejoin="round"/><circle cx="67" cy="8" r="3.4" fill="#fff3b0" stroke="#8a5a00" stroke-width=".8"/><circle cx="100" cy="3.6" r="3.6" fill="#fff3b0" stroke="#8a5a00" stroke-width=".8"/><circle cx="133" cy="8" r="3.4" fill="#fff3b0" stroke="#8a5a00" stroke-width=".8"/>${gem(100,24,5,"#ff5fa8")}${gem(83,27,3.2,"#5ee0ff")}${gem(117,27,3.2,"#5ee0ff")}</g>`}
 const rim=t=="elmas"?`<path d="M58 44H142" stroke="#fff" stroke-width="2.4"/>`:`<ellipse cx="100" cy="${top}" rx="${rx}" ry="8.5" fill="${dk}"/><ellipse cx="100" cy="${top+1.5}" rx="${rx-5}" ry="5.6" fill="#0006"/><ellipse cx="100" cy="${top}" rx="${rx}" ry="8.5" fill="none" stroke="${g}" stroke-width="3.4"/><path d="M${100-rx} ${top}A${rx} 8.5 0 0 0 ${100+rx} ${top}" fill="none" stroke="${hi}" stroke-opacity=".9" stroke-width="1.2"/>`;
 return`<svg class="vcp ${cls||""}" viewBox="0 -2 200 204" aria-hidden="true"><defs>${vGr(u,m)}<linearGradient id="${u}s" x1="0" x2="0" y1="0" y2="1"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="${dk}" stop-opacity=".75"/></linearGradient><linearGradient id="${u}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4fdff"/><stop offset=".5" stop-color="#6fd3ff"/><stop offset="1" stop-color="#2a7fd1"/></linearGradient><linearGradient id="${u}k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0a0"/><stop offset="1" stop-color="#eaa511"/></linearGradient><linearGradient id="${u}b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#16202f"/><stop offset=".45" stop-color="#4a5c78"/><stop offset="1" stop-color="#0e1622"/></linearGradient></defs>${back}<path d="M92 118H108C108 132 111 142 118 154H82C89 142 92 132 92 118Z" fill="${g}"/><ellipse cx="100" cy="133" rx="14" ry="6" fill="${g}" stroke="${dk}" stroke-width=".9"/>${bowl}${rim}${front}<path d="M72 166L80 153H120L128 166Z" fill="${g}" stroke="${dk}" stroke-width=".8"/><path d="M80 153H120" stroke="${hi}" stroke-width="1.4"/><path d="M58 196L63 166H137L142 196Z" fill="url(#${u}b)"/><path d="M63 166H137" stroke="#8fa6c9" stroke-opacity=".7" stroke-width="1.4"/><path d="M58 196L63 166H137L142 196Z" fill="none" stroke="#0008" stroke-width="1"/><rect x="78" y="174" width="44" height="14" rx="2.5" fill="${g}" stroke="${dk}" stroke-width=".8"/><path d="M85 181H115" stroke="${dk}" stroke-opacity=".6" stroke-width="2.2" stroke-linecap="round"/></svg>`}
// Rozet: türüne göre biçim (zafer: kalkan, savaş: madalya, seri: yıldız patlaması, sezon: çelenk, lig: kupa)
const VKN={ilk_zafer:"z",g10:"z",g50:"z",g100:"z",ilk_oyun:"o",o25:"o",o100:"o",seri3:"s",seri5:"s",sezon_katilim:"n",sezon_top10:"n",sezon_top3:"n",sezon_sampiyon:"n"};
// set rozeti: setin avatarı, kesme taşlı sekizgen madalyonda
function setMed(d,cls){const p=PAL[d[2]],u="vs"+(++BU),pt=(r,o,n)=>Array.from({length:n},(_,i)=>{const a=(i+o)*2*Math.PI/n-Math.PI/2;return(50+r*Math.cos(a)).toFixed(1)+" "+(48+r*Math.sin(a)).toFixed(1)}),z=(L)=>"M"+L.join("L")+"Z",A=pt(45,.5,8),B=pt(35.5,.5,8);
 let f="";for(let i=0;i<8;i++){const j=(i+1)%8;f+=`<path d="M${A[i]}L${A[j]}L${B[j]}L${B[i]}Z" fill="${["#fff","#000","#000","#000","#000","#fff","#fff","#fff"][i]}" fill-opacity="${[.12,.1,.28,.42,.34,.05,.32,.5][i]}"/>`}
 const w=[-1,1].map(k=>`<g transform="translate(50 0) scale(${k} 1)">${[[33,72,20,-18],[36,82,24,2],[30,92,24,20]].map(([x,y,l,a],i)=>`<path d="M0 0C${l*.35}-7 ${l*.8}-6 ${l} 0C${l*.8} 5 ${l*.35} 5 0 0Z" fill="${i==1?p[0]:p[1]}" stroke="#0007" stroke-width=".8" transform="translate(${x-14} ${y}) rotate(${a})"/>`).join("")}</g>`).join("");
 return`<svg class="vmd ${cls||""}" viewBox="0 0 100 108" aria-hidden="true"><defs><linearGradient id="${u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="${p[0]}"/><stop offset="1" stop-color="${p[1]}"/></linearGradient><radialGradient id="${u}b" cy=".35" r=".8"><stop offset="0" stop-color="${p[1]}"/><stop offset="1" stop-color="#08121f"/></radialGradient></defs>${w}<path d="${z(A)}" fill="url(#${u})" stroke="#0009" stroke-width="1.200" stroke-linejoin="round"/>${f}<path d="${z(B)}" fill="url(#${u}b)" stroke="#fff" stroke-opacity=".6" stroke-width="1"/><svg x="20.500" y="18.500" width="59" height="59" viewBox="0 0 64 64">${avSvg(d[4],64)}</svg><g transform="translate(50 91)"><path d="M-9 0L-4.500-6H4.500L9 0L0 10Z" fill="${p[0]}" stroke="#0008" stroke-width="1"/><path d="M-4 0H4L0 10ZM-9 0L-4.500-6L-4 0Z" fill="#fff" fill-opacity=".45"/></g></svg>`}
function medSvg(code,cls){const d=BD[code]||BD.acemi,k=VKN[code];if(d[4]!=null)return setMed(d,cls);if(!k)return cupSvg(code,cls);const p=PAL[d[2]],u="vm"+(++BU),g=d[3];
 const f=`url(#${u})`,ri=`url(#${u}r)`,rb=(x,a)=>`<path d="M${x-9} 62L${x+9} 62L${x+9} 104L${x} 96L${x-9} 104Z" fill="${p[1]}" stroke="#0005" stroke-width="1" transform="rotate(${a} ${x} 62)"/><path d="M${x-3} 62h6v36l-3-2-3 2z" fill="${p[0]}" fill-opacity=".75" transform="rotate(${a} ${x} 62)"/>`;
 let sh="",cy=50;
 if(k=="z"){const o="M50 6L88 18V50C88 76 70 92 50 100C30 92 12 76 12 50V18Z",i="M50 16L79 25V50C79 70 66 83 50 90C34 83 21 70 21 50V25Z";sh=`<path d="${o}" fill="${ri}" stroke="#0006" stroke-width="1.2"/><path d="${i}" fill="${f}" stroke="#fff" stroke-opacity=".55" stroke-width="1.3"/><path d="M50 16L79 25V50C79 54 78.4 58 77.3 61C60 50 38 46 21.5 56C21.2 54 21 52 21 50V25Z" fill="#fff" fill-opacity=".17"/>`;cy=52}
 else if(k=="o"){sh=rb(33,16)+rb(67,-16)+`<circle cx="50" cy="46" r="38" fill="${ri}" stroke="#0006" stroke-width="1.2"/><circle cx="50" cy="46" r="29.5" fill="${f}" stroke="#fff" stroke-opacity=".55" stroke-width="1.3"/><path d="M21.5 41a29.5 29.5 0 0 1 57 0C62 34 38 34 21.5 41Z" fill="#fff" fill-opacity=".2"/>`;cy=46}
 else if(k=="s"){let q="";for(let i=0;i<24;i++){const r=i%2?37:47,a=i*Math.PI/12-Math.PI/2;q+=(i?"L":"M")+(50+r*Math.cos(a)).toFixed(1)+" "+(52+r*Math.sin(a)).toFixed(1)}sh=`<path d="${q}Z" fill="${ri}" stroke="#0006" stroke-width="1.2" stroke-linejoin="round"/><circle cx="50" cy="52" r="29.5" fill="${f}" stroke="#fff" stroke-opacity=".55" stroke-width="1.3"/><path d="M21.5 47a29.5 29.5 0 0 1 57 0C62 40 38 40 21.5 47Z" fill="#fff" fill-opacity=".2"/>`;cy=52}
 else{const l=`<g transform="translate(-50 -40)">${vLeaf(100,92,40,100,232,7,p[0],p[1])}</g>`;sh=l+`<g transform="translate(100 0) scale(-1 1)">${l}</g><circle cx="50" cy="50" r="30" fill="${ri}" stroke="#0006" stroke-width="1.2"/><circle cx="50" cy="50" r="23.5" fill="${f}" stroke="#fff" stroke-opacity=".55" stroke-width="1.3"/>`;cy=50}
 const s=k=="n"?1.45:1.9;
 const gl=g.startsWith("t:")?`<text x="50" y="${cy+(g.length>4?8.5:10)}" text-anchor="middle" font-size="${g.length>4?24:30}" font-weight="900" fill="#fff" stroke="${p[1]}" stroke-width="3" paint-order="stroke" font-family="inherit">${g.slice(2)}</text>`:`<g transform="translate(${50-12*s} ${cy-12*s}) scale(${s})" fill="#fff" stroke="${p[1]}" stroke-width=".6" stroke-linejoin="round" stroke-linecap="round">${VGL[g]}</g>`;
 return`<svg class="vmd ${cls||""}" viewBox="0 0 100 108" aria-hidden="true"><defs><linearGradient id="${u}r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="${p[0]}"/><stop offset=".55" stop-color="${p[1]}"/><stop offset=".8" stop-color="${p[0]}"/><stop offset="1" stop-color="${p[1]}"/></linearGradient><radialGradient id="${u}" cx=".4" cy=".25" r=".95"><stop offset="0" stop-color="${p[0]}"/><stop offset=".55" stop-color="${p[1]}"/><stop offset="1" stop-color="#0b1626"/></radialGradient></defs>${sh}${gl}</svg>`}
const VTG=[["Zafer",["ilk_zafer","g10","g50","g100"]],["Savaş",["ilk_oyun","o25","o100"]],["Seri",["seri3","seri5"]],["Ligler",["bronz","gumus","altin","elmas","efsane"]]];
const VSZ=["sezon_sampiyon","sezon_top3","sezon_top10","sezon_katilim"];
const VLK='<svg class="vlk" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10V8a5 5 0 0 1 10 0v2" fill="none" stroke="currentColor" stroke-width="2.4"/><rect x="5" y="10" width="14" height="10" rx="2.5" fill="currentColor"/></svg>';
// Rozet ilerlemesi: [değer, hedef, birim]; sezon rozetlerinde yoktur
const vPrg=(k,c)=>{if(k.startsWith("set_")){const x=SETS.find(y=>"set_"+y.id==k);return c.__me&&x?[stN(x),x.it.length,"parça"]:null}const n=(BD[k]||["","","",""])[3];if(k=="ilk_oyun")return[c.games,1,"maç"];if(k=="ilk_zafer")return[c.wins,1,"galibiyet"];if(k[0]=="g"&&n.startsWith("t:"))return[c.wins,+n.slice(2),"galibiyet"];if(k[0]=="o"&&n.startsWith("t:"))return[c.games,+n.slice(2),"maç"];if(k=="seri3"||k=="seri5")return[c.best_streak,+k.slice(4),"galibiyet"];const t=TIERS.find(x=>x[0]==k);return t?[c.best_cups,t[2],"kupa",1000]:null};
const vRat=(k,c)=>{const p=vPrg(k,c);if(!p)return 0;const b=p[3]||0;return Math.max(0,Math.min(1,((+p[0]||0)-b)/(p[1]-b)))};
const vBar=r=>`<i class="vbr"><i style="transform:scaleX(${r.toFixed(3)})"></i></i>`;
const vBurst=r=>{const e=document.createElement("div");e.className="vbu";e.style.left=r.left+r.width/2+"px";e.style.top=r.top+r.height/2+"px";for(let i=0;i<12;i++){const a=i*Math.PI/6+Math.random()*.4,d=46+Math.random()*54;e.innerHTML+=`<i style="--x:${Math.round(Math.cos(a)*d)}px;--y:${Math.round(Math.sin(a)*d-26)}px;animation-delay:${i*14}ms">${GC(18)}</i>`}document.body.appendChild(e);setTimeout(()=>e.remove(),1100)};
async function vitrinScreen(u,ctx,t0){
 shell("Kariyer","Yükleniyor…","");
 if(u){if(!(await frAuth()))return}
 else{let s0=null;const sb=SBX();try{s0=sb&&await sb.session()}catch(e){__ce(e)}if(!s0){if(!(await frAuth()))return;try{s0=await SBX().session()}catch(e){__ce(e)}}if(s0)MEID=s0.user.id}
 try{await looksLoad([u||ME_ID()].filter(Boolean))}catch(e){__ce(e)}
 const bk=()=>typeof ctx=="function"?ctx():ctx=="fr"?friendsScreen(null):ctx=="pf"?profileScreen():back();
 let c,rw=null;try{[c,rw]=u?[await SBX().playerCard(u),null]:await Promise.all([SBX().myStats(),SBX().badgeRewards?SBX().badgeRewards():null])}catch(e){return kFail(e,bk)}
 if(!c)return kFail("Oyuncu bulunamadı.",bk);if(!u)kCache(c);
 // ödüller sunucudan gelir (badge_rewards); fonksiyon yoksa ödül bölümü hiç görünmez
 const PZ=rw&&rw.prizes||{},taken=new Set(rw&&rw.claimed||[]);
 if(!u||u===ME_ID())c.__me=1;const oth=!!u&&u!==ME_ID(),bg=c.badges||[],have=new Set(bg.filter(x=>!x.season).map(x=>x.code)),ss=bg.filter(x=>x.season>0);
 const ti=Math.max(0,TIERS.findIndex(t=>t[0]==c.tier)),nx=TIERS[ti+1],cur=TIERS[ti];
 const lo=cur[2]||1000,pg=nx?Math.max(0,Math.min(1,(c.cups-lo)/(nx[2]-lo))):1,wr=c.games?Math.round(c.wins/c.games*100):0;
 const STG=SBD.map(x=>"set_"+x[0]).filter(k=>have.has(k)||(v300()||PZ.set_altin)&&(k!="set_anka"||!CAT||szSt()!="bitti")),TG=STG.length?[...VTG,["Setler",STG.slice(0,5)],["",STG.slice(5)]].filter(g=>g[1].length):VTG;
 const all=TG.flatMap(g=>g[1]),own=all.filter(k=>have.has(k)).length,got=t=>t==0||t<=ti||have.has(TIERS[t][0])||c.best_cups>=TIERS[t][2];
 const goal=all.filter(k=>!have.has(k)).sort((a,b)=>vRat(b,c)-vRat(a,c))[0]||null;
 const wait=(k,n)=>!!PZ[k]&&!taken.has(k+":"+(n||0))&&(n?ss.some(x=>x.code==k&&x.season==n):have.has(k));
 const pend=()=>[...all.filter(k=>wait(k)).map(k=>[k,0]),...ss.filter(x=>wait(x.code,x.season)).map(x=>[x.code,x.season])];
 const prz=k=>PZ[k]?`<div class="vpz"><span>${GC(16)}<b>${num(PZ[k][0])}</b></span><span><i>TP</i><b>${num(PZ[k][1])}</b></span></div>`:"";
 // son girişten beri kazanılan rozetler "Yeni" etiketi alır (yalnızca bu cihazda tutulur)
 let fresh=new Set();if(!oth){try{const k="fa_vsn_"+ME_ID(),o=JSON.parse(localStorage.getItem(k)||"null"),now=[...have,...ss.map(x=>x.code+x.season)];if(o)fresh=new Set(now.filter(x=>!o.includes(x)));localStorage.setItem(k,JSON.stringify(now))}catch(e){__ce(e)}}
 const calm=matchMedia("(prefers-reduced-motion:reduce)").matches||document.body.classList.contains("lite2");
 const num=n=>n==null?"–":Number(n).toLocaleString("tr-TR");
 const b=shell("Kariyer","",`<div class="vx"><div class="vxh"><span></span><div class="vxt" role="tablist"><button type="button" role="tab" data-t="lig">Lig</button><button type="button" role="tab" data-t="roz">Rozetler<em></em></button><button type="button" role="tab" data-t="sez">Sezon<em></em></button></div><div class="vxe"></div></div><div class="vxb"></div></div>${btn("‹","Geri")}`);
 b.parentNode.classList.add("wd");wire(b,[bk]);
 const X=b.querySelector(".vxb"),R=()=>rankScreen(u?"g":"f",()=>vitrinScreen(u,ctx,tab));
 const head=()=>{const e=b.querySelector(".vxe"),l=pend(),n0=l.filter(x=>!x[1]).length,em=(t,v,al)=>{const m=b.querySelector(`.vxt [data-t="${t}"] em`);m.textContent=v;m.className=al?"al":"";m.hidden=!v};
  em("roz",n0||own+"/"+all.length,n0>0);em("sez",l.length-n0||"",true);
  if(oth){e.innerHTML='<button type="button" class="vxm">Bildir / Engelle</button>';e.firstChild.onclick=()=>{sfx("tikla");window.pMod(u,c.nick)}}
  else if(l.length>1){e.innerHTML=`<button type="button" class="vxa">Tümünü Al ${GC(15)}<b>${num(l.reduce((a,x)=>a+PZ[x[0]][0],0))}</b></button>`;e.firstChild.onclick=()=>claim(null,0,e.firstChild)}
  else e.innerHTML="<b>Kariyer</b>"};
 let busy=false,tab="lig",sel=null;
 async function claim(k,n,el){if(busy)return;busy=true;sfx("tikla");if(el)el.disabled=true;
  try{const r=await SBX().claimBadges(k,n);
   if(r&&r.frozen)toast("Yönetici modunda ödül alınamaz");
   else{const box=el&&el.getBoundingClientRect();(k?[[k,n]]:pend()).forEach(x=>taken.add(x[0]+":"+x[1]));ROS++;pfSet(ME_ID(),{k:rozSay(c,{prizes:PZ,claimed:[...taken]})});
    if(r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}if(r.xp!=null)xpSet(r.xp);
    if(r.n>0){if(box&&!calm)vBurst(box);NTF({ic:"ok",t:`+${num(r.added)} altın · +${num(r.xp_added)} TP`,s:k?BD[k][0]:"Rozet ödülleri hesabına eklendi",snd:"badge"});if(r.up)setTimeout(()=>lvUp(r.level,r.reward),1500)}
    if(b.isConnected){head();open(tab,tab=="roz"?sel:undefined)}}
  }catch(e){toast(String(e&&e.message||e))}
  busy=false;if(el&&el.isConnected)el.disabled=false}
 const who=`<div class="vwo">${avH(LOOK[u||ME_ID()]||(oth?null:lkSelf()),38,c.nick)}<div><b>${esc(c.nick)}</b>${unL(u||ME_ID())||`<small>${tierName(c.tier)} Lig</small>`}</div></div>`;
 const tabs={
 lig(){
  X.innerHTML=`<div class="vlg"><div class="vli">${who}<div class="vcu"><b id="vcn">${num(c.cups)}</b><small>kupa</small></div>${vBar(pg)}<small class="vnx">${nx?`${nx[1]} Lig için <b>${num(Math.max(0,nx[2]-c.cups))}</b> kupa kaldı`:"En üst ligdesin"}</small><button type="button" class="vrk"><span>${c.rank?`<b>${num(c.rank)}.</b> sıradasın`:"Sıralama"}</span></button></div><div class="vst"><i class="vry"></i><i class="vgw"></i><div class="vtp"></div><i class="vpd"></i><div class="vcs"></div></div><div class="vlr"><div class="vtl"><div class="vwr"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="27"/><circle cx="32" cy="32" r="27" pathLength="100" stroke-dasharray="${wr} 100" transform="rotate(-90 32 32)"${wr?"":' style="opacity:0"'}/></svg><b>%${wr}</b><small>Kazanma</small></div><div><b>${num(c.games)}</b><small>Maç</small></div><div><b>${num(c.wins)}</b><small>Galibiyet</small></div><div><b>${num(c.best_streak)}</b><small>En iyi seri</small></div><div><b>${num(c.best_cups)}</b><small>Rekor kupa</small></div></div>${goal&&!oth?`<button type="button" class="vgo"><span class="vgi">${medSvg(goal)}</span><span class="vgt"><small>Sıradaki rozet</small><b>${BD[goal][0]}</b>${vBar(vRat(goal,c))}</span>${PZ[goal]?`<span class="vgz">${GC(15)}<b>${num(PZ[goal][0])}</b></span>`:""}</button>`:""}</div><div class="vpt"><i class="vln"><i style="transform:scaleX(${nx?((ti+pg+.5)/TIERS.length).toFixed(3):1})"></i></i>${TIERS.map((t,i)=>`<button type="button" data-i="${i}" class="${got(i)?"":"lk"}" aria-label="${t[1]} Lig"><span>${cupSvg(t[0])}</span><b>${t[1]}</b><small>${i?num(t[2]):"Başlangıç"}</small></button>`).join("")}</div></div>`;
  if(oth){const e=X.querySelector(".vnx");if(!nx)e.textContent="En üst ligde";const r=X.querySelector(".vrk span");if(c.rank)r.innerHTML=`<b>${num(c.rank)}.</b> sırada`}
  const st=X.querySelector(".vst"),show=(i,an)=>{const t=TIERS[i],ok=got(i),p=PAL[t[0]];st.style.setProperty("--c1",p[0]);st.style.setProperty("--c2",p[1]);st.classList.toggle("lk",!ok);X.querySelectorAll(".vpt button").forEach((x,j)=>x.classList.toggle("on",j==i));
   st.querySelector(".vtp").innerHTML=`<div class="${an?"vpo":""}">${cupSvg(t[0])}${ok?"":VLK}</div>`;
   st.querySelector(".vcs").innerHTML=`<b>${t[1]} Lig</b><small>${i==ti?(oth?"Şu anki ligi":"Şu anki ligin"):ok?"Kazanıldı":oth?num(t[2])+" kupa":num(t[2]-c.cups)+" kupa kaldı"}</small>`};
  show(ti,true);
  X.querySelectorAll(".vpt button").forEach(x=>x.onclick=()=>{sfx("tikla");show(+x.dataset.i,true)});
  X.querySelector(".vrk").onclick=()=>{sfx("tikla");R()};
  {const g=X.querySelector(".vgo");if(g)g.onclick=()=>{sfx("tikla");open("roz",goal)}}
  if(!calm&&!tabs.cnt&&c.cups>0){tabs.cnt=1;const e=X.querySelector("#vcn"),t0=performance.now(),f=t=>{if(!e.isConnected)return;const k=Math.min(1,(t-t0)/800);setTxt(e,num(Math.round(c.cups*(1-Math.pow(1-k,3)))));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
 },
 roz(a){
  sel=a||[...fresh].find(k=>all.includes(k))||all.find(k=>wait(k))||(oth?all.find(k=>have.has(k)):goal)||all[0];
  X.innerHTML=`<div class="vrz"><div class="vdt"></div><div class="vsh">${TG.map(([n,l])=>`<section${/^set_/.test(l[0])?' class="sts"':""}>${n?`<h4>${n}<em>${(n=="Setler"?STG:l).filter(k=>have.has(k)).length}/${(n=="Setler"?STG:l).length}</em></h4>`:""}<div class="vrw">${l.map(k=>{const ok=have.has(k);return`<button type="button" data-k="${k}" class="${ok?"":"lk"}"><span>${medSvg(k)}${wait(k)?'<em class="vyn al">Ödül</em>':fresh.has(k)?'<em class="vyn">Yeni</em>':""}</span><b>${BD[k][0]}</b>${ok?"":vBar(vRat(k,c))}</button>`}).join("")}</div></section>`).join("")}</div></div>`;
  const D=X.querySelector(".vdt"),show=k=>{sel=k;const d=BD[k],ok=have.has(k),w=wait(k),p=vPrg(k,c),pl=PAL[d[2]];D.style.setProperty("--c1",pl[0]);D.style.setProperty("--c2",pl[1]);D.classList.toggle("lk",!ok);X.querySelectorAll(".vrw button").forEach(x=>x.classList.toggle("on",x.dataset.k==k));
   D.innerHTML=`<i class="vgw"></i><div class="vpo">${medSvg(k)}${ok?"":VLK}</div><b>${d[0]}</b><p>${d[1]}</p>${prz(k)}${w?'<button type="button" class="vcl">Ödülü Al</button>':ok?`<span class="vok">${PZ[k]?"Ödül alındı":"Kazanıldı"}</span>`:p?`${vBar(vRat(k,c))}<small>${num(Math.min(p[0]||0,p[1]))} / ${num(p[1])} ${p[2]}</small>`:""}`;const q=D.querySelector(".vcl");if(q)q.onclick=()=>claim(k,0,q)};
  show(sel);X.querySelectorAll(".vrw button").forEach(x=>x.onclick=()=>{sfx("tikla");show(x.dataset.k)});
  const o=X.querySelector(".vrw .on"),h=X.querySelector(".vsh");if(o&&o.offsetTop+o.offsetHeight>h.clientHeight)h.scrollTop=o.closest("section").offsetTop-6
 },
 sez(){
  const r=+c.rank||0,q=!c.games?-1:r==1?0:r&&r<=3?1:r&&r<=10?2:3,past=[...new Set(ss.map(x=>x.season))].sort((a,b)=>b-a);
  X.innerHTML=`<div class="vsz"><div class="vsn"><small>${szPre(c.season)&&!szBl(Date.parse(c.season_end))?szAd(1)+" yaklaşıyor":"Devam eden"}</small><b>${szN(c.season)}</b><div class="vcd">${szPre(c.season)&&szBl(Date.parse(c.season_end))?szAd(1)+"<br><small style=\"margin:0\">Çok yakında</small>":kLeft(c.season_end,c.now)+(Date.parse(c.season_end)>Date.parse(c.now)?"<small>kaldı</small>":"")}</div><p>${oth?(r?`${num(r)}. sırada`:"Henüz sıralamada değil"):q<0?"Katılmak için bir online maç oyna":r?`${num(r)}. sıradasın`:"Henüz sıralamada değilsin"}</p><button type="button" class="vrk"><span>Sıralama</span></button></div><div class="vsr"><h4>Sezon sonu rozetleri</h4><div class="vsl">${VSZ.map((k,i)=>`<div class="${i==q?"on":""}"><span>${medSvg(k)}</span><b>${["Şampiyon","İlk 3","İlk 10","Katılım"][i]}</b><small>${i==q?(oth?"Şu anki yeri":"Şu anki yerin"):["1. sıra","2-3. sıra","4-10. sıra","Sezonu bitir"][i]}</small>${prz(k)}</div>`).join("")}</div><h4>Geçmiş sezonlar</h4>${past.length?`<div class="vps">${past.map(n=>`<div><b>${szN(n)}</b>${ss.filter(x=>x.season==n).sort((a,b)=>VSZ.indexOf(a.code)-VSZ.indexOf(b.code)).map(x=>{const w=wait(x.code,x.season);return`<button type="button" data-k="${esc(x.code)}" data-n="${+x.season}"${w?"":" disabled"} aria-label="${esc((BD[x.code]||[""])[0])}">${medSvg(x.code)}${w?'<em class="vyn al">Ödül</em>':fresh.has(x.code+x.season)?'<em class="vyn">Yeni</em>':""}</button>`}).join("")}</div>`).join("")}</div>`:`<div class="vem">${oth?"Tamamlanmış sezonu yok":"İlk sezon rozetin sezon bitince burada yer alacak"}</div>`}</div></div>`;
  X.querySelector(".vrk").onclick=()=>{sfx("tikla");R()};
  X.querySelectorAll(".vps button").forEach(x=>x.onclick=()=>claim(x.dataset.k,+x.dataset.n,x))
 }};
 const open=(t,a)=>{tab=t;b.querySelectorAll(".vxt button").forEach(x=>{const on=x.dataset.t==t;x.classList.toggle("on",on);x.setAttribute("aria-selected",on)});tabs[t](a)};
 b.querySelectorAll(".vxt button").forEach(x=>x.onclick=()=>{sfx("tikla");open(x.dataset.t)});
 head();if(t0)open(t0);else if([...fresh].some(k=>all.includes(k))){sfx("badge");open("roz")}else open("lig")}
async function rankScreen(tab,ctx){
 shell("Sıralama","Yükleniyor…","");if(!(await frAuth()))return;tab=tab||"f";
 const bk=()=>typeof ctx=="function"?ctx():ctx=="fr"?friendsScreen(null):ctx=="pf"?profileScreen():back(),me2=()=>rankScreen(tab,ctx);
 let D;try{D=tab=="f"?await SBX().friendBoard():await SBX().seasonBoard()}catch(e){return kFail(e,bk)}
 try{await looksLoad([].concat((D.rows||[]).map(r=>r.id),(D.top||[]).map(r=>r.id),D.me?[D.me.id]:[]))}catch(e){__ce(e)}
 const me=ME.id,med=["🥇","🥈","🥉"];let rows=[],mine=null;
 if(tab=="f")rows=(D.rows||[]).map((r,i)=>Object.assign({rank:i+1},r));else{rows=D.top||[];if(D.me&&!rows.some(r=>r.id===me))mine=D.me}
 const row=r=>`<div class="rk1${r.id===me?" me":""}${ktOf(r.id)?" hk":""}" data-u="${r.id}">${ktH(ktOf(r.id))}<span class="n">${med[r.rank-1]||r.rank}</span>${avH(LOOK[r.id],26,r.nick)}${badgeSvg(r.tier,26)}<b>${esc(r.nick)}${r.id===me?" (Sen)":""}${unL(r.id)}</b><span class="c">${r.cups}</span></div>`;
 const h=Math.max(90,($("menu").clientHeight||340)-185);
 let list=rows.length?rows.map(row).join(""):'<div class="pr2 em"><b>Sıralama henüz boş</b><small>İlk online maçı oynayan listeye girer</small></div>';
 if(mine)list+=(rows.length?'<div class="rk0">· · ·</div>':"")+row({rank:mine.rank||"–",id:me,nick:mine.nick,tier:mine.tier,cups:mine.cups});
 const b=shell("Sıralama","",`<div class="wt"><b>Sıralama</b><small>${szN(D.season)}${(e=>szPre(D.season)&&szBl(Date.parse(e))?"":" · "+kLeftK(e,D.now||(D.me&&D.me.now)))(D.season_end||(D.me&&D.me.season_end))}</small></div><div class="tabs"><button data-t="f" class="${tab=="f"?"on":""}">Arkadaşlar</button><button data-t="g" class="${tab=="g"?"on":""}">Genel Top 10</button></div><div class="pl" id="rkl" style="max-height:${h}px;overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y">${list}</div><div class="wr">${btn("🏆","Kariyerim")}${btn("‹","Geri")}</div>`);b.parentNode.classList.add("wd");
 b.querySelectorAll(".tabs button").forEach(x=>x.onclick=()=>{sfx("tikla");rankScreen(x.dataset.t,ctx)});
 ktSee(b);b.querySelectorAll(".rk1[data-u]").forEach(x=>x.onclick=()=>{sfx("tikla");vitrinScreen(x.dataset.u,me2)});
 wire(b,[()=>vitrinScreen(null,me2),bk])}
// maç sonucu
const kHtml=r=>{const up=r.tier!=r.tier0&&r.cups>r.before,sg=r.delta>0?"+":"";
 return`<div class="kc1">${badgeSvg(r.tier,36)}<span class="kd ${r.delta>0?"up":r.delta<0?"dn":""}">${sg}${r.delta}</span><span class="kt2"><b>${r.cups} Kupa</b><small>${up?"LİG ATLADIN · ":""}${tierName(r.tier).toLocaleUpperCase("tr")} LİG</small></span></div>`+
 ((r.bonus>0||r.streak>=2||r.left)?`<small class="kn">${r.left?"Oyundan ayrılma cezası":""}${r.bonus>0?"Bonus +"+r.bonus:""}${r.streak>=2?" · 🔥 "+r.streak+" galibiyet serisi":""}</small>`:"")+(r.capped?'<small class="kn">Günlük kupa sınırına ulaşıldı</small>':"")+
 ((r.badges&&r.badges.length)?`<div class="kb2">${r.badges.filter(k=>BD[k]).map(k=>badgeSvg(k,30)).join("")}</div><small class="kn kn2">Yeni rozet: ${r.badges.filter(k=>BD[k]).map(k=>BD[k][0]).join(", ")}</small>`:"")};
function kupaShow(r){try{walTier(r)}catch(e){__ce(e)}const en=document.querySelector(".ovl.end .enb");if(en&&!en.querySelector(".kc")){const d=document.createElement("div");d.className="kc";d.innerHTML=kHtml(r);en.insertBefore(d,en.querySelector(".eb"))}else toast("Kupa "+(r.delta>=0?"+":"")+r.delta+" · "+r.cups+" ("+tierName(r.tier)+")");try{kFx(r);const k=ssKey();const o=JSON.parse(localStorage.getItem(k)||"null");if(o)localStorage.setItem(k,JSON.stringify({s:o.s,c:r.cups,t:r.tier}))}catch(e){__ce(e)}}
const newMid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,10),MJ={};
async function mjTry(mid){const j=MJ[mid],sb=SBX();if(!j||j.ok||!sb||!sb.matchJoin)return;try{let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;await sb.matchJoin(mid,j.ids);j.ok=1}catch(e){__ce(e)}}
function mjoin(mid,ids){if(!mid||!ids||MJ[mid])return;mbAc(mid);const j=MJ[mid]={ids:ids.slice(),ok:0,t:Date.now()};let n=0;const run=async()=>{await mjTry(mid);if(!j.ok&&++n<15)window.setTimeout(run,20000)};run()}
async function kupaReport(mid,ids,gone){const sb=SBX();if(!sb||!sb.reportMatch||!mid||!ids)return;const rp=ids.length==4?sb.reportMatch4:sb.reportMatch;if(!rp)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s||!ids.includes(s.user.id))return;
 if(!MJ[mid])MJ[mid]={ids:ids.slice(),ok:0};await mjTry(mid);
 try{await rp.call(sb,mid,ids,gone||[])}catch(e){return}
 for(let i=0;i<14;i++){let r=null;try{r=await sb.matchResult(mid)}catch(e){__ce(e)}if(r){kupaShow(r);return}if(i==3||i==8)try{await rp.call(sb,mid,ids,gone||[])}catch(e){__ce(e)}await new Promise(x=>window.setTimeout(x,1500))}}
function kupaHost(w){if(!OL.on||OL.g||!H||!H.started||!ME.id)return;
 if(M4ON){if(w!==0&&w!==1)return;const seat=[ME.id,null,null,null],gone=[];RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by)seat[s]=sl.by});
  Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&g.s>=1&&g.s<=3){seat[g.s]=u;if(!g.el&&tesSun(u)!=1)gone.push(u)/* kalesi düşüp çıkan oyuncu kupada takımının sonucunu alır */}});
  if(seat.some(x=>!x)||new Set(seat).size<4)return;
  const W=[0,1,2,3].filter(s=>(s&1)==w),L=[0,1,2,3].filter(s=>(s&1)!=w),ids=W.concat(L).map(s=>seat[s]),mid=OL.mid||newMid();
  RS().forEach(s=>OL.rem[s]&&send(s,{t:"mres",a:[mid,ids,gone]}));kupaReport(mid,ids,gone);return}
 const sc=[0,1,2].map(SC),seat=[ME.id,null,null];
 RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by&&!BOT[s])seat[s]=sl.by});const gone=[];
 Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&(g.s==1||g.s==2)){seat[g.s]=u;if(tesSun(u)!=1)gone.push(u)}});
 const ids=[0,1,2].sort((x,y)=>sc[y]-sc[x]||x-y).map(s=>seat[s]||null);if(ids.filter(Boolean).length<2)return;
 const mid=OL.mid||newMid();
 RS().forEach(s=>OL.rem[s]&&send(s,{t:"mres",a:[mid,ids,gone]}));kupaReport(mid,ids,gone)}
// konuk: oda sahibinin bildirdiği sonuç, konuğun ekranında gördüğü sonuçla uyuşmuyorsa onaylanmaz (kupa ancak iki taraf aynı sonucu bildirince yazılır)
let MRS=null;
function mresOk(r,a){const mid=r[0],ids=r[1],gone=r[2],me=Array.isArray(ids)?ids.indexOf(ME.id):-1;if(mid!==OL.mid||me<0||(Array.isArray(gone)&&gone.includes(ME.id)))return false;
 if(ids.length==4)return(me<2)===(a[0]===0);const sc=a[3];if(!Array.isArray(sc))return(me===0)===(a[0]===0);
 const ust=[1,2].filter(k=>sc[k]>sc[0]).length,esit=[1,2].filter(k=>sc[k]===sc[0]).length;return me>=ust&&me<=ust+esit}
const sumRot=G=>[0,1,2].map(i=>SUMD[(i+G)%3]);
// oda sahibi: sonuç (mres) ve sayılar (msum) bitiş ekranından önce gider, konuğun ödülü ve kupa onayı bunlara dayanır
{const o=window.showEnd;window.showEnd=function(...a){try{sessSet(null)}catch(e){__ce(e)}try{kupaHost(a[0])}catch(e){__ce(e)}try{if(!OL.g){const T=p=>Object.assign({},STS[p],{fr:RG.filter(r=>r.o==p).length,sc:SC(p),el:!!elim[p]});SUMD=M4?null:[0,1,2].map(T);if(OL.on&&H)RS().forEach(k=>OL.rem[k]&&send(k,{t:"msum",a:M4?[null,Object.assign(T(k),{w:a[0]==(k&1)})]:[sumRot(k)]}));if(OL.on&&H&&H.started)ev("showEnd",a)}}catch(e){__ce(e)}return o.apply(this,a)}}
function kFx(r){const L=[];if(r.tier!=r.tier0&&r.cups>r.before)L.push({k:"rankup",c:r.tier,t:"LİG ATLADIN",s:tierName(r.tier)+" Lig"});(r.badges||[]).filter(k=>BD[k]).forEach(k=>L.push({k:"badge",c:k,t:"YENİ ROZET",s:BD[k][0]}));
 const run=i=>{const x=L[i];if(!x)return;const e=document.createElement("div");e.className="ovl fx";e.style.setProperty("--lr",(PAL[(BD[x.c]||BD.acemi)[2]]||PAL.acemi)[0]);let sp="";for(let j=0;j<22;j++)sp+=`<s style="--a:${j*16.4}deg;--d:${.6+Math.random()*.9}s;animation-delay:${Math.random()*.4}s"></s>`;
  e.innerHTML=`<div class="fxr"></div>${sp}<div class="fxb">${medSvg(x.c)}<small>${x.t}</small><b>${esc(x.s)}</b></div>`;document.body.appendChild(e);sfx(x.k);
  let dn=0;const cl=()=>{if(dn)return;dn=1;e.classList.add("out");window.setTimeout(()=>{e.remove();run(i+1)},350)};e.onclick=cl;window.setTimeout(cl,3200)};
 if(L.length)window.setTimeout(()=>run(0),1100)}
const ssKey=()=>"fa_ss_"+ME.id;
async function kupaSeason(){const sb=SBX();if(!sb||!sb.myStats)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;let c;try{c=await sb.myStats()}catch(e){return}if(!c||!c.season)return;
 const key="fa_ss_"+s.user.id;let old=null;try{old=JSON.parse(localStorage.getItem(key)||"null")}catch(e){__ce(e)}
 const sv=()=>{try{localStorage.setItem(key,JSON.stringify({s:c.season,c:c.cups,t:c.tier}))}catch(e){__ce(e)}};sv();
 if(!old||!(old.s<c.season)||document.querySelector(".ovl.ss"))return;
 const nb=(c.badges||[]).filter(x=>x.season>=old.s&&x.season<c.season&&BD[x.code]);
 const e=document.createElement("div");e.className="ovl sm ss";
 e.innerHTML=`<div class="smb ssb"><h3>${szN(old.s).toLocaleUpperCase("tr")} SONA ERDİ</h3><div class="ssw">${old.t?`<div class="ssr">${cupSvg(old.t)}<span><small>SEZON SONU</small><b>${esc(tierName(old.t))} Lig</b><em>${tn(old.c)} kupa</em></span></div>`:""}<div class="ssn">${c.season-SZP==1?`<i>${avH({a:15,p:null,f:"fr_anka"},pcU(66))}</i>`:""}<span><small>YENİ SEZON BAŞLADI</small><b>${szN(c.season)}</b><em>${tn(c.cups)} kupa · ${esc(tierName(c.tier))} Lig</em></span></div></div>${nb.length?`<div class="ssg">${nb.map(x=>`<span>${medSvg(x.code)}<small>${esc(BD[x.code][0])}</small></span>`).join("")}</div>`:""}<button class="b2">Devam</button></div>`;
 document.body.appendChild(e);sfx(nb.length?"badge":"win");e.querySelector(".b2").onclick=()=>{sfx("tikla");e.remove()}}
let KOT=0;
const kCache=c=>{try{{const k="fa_ss_"+ME.id,o=JSON.parse(localStorage.getItem(k)||"null");if(o&&o.s==c.season)localStorage.setItem(k,JSON.stringify({s:o.s,c:c.cups,t:c.tier}))}localStorage.setItem("fa_kc",JSON.stringify({t:tierName(c.tier),c:c.cups}))}catch(e){__ce(e)}};
function statsScreen(){const o=stLoad(),pc=(a,b)=>b?`<em>%${Math.round(a*100/b)}</em>`:"",T=(v,n,p)=>`<span><b>${tn(v||0)}${p||""}</b><small>${n}</small></span>`,
  card=(t,i,m)=>`<div class="isc"><div class="ish"><i>${i}</i><b>${t}</b><small>${m.g?tn(m.g)+" oyun":"Henüz oyun oynanmadı"}</small></div>${m.g?`<div class="isg">${T(m.w,"Galibiyet",pc(m.w,m.g))}${T(m.ok,"Doğru cevap",pc(m.ok,m.q))}${T(m.rg,"Fethedilen bölge")}${T(m.dw,"Kazanılan düello")}${T(m.best,"En yüksek puan")}</div>`:""}</div>`;
 const b=shell("İstatistiklerim","",`<div class="wt"><b>İstatistiklerim</b><small>Botlu ve online oyunların</small></div>${card("Botlu Oyunlar","🤖",o.b)}${card("Online Oyunlar","🌐",o.o)}${btn("‹","Geri")}`);b.parentNode.classList.add("wd");wire(b,[()=>profileScreen()])}
function mastScreen(){const o=stLoad(),L=Object.keys(CTI).map(c=>{const a=o.c[c]||[0,0],v=mLv(a[1]);return{c,a,v}}),top=Math.max(...L.map(x=>x.a[1]));
 const t=x=>{const f=x.v.mx?1:x.v.a/x.v.b,k=x.v.mx?"#f5c542":CTI[x.c][1];return`<div class="mst${x.a[1]&&x.a[1]==top?" top":""}" style="--k:${k}"><div class="msi">${mIco(x.c,f,84)}<em>${x.v.l}</em></div><b>${x.c}</b><small>${x.v.mx?"MAKS":x.v.a+"/"+x.v.b}</small></div>`};
 const b=shell("Ustalık","",`<div class="msg">${L.map(t).join("")}</div>${btn("‹","Geri")}`);b.parentNode.classList.add("wd");wire(b,[()=>profileScreen()]);b.querySelectorAll(".mst").forEach((e,i)=>e.onclick=()=>{sfx("tikla");mastDet(L[i].c)})}
function mastDet(c){const a=(stLoad().c[c]||[0,0]),v=mLv(a[1]),k=v.mx?"#f5c542":CTI[c][1],f=v.mx?1:v.a/v.b,pc=a[0]?Math.round(a[1]*100/a[0]):0,nx=v.mx?0:MT[v.l]-a[1];
 const cell=(n,t)=>`<div><b>${n}</b><small>${t}</small></div>`,dots=MT.map((_,i)=>`<i class="${i<v.l?"on":""}"></i>`).join("");
 const b=shell(c,"",`<div class="mdt" style="--k:${k}"><div class="msi">${mIco(c,f,150)}<em>${v.l}</em></div><div class="mdd">${dots}</div>${mUn(c,v.l)?`<div class="mun">${mUn(c,v.l)}</div>`:""}<div class="mdg">${cell(a[1],"Doğru")}${cell(a[0]-a[1],"Yanlış")}${cell("%"+pc,"İsabet")}</div><div class="mdn">${v.mx?"MAKS":"Sonraki seviye: "+nx+" doğru"}</div></div>${btn("‹","Geri")}`);b.parentNode.classList.add("wd");wire(b,[()=>mastScreen()])}
// ===== PROFİL RESMİ (hayvan avatarları + fotoğraf) =====
const AVN=["Kedi","Köpek","Tilki","Panda","Ayı","Tavşan","Aslan","Penguen","Baykuş","Kurbağa","Kartal","Kurt","Kaplan","Boğa","Ejderha","Anka","Aslan Kral","Şahin","Köpek Balığı","Panter","Kobra"];
// amblem avatar: yarım çizim aynalanır, sağ yarıya hafif gölge biner
const avM=(bg,h,sh,top)=>{const m=x=>`<g transform="matrix(-1 0 0 1 64 0)">${x}</g>`;return bg+h+m(h+`<path d="${sh}" fill="#000" opacity=".13"/>`)+top};
const AVS=[
'<circle cx="32" cy="32" r="32" fill="#ffe8c7"/><path d="M12 28 14 8 28 18Z" fill="#f0a04b"/><path d="M52 28 50 8 36 18Z" fill="#f0a04b"/><path d="M16 22l.5-9 6.5 5Z" fill="#ffb6c1"/><path d="M48 22l-.5-9L41 18Z" fill="#ffb6c1"/><ellipse cx="32" cy="36" rx="21" ry="19" fill="#f6ae55"/><path d="M32 18v6M26 19l1 5M38 19l-1 5" stroke="#c97a2b" stroke-width="2" stroke-linecap="round"/><circle cx="24" cy="34" r="3.3" fill="#2b1d12"/><circle cx="40" cy="34" r="3.3" fill="#2b1d12"/><circle cx="25" cy="33" r="1.1" fill="#fff"/><circle cx="41" cy="33" r="1.1" fill="#fff"/><path d="M29.5 39h5l-2.5 3z" fill="#ff8fa3"/><path d="M32 42v2M32 44q-3 3-6 1M32 44q3 3 6 1" stroke="#7a4a22" fill="none" stroke-width="1.4" stroke-linecap="round"/><circle cx="17" cy="41" r="3" fill="#ff9aa8" opacity=".55"/><circle cx="47" cy="41" r="3" fill="#ff9aa8" opacity=".55"/>',
'<circle cx="32" cy="32" r="32" fill="#d7ecff"/><ellipse cx="13" cy="30" rx="7" ry="13" fill="#8a5a35" transform="rotate(12 13 30)"/><ellipse cx="51" cy="30" rx="7" ry="13" fill="#8a5a35" transform="rotate(-12 51 30)"/><ellipse cx="32" cy="35" rx="20" ry="19" fill="#e9c9a0"/><circle cx="41" cy="31" r="7" fill="#8a5a35" opacity=".9"/><ellipse cx="32" cy="43" rx="10" ry="7.5" fill="#fff3e0"/><circle cx="24" cy="31" r="3.2" fill="#2b1d12"/><circle cx="40" cy="31" r="3.2" fill="#2b1d12"/><circle cx="25" cy="30" r="1.1" fill="#fff"/><circle cx="41" cy="30" r="1.1" fill="#fff"/><ellipse cx="32" cy="39.5" rx="4.2" ry="3" fill="#2b1d12"/><path d="M32 42.5v3M32 45.5q-3 3-6 .5M32 45.5q3 3 6 .5" stroke="#5a3a20" fill="none" stroke-width="1.4" stroke-linecap="round"/><path d="M30 47q2 5.5 4 0z" fill="#ff7f95"/>',
'<circle cx="32" cy="32" r="32" fill="#ffe6cf"/><path d="M10 30 12 6 28 20Z" fill="#e8732a"/><path d="M54 30 52 6 36 20Z" fill="#e8732a"/><path d="M15 23l-1-10 8 6Z" fill="#3b2418"/><path d="M49 23l1-10-8 6Z" fill="#3b2418"/><path d="M10 30Q32 14 54 30Q52 48 32 56Q12 48 10 30Z" fill="#ee7b30"/><path d="M10 33Q22 36 32 51Q16 50 10 33Z" fill="#fff4e6"/><path d="M54 33Q42 36 32 51Q48 50 54 33Z" fill="#fff4e6"/><circle cx="23" cy="34" r="3.2" fill="#2b1d12"/><circle cx="41" cy="34" r="3.2" fill="#2b1d12"/><circle cx="24" cy="33" r="1.1" fill="#fff"/><circle cx="42" cy="33" r="1.1" fill="#fff"/><ellipse cx="32" cy="50" rx="3.4" ry="2.6" fill="#2b1d12"/><path d="M26 46q6 6 12 0" stroke="#7a4220" fill="none" stroke-width="1.3" stroke-linecap="round"/>',
'<circle cx="32" cy="32" r="32" fill="#e1f5e1"/><circle cx="13" cy="15" r="8" fill="#2d2d33"/><circle cx="51" cy="15" r="8" fill="#2d2d33"/><ellipse cx="32" cy="35" rx="22" ry="20" fill="#fff"/><ellipse cx="23" cy="34" rx="6" ry="7.5" transform="rotate(20 23 34)" fill="#2d2d33"/><ellipse cx="41" cy="34" rx="6" ry="7.5" transform="rotate(-20 41 34)" fill="#2d2d33"/><circle cx="24" cy="33" r="2.7" fill="#fff"/><circle cx="40" cy="33" r="2.7" fill="#fff"/><circle cx="24.5" cy="33.5" r="1.6" fill="#111"/><circle cx="39.5" cy="33.5" r="1.6" fill="#111"/><ellipse cx="32" cy="42" rx="4" ry="3" fill="#2d2d33"/><path d="M32 45q-3 3-6 1M32 45q3 3 6 1" stroke="#2d2d33" fill="none" stroke-width="1.4" stroke-linecap="round"/><circle cx="16" cy="44" r="3" fill="#ffb3c1" opacity=".6"/><circle cx="48" cy="44" r="3" fill="#ffb3c1" opacity=".6"/>',
'<circle cx="32" cy="32" r="32" fill="#f4e6d4"/><circle cx="13" cy="16" r="8" fill="#9a6236"/><circle cx="51" cy="16" r="8" fill="#9a6236"/><circle cx="13" cy="16" r="4.2" fill="#d9a77a"/><circle cx="51" cy="16" r="4.2" fill="#d9a77a"/><ellipse cx="32" cy="35" rx="21" ry="20" fill="#a8693a"/><ellipse cx="32" cy="43" rx="10" ry="7.8" fill="#e8c79e"/><circle cx="24" cy="31" r="3" fill="#2b1d12"/><circle cx="40" cy="31" r="3" fill="#2b1d12"/><circle cx="25" cy="30" r="1" fill="#fff"/><circle cx="41" cy="30" r="1" fill="#fff"/><ellipse cx="32" cy="39.5" rx="4" ry="3" fill="#2b1d12"/><path d="M32 42.5v2.5M32 45q-3 3-6 .5M32 45q3 3 6 .5" stroke="#5a3a20" fill="none" stroke-width="1.4" stroke-linecap="round"/>',
'<circle cx="32" cy="32" r="32" fill="#ffe4ee"/><ellipse cx="22" cy="15" rx="6" ry="14" fill="#fff" stroke="#ecd7e0" stroke-width="1" transform="rotate(-8 22 15)"/><ellipse cx="42" cy="15" rx="6" ry="14" fill="#fff" stroke="#ecd7e0" stroke-width="1" transform="rotate(8 42 15)"/><ellipse cx="22" cy="16" rx="2.8" ry="9.5" fill="#ffb3c6" transform="rotate(-8 22 16)"/><ellipse cx="42" cy="16" rx="2.8" ry="9.5" fill="#ffb3c6" transform="rotate(8 42 16)"/><ellipse cx="32" cy="41" rx="20" ry="17" fill="#fff" stroke="#ecd7e0" stroke-width="1"/><circle cx="25" cy="38" r="3" fill="#2b1d12"/><circle cx="39" cy="38" r="3" fill="#2b1d12"/><circle cx="26" cy="37" r="1" fill="#fff"/><circle cx="40" cy="37" r="1" fill="#fff"/><path d="M30 42.5h4l-2 2.4z" fill="#ff8fa3"/><path d="M32 45q-2.5 3-5 1M32 45q2.5 3 5 1" stroke="#a86a7e" fill="none" stroke-width="1.3" stroke-linecap="round"/><rect x="30" y="47.5" width="4" height="4.5" rx="1" fill="#fff" stroke="#d9c6d0" stroke-width=".8"/><circle cx="17" cy="44" r="3" fill="#ffb3c6" opacity=".6"/><circle cx="47" cy="44" r="3" fill="#ffb3c6" opacity=".6"/>',
'<circle cx="32" cy="32" r="32" fill="#fff1b8"/><circle cx="14" cy="15" r="6" fill="#b86a22"/><circle cx="50" cy="15" r="6" fill="#b86a22"/><circle cx="32" cy="34" r="27" fill="#c9772b"/><circle cx="32" cy="34" r="23" fill="#e0953f"/><circle cx="32" cy="36" r="17.5" fill="#f8c978"/><circle cx="25.5" cy="33" r="3" fill="#2b1d12"/><circle cx="38.5" cy="33" r="3" fill="#2b1d12"/><circle cx="26.5" cy="32" r="1" fill="#fff"/><circle cx="39.5" cy="32" r="1" fill="#fff"/><ellipse cx="32" cy="43" rx="8.5" ry="6" fill="#fff0d0"/><path d="M29 38.5h6l-3 3.5z" fill="#6b3a1e"/><path d="M32 42v2.5M32 44.5q-3 3-6 .5M32 44.5q3 3 6 .5" stroke="#6b3a1e" fill="none" stroke-width="1.3" stroke-linecap="round"/>',
'<circle cx="32" cy="32" r="32" fill="#d3ebfa"/><ellipse cx="32" cy="34" rx="22" ry="22" fill="#2f3b52"/><path d="M32 24C22 20 13 26 14 36 15 46 24 53 32 53 40 53 49 46 50 36 51 26 42 20 32 24Z" fill="#fff"/><circle cx="25" cy="34" r="3" fill="#1b2233"/><circle cx="39" cy="34" r="3" fill="#1b2233"/><circle cx="26" cy="33" r="1" fill="#fff"/><circle cx="40" cy="33" r="1" fill="#fff"/><path d="M27 40Q32 37.5 37 40Q35 46.5 32 46.5 29 46.5 27 40Z" fill="#ffa51f"/><circle cx="19" cy="42" r="3" fill="#ffb3a1" opacity=".6"/><circle cx="45" cy="42" r="3" fill="#ffb3a1" opacity=".6"/>',
'<circle cx="32" cy="32" r="32" fill="#ece3d3"/><path d="M11 22 14 5 25 16Z" fill="#7a5230"/><path d="M53 22 50 5 39 16Z" fill="#7a5230"/><ellipse cx="32" cy="36" rx="22" ry="21" fill="#9a6b3f"/><circle cx="23" cy="33" r="9.5" fill="#fff0cf"/><circle cx="41" cy="33" r="9.5" fill="#fff0cf"/><circle cx="23" cy="33.5" r="5" fill="#2b1d12"/><circle cx="41" cy="33.5" r="5" fill="#2b1d12"/><circle cx="24.6" cy="31.8" r="1.7" fill="#fff"/><circle cx="42.6" cy="31.8" r="1.7" fill="#fff"/><path d="M28.5 39h7l-3.5 7z" fill="#ffa51f"/><path d="M20 50q12 6 24 0" stroke="#b78a5c" fill="none" stroke-width="2" stroke-linecap="round" opacity=".7"/>',
'<circle cx="32" cy="32" r="32" fill="#daf6cc"/><ellipse cx="32" cy="40" rx="23" ry="17" fill="#5dc455"/><circle cx="20" cy="23" r="9" fill="#5dc455"/><circle cx="44" cy="23" r="9" fill="#5dc455"/><circle cx="20" cy="23" r="6" fill="#fff"/><circle cx="44" cy="23" r="6" fill="#fff"/><circle cx="21" cy="24" r="3.2" fill="#1d2b1a"/><circle cx="43" cy="24" r="3.2" fill="#1d2b1a"/><circle cx="22" cy="23" r="1.1" fill="#fff"/><circle cx="44" cy="23" r="1.1" fill="#fff"/><circle cx="29" cy="36" r="1" fill="#2f7d2a"/><circle cx="35" cy="36" r="1" fill="#2f7d2a"/><path d="M15 42Q32 55 49 42" stroke="#2f7d2a" fill="none" stroke-width="2.2" stroke-linecap="round"/><circle cx="14" cy="42" r="3" fill="#ff9aa8" opacity=".55"/><circle cx="50" cy="42" r="3" fill="#ff9aa8" opacity=".55"/>',
'<circle cx="32" cy="32" r="32" fill="#dfe6ee"/><clipPath id="eac"><circle cx="32" cy="32" r="32"/></clipPath><g clip-path="url(#eac)"><path d="M3 68Q6 41 21 36L43 36Q58 41 61 68Z" fill="#3a2f2a"/><path d="M20 50q4 4 8 0M36 50q4 4 8 0M28 56q4 4 8 0M14 58q4 4 8 0M42 58q4 4 8 0" stroke="#5f4e44" stroke-width="1.8" fill="none" stroke-linecap="round"/></g><ellipse cx="32" cy="27" rx="17.5" ry="18.5" fill="#f6f1e8"/><path d="M19 13l3 4M26 9l1.5 5M38 9l-1.5 5M45 13l-3 4M15 22l4 2M49 22l-4 2" stroke="#d6ccbb" stroke-width="1.6" stroke-linecap="round"/><path d="M16.5 21Q24 22.5 29.5 28.5" stroke="#3a2f2a" stroke-width="3.6" fill="none" stroke-linecap="round"/><path d="M47.5 21Q40 22.5 34.5 28.5" stroke="#3a2f2a" stroke-width="3.6" fill="none" stroke-linecap="round"/><circle cx="24" cy="29.5" r="3.6" fill="#ffd23f"/><circle cx="40" cy="29.5" r="3.6" fill="#ffd23f"/><circle cx="24.6" cy="29.9" r="1.9" fill="#111"/><circle cx="40.6" cy="29.9" r="1.9" fill="#111"/><circle cx="25.2" cy="29" r=".7" fill="#fff"/><circle cx="41.2" cy="29" r=".7" fill="#fff"/><path d="M24.5 34Q32 29 39.5 34Q41.5 44 35.5 53Q33.5 57 31 53Q22.5 44 24.5 34Z" fill="#f2b01e"/><path d="M32 35v14" stroke="#c98a0c" stroke-width="1.3" stroke-linecap="round"/><path d="M28 51Q32 47 36 51" stroke="#c98a0c" stroke-width="1.2" fill="none" stroke-linecap="round"/><circle cx="29.2" cy="38" r="1" fill="#8a5c06"/><circle cx="34.8" cy="38" r="1" fill="#8a5c06"/>',
avM('<circle cx="32" cy="32" r="32" fill="#0f2136"/><circle cx="32" cy="33" r="25" fill="#1d4468"/>','<path d="M32 11L24 17L14 3L11 22L5 34L10 35L8 44L15 45L16 52L23 52L32 61Z" fill="#5d6f87"/><path d="M14.800 9L14 22L22 18.500Z" fill="#22314a"/><path d="M32 17L23 21.500L14 28L10 35L15 36L14 43L20 44L22 50L32 58Z" fill="#93a7bf"/><path d="M32 31L27 34L16 38L19 43.500L23 44L25 50.500L32 56Z" fill="#f2f7fc"/><path d="M32 12L26.500 19L29 29L32 37Z" fill="#465a75"/><path d="M32 34L28.500 40L27 47L32 52Z" fill="#cbd9e8"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#121c2b"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#7fe3ff"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#121c2b"/></g><path d="M14 28.500L28.500 33.500L28 36L15.500 31.500Z" fill="#34455e"/><path d="M32 44L27 44.500L28.800 48.500L32 50.500Z" fill="#121c2b"/><path d="M32 51.500L25.500 50L27.500 53.500L32 55.500Z" fill="#34455e"/>','M32 11L24 17L14 3L11 22L5 34L10 35L8 44L15 45L16 52L23 52L32 61Z',''),
avM('<circle cx="32" cy="32" r="32" fill="#33120a"/><circle cx="32" cy="33" r="25" fill="#7a2c0c"/>','<path d="M11 23Q5 7 16 6Q24 7 26 15Z" fill="#d9660f"/><path d="M13 19Q10 10.500 16 10Q20.500 11 21.500 15Z" fill="#2a1208"/><path d="M32 10Q20 11 13 20L7 32L11 34L7 43L14 45L16 53L23 53L32 61Z" fill="#f28a1e"/><path d="M10 38L20 41L25 52L23 53L16 53L14 45L7.500 42.500Z" fill="#fff0d8"/><path d="M16 27Q22 23 28.500 30L27 33L18 30Z" fill="#fff0d8"/><path d="M32 11L29 11.500L32 25Z M26.500 11.700L22.500 13.200L29.300 24Z M19.500 15L15.800 18L24.500 23Z M12 22L10 26L17.500 27.500Z M8 31L16.500 34L10.500 35.500Z M9 38.500L18 39.500L8.500 41.500Z M14 45.500L21.500 45L15.500 49.500Z" fill="#25100a"/><path d="M32 26L28.800 31L27 42L32 44Z" fill="#ffb04a"/><path d="M32 43L26 42.500Q19.500 46 22.500 52L28 56L32 56Z" fill="#fffaf0"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#25100a"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ffd83d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#25100a"/></g><path d="M32 41L26 41L28.800 45.500L32 47Z" fill="#7d2230"/><path d="M32 49L23.500 50Q25.500 57 32 58.500Z" fill="#4a0d14"/><path d="M24.800 50L28 49.500L26.800 55Z" fill="#fff"/>','M32 10Q20 11 13 20L7 32L11 34L7 43L14 45L16 53L23 53L32 61Z',''),
avM('<circle cx="32" cy="32" r="32" fill="#260d0d"/><circle cx="32" cy="33" r="25" fill="#5f1c1a"/>','<path d="M22 21Q3 23 3.500 4Q11 13 26 13.500Z" fill="#f3e6c8"/><path d="M22 21Q6 21.500 3.500 4Q8 17 23.500 17.500Z" fill="#c9b083"/><path d="M16 26L2.500 27L7.500 34L17.500 33Z" fill="#35201a"/><path d="M15.500 28L6 28.700L9 31.800L16.500 31Z" fill="#8d5a4a"/><path d="M32 14L22 16L15.500 23L17 35L22 45L23 53L32 58Z" fill="#5e3b2b"/><path d="M32 24L26 29L25.500 42L32 44Z" fill="#7b5140"/><path d="M32 9L25 12.500L22.500 18L27 17.500L27 23L30 21L32 28Z" fill="#241310"/><path d="M32 41L24.500 42.500L20.500 49.500L24.500 57L32 59Z" fill="#c49680"/><path d="M23.500 48L29 49.500L28 53L25 52Z" fill="#241310"/><g transform="translate(0 -1)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#1c0c0a"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ff6b3d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#1c0c0a"/></g><path d="M14.500 26.500L28.500 32L28 35L16 30Z" fill="#351e16"/>','M32 14L22 16L15.500 23L17 35L22 45L23 53L32 58Z','<circle cx="32" cy="56" r="4.200" fill="none" stroke="#ffc83d" stroke-width="2.200"/>'),
avM('<circle cx="32" cy="32" r="32" fill="#05241f"/><circle cx="32" cy="33" r="25" fill="#0d5244"/>','<path d="M15 25L1.500 17L6.500 28L.8 33L7.500 37L4 45L15 43Z" fill="#0c6b4c"/><path d="M14 28L5.500 22L9 30L4.500 33L10 36L8 41.500L15 39Z" fill="#18996a"/><path d="M25.500 18Q17 14 19.500 1Q7 9 14.500 25Z" fill="#f0bf4c"/><path d="M25.500 18Q14 15 19.500 1Q12 10 18.500 21.500Z" fill="#c48a22"/><path d="M32 12L23 17L15 25L12 34L18 41L21.500 52L32 60Z" fill="#1a9a66"/><path d="M32 9L28 17L32 30Z" fill="#8ff5bd"/><path d="M27 15.500L22.500 19L30 30Z" fill="#46d796"/><path d="M32 33L27 40L23 47.500L25 55L32 58Z" fill="#3fc98b"/><path d="M32 33L29.500 40L30 47L32 48Z" fill="#8ff5bd"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#04201a"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ffd83d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#04201a"/></g><path d="M12 28.500L29 34.500L28.500 37.500L14 32Z" fill="#0a5a40"/><path d="M24.500 46.500L29 46L28 50Z" fill="#04201a"/><path d="M32 53L22 51L24 57L32 61Z" fill="#0a5a40"/><path d="M22.500 50.800L26 51.600L24.200 56.500Z M28 52L30.800 52.600L29.400 56Z" fill="#fff"/>','M32 12L23 17L15 25L12 34L18 41L21.500 52L32 60Z',''),
'<circle cx="32" cy="32" r="32" fill="#22060f"/><circle cx="32" cy="33" r="25" fill="#6e1226"/><circle cx="32" cy="33" r="25" fill="none" stroke="#ffb545" stroke-width=".9" opacity=".7"/><circle cx="35" cy="31" r="17" fill="#c2331f" opacity=".55"/><path d="M43 22C40 11 30 5 17 3C22 6.500 24 9 24.500 11C17 7 9 7.500 2.500 11.500C10 12 14 14.500 16 17.500C9 16.500 3.500 20 0 26C6 24 10.500 25 13 27.500C7 29 3 34 2 41C6.500 37 10 36.500 12.500 37.500C8 42 6.500 48 8 55L16 68H52L49 55L43.500 46L46 38Z" fill="#8f1626"/><path d="M43 22C40 11 30 5 17 3C25 7.500 30 13 32 20Z" fill="#ffd24a"/><path d="M43 22C40 11 30 5 17 3C28 7 36 13 38 20Z" fill="#fff0b0"/><path d="M33 20C28 11 16 6.500 2.500 11.500C14 11.500 22 15.500 26 23Z" fill="#ff9a2a"/><path d="M33 20C28 11 16 6.500 2.500 11.500C15 9.500 25 13 29 21Z" fill="#ffc84a"/><path d="M27 23C21 16.500 8 15.500 0 26C9 21.500 17 23 21 29Z" fill="#f0641e"/><path d="M27 23C21 16.500 8 15.500 0 26C9 19.500 19 20 24 25.500Z" fill="#ff8f2e"/><path d="M21 29C14 26.500 4 30 2 41C8 34.500 14 33.500 18 37Z" fill="#d8401c"/><path d="M21 29C14 26.500 4 30 2 41C7 32.500 14 30.500 19.500 32Z" fill="#f0641e"/><path d="M18 37C10 38 5.500 46 8 55C10.500 48 14 45 19 45.500Z" fill="#b3242a"/><path d="M18 37C10 38 5.500 46 8 55C9.500 46 13 42 18.500 41Z" fill="#d8401c"/><path d="M43 22L33 18.500L25 22L19.500 30L17.500 40L21 52L16 68H50L48 56L42.500 47L45 37Z" fill="#d8401c"/><path d="M43 22L33 18.500L25 22L31 25L41 26Z" fill="#ff9a2a"/><path d="M25 22L19.500 30L26 32L31 25Z" fill="#f0641e"/><path d="M19.500 30L17.500 40L25 41L26 32Z" fill="#d8401c"/><path d="M31 25L41 26L37 34L30 39L26 32Z" fill="#ffb545"/><path d="M37 34L45 37L42.500 47L36 46L30 39Z" fill="#ff8f2e"/><path d="M26 32L30 39L36 46L29 50L25 41Z" fill="#ffd24a"/><path d="M17.500 40L25 41L29 50L22 56L21 52Z" fill="#f0641e"/><path d="M36 46L42.500 47L48 56L41 60L35 55L29 50Z" fill="#ffb545"/><path d="M29 50L35 55L33 64L25 68H20L22 56Z" fill="#d8401c"/><path d="M35 55L41 60L40 68H28L33 64Z" fill="#ff8f2e"/><path d="M41 60L48 56L50 68H40Z" fill="#f0641e"/><path d="M42 23C50 22 58 27 59 40C56.500 36.300 53 35.300 49.500 35.400L45 37L38.500 33.500L39 27Z" fill="#e09a12"/><path d="M42 23C50 22 57 26.500 58.900 36C55 30.500 48 28.500 39 28.500L39.500 26Z" fill="#ffe07a"/><path d="M59 40C56.500 36.300 53 35.300 49.500 35.400L55 33L58.700 36Z" fill="#8a4a00"/><path d="M38.500 33.500L46 34L49.500 35.400L45 38.500L40 37Z" fill="#b86a08"/><path d="M46.500 28.600l3 .9l-2.600 .7z" fill="#5a2a00"/><path d="M27.500 27.500L37 26.800L40 30.800L33.500 32.600L29 31Z" fill="#3a0610"/><path d="M30.500 28.600L36.800 28L38.600 30.400L33.500 31.600Z" fill="#fff6c8"/><path d="M34 28.300L36.200 28.100L36 30.900L34.600 31.200Z" fill="#d8401c"/><path d="M24 24L36 24L43 28.500L41 30L35.500 26.900L27 27.600Z" fill="#7a1022"/><path d="M24 24L36 24L43 28.500L35.500 25.500Z" fill="#ffe9a0"/>',
avM('<circle cx="32" cy="32" r="32" fill="#1f0a33"/><circle cx="32" cy="33" r="25" fill="#4a1a6e"/>','<path d="M32 2L25 6L18 5L15.500 13L7 16L8 25L2.500 32L8 39L5.500 47L13.500 50L16.500 58L25 57.500L32 63Z" fill="#7c3410"/><path d="M32 7L26 11L19.500 10.500L17.500 18L10.500 21L12 29L7 34L13 41L11.500 47.500L18.500 50L21.500 56L32 60.500Z" fill="#c4631a"/><path d="M32 10L28 14L23 14.500L20.500 21L15 25L16.500 34L13 37L18 44L22 52L32 59Z" fill="#e58a26"/><path d="M32 15L24 18L18 24L16.500 35L20 45L25 53L32 58Z" fill="#f7bd55"/><path d="M17.500 28Q23 24 29 31L27 33.500L18.500 30.500Z" fill="#ffe5ae"/><path d="M32 17L28.500 21L30 28L32 31Z" fill="#d98324"/><path d="M32 27L28.800 32L27 42L32 44Z" fill="#ffd683"/><path d="M32 43L26 42.500Q20 46 23 52L28 56L32 56.500Z" fill="#fff3d9"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#2c1009"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ff9f1c"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#2c1009"/></g><path d="M32 41L26 41L28.800 45.500L32 47Z" fill="#5c2114"/><path d="M32 49L24.500 50.300Q26 55.500 32 56.500Z" fill="#4a0d14"/><path d="M25.500 50.200L28.200 49.700L27.200 54Z" fill="#fff"/><path d="M32 57L27 56L32 63Z" fill="#7c3410"/>','M32 15L24 18L18 24L16.500 35L20 45L25 53L32 58Z','<path d="M19.500 14L16.500 2.500L25 7.500L32 .8L39 7.500L47.500 2.500L44.500 14Q32 9.500 19.500 14Z" fill="#ffc93a" stroke="#6b3d04" stroke-width="1"/><path d="M19.500 14Q32 9.500 44.500 14L43.800 17.500Q32 13 20.200 17.500Z" fill="#fff0a8" stroke="#6b3d04" stroke-width=".8"/><path d="M32 4L34.200 7.500L32 11L29.800 7.500Z" fill="#e5202c"/><circle cx="24" cy="10.300" r="1.300" fill="#2fbf6a"/><circle cx="40" cy="10.300" r="1.300" fill="#2fbf6a"/>'),
'<circle cx="32" cy="32" r="32" fill="#0a1a30"/><circle cx="32" cy="33" r="25" fill="#1c4478"/><path d="M44 21L38 13L29 8.500L30.500 11.500L20 9.500L22.500 13L12 14.500L15.500 18L6 23.500L11 26L3.500 34L9 35L2.500 46L8 46L4 60L14 68H50L49 55L43 47L45 38L52 34Z" fill="#16243c"/><path d="M44 21L38 13L29 8.500L30.500 11.500L25 14L32 20L42 25Z" fill="#6f93bd"/><path d="M30.500 11.500L20 9.500L22.500 13L16 17L25 22L32 20L25 14Z" fill="#4b6d98"/><path d="M22.500 13L12 14.500L15.500 18L10 24L19 28L25 22L16 17Z" fill="#38557f"/><path d="M15.500 18L6 23.500L11 26L7.500 34L16 37L19 28L10 24Z" fill="#2b4468"/><path d="M11 26L3.500 34L9 35L6 45L14 49L16 37L7.500 34Z" fill="#223757"/><path d="M9 35L2.500 46L8 46L4 60L12 66L14 49L6 45Z" fill="#1b2c48"/><path d="M25 22L32 20L42 25L36 27L27 29L19 28Z" fill="#2b4468"/><path d="M19 28L27 29L24 39L27 50L20 60L14 49L16 37Z" fill="#dfe7f0"/><path d="M19 28L27 29L24 39L16 37Z" fill="#f6f9fc"/><path d="M14 49L20 60L16 68H11L12 60Z" fill="#b9c7d8"/><path d="M27 29L36 27L38 33L33.500 40L30.500 50L27 50L24 39Z" fill="#16243c"/><path d="M27 29L31 28.300L29 40L28.500 50H27L24 39Z" fill="#2b4468"/><path d="M38 33L45 38L43 47L49 55L50 68H16L20 60L27 50L30.500 50L33.500 40Z" fill="#f6f9fc"/><path d="M45 38L43 47L49 55L50 68H40L38 52L40 42Z" fill="#c9d5e3"/><path d="M29 54L31.5 57L34 54L31.5 55.2Z" fill="#2b4468"/><path d="M37 54.5L39.5 57.5L42 54.5L39.5 55.7Z" fill="#2b4468"/><path d="M25 59.5L27.5 62.5L30 59.5L27.5 60.7Z" fill="#2b4468"/><path d="M33 60L35.75 63L38.5 60L35.75 61.2Z" fill="#2b4468"/><path d="M42 60L44.5 63L47 60L44.5 61.2Z" fill="#2b4468"/><path d="M42 23.500L48.500 24.500L51 29L47 32.500L40.500 32L38.500 28Z" fill="#ffc22e"/><path d="M42 23.500L48.500 24.500L49.800 26.800L41 27Z" fill="#ffe27a"/><path d="M48.500 24.500C55 25.500 59.500 30 58.500 40.500C56.500 37 53.500 35.800 50 35.600L46.500 35.200L47 32.500L51 29Z" fill="#54708f"/><path d="M48.500 24.500C54 25.500 58 29 58.600 34C56 30.500 53.500 29.300 51 29Z" fill="#a9c0d8"/><path d="M58.700 36.500C58.800 38 58.700 39 58.500 40.500C57 37.800 55.200 36.600 53.500 36.100L56.500 35Z" fill="#0f1a2c"/><path d="M40.500 32L47 32.500L46.500 35.200L45 38L38 33Z" fill="#e09a12"/><ellipse cx="46" cy="28.300" rx="1.200" ry=".8" fill="#7a4a00"/><circle cx="33.600" cy="27.800" r="4.400" fill="#ffc22e"/><circle cx="34.200" cy="28" r="3" fill="#0a1220"/><circle cx="35.500" cy="27.300" r=".8" fill="#fff"/><path d="M23.500 22.500L33 21.800L43 27L41.500 29.300L34 25.900L26.500 26.300Z" fill="#0f1a2c"/><path d="M23.500 22.500L33 21.800L43 27L34 23.900Z" fill="#8fb0d4"/>',
'<circle cx="32" cy="32" r="32" fill="#03202f"/><circle cx="32" cy="33" r="25" fill="#0e6a92"/><path d="M8 41Q18 34 30 38Q44 42 57 35Q55 52 40 57Q20 60 8 41Z" fill="#0a4a6b" /><circle cx="44" cy="9.5" r="1.5" fill="#8fe3ff" opacity=".75"/><circle cx="48.5" cy="12.5" r="1" fill="#8fe3ff" opacity=".75"/><circle cx="41" cy="6.5" r="0.9" fill="#8fe3ff" opacity=".75"/><circle cx="56" cy="40" r="1.3" fill="#8fe3ff" opacity=".75"/><circle cx="54.5" cy="45" r="0.9" fill="#8fe3ff" opacity=".75"/><path d="M18 21L13 3Q27 6 34 15Z" fill="#35566c" /><path d="M18 21L13 3Q19 9 25 18Z" fill="#4d768f" /><path d="M-2 52Q2 30 18 20Q32 11 47 15Q57 18 62 27Q60 31 54 32L34 38Q33 45 40 50L52 53Q48 60 36 62L10 66Z" fill="#5b88a4" /><path d="M18 20Q32 11 47 15Q57 18 62 27Q54 22 44 22Q26 22 12 36Q4 44 0 56L-2 52Q2 30 18 20Z" fill="#7fb0ca" /><path d="M24 17Q35 12.500 47 15Q53 16.800 57.500 21Q46 17 36 18Q26 19.500 18 26Q20 20 24 17Z" fill="#b5dbec" /><path d="M0 57Q6 44 18 40Q26 38 33 39Q33 45 40 50L52 53Q48 60 36 62L10 66Z" fill="#e9f3f8" /><path d="M10 66L4 60Q14 55 24 57Q38 60 52 53Q48 60 36 62Z" fill="#b9d3e0" /><path d="M62 27Q60 31 54 32L34 38Q32 36 34 34Q46 30 62 27Z" fill="#e9f3f8" /><path d="M54 32L34 38Q31 45 40 50L52 53Q54 50 52 48Q47 42 54 32Z" fill="#4a0c18" /><path d="M50 48Q42 48 38 42Q44 41 50 46Z" fill="#c2455c" /><path d="M57 30.6L53.1 31.8L54.6 36.2Z" fill="#fff" /><path d="M52.6 32.2L48.7 33.400000000000006L50.2 38.6Z" fill="#fff" /><path d="M48.2 33.6L44.300000000000004 34.800000000000004L45.800000000000004 39.6Z" fill="#fff" /><path d="M44 34.9L40.1 36.1L41.6 39.9Z" fill="#fff" /><path d="M40.2 36.1L36.300000000000004 37.300000000000004L37.800000000000004 40.1Z" fill="#fff" /><path d="M52.6 52.6L49.0 51.7L51.4 47.2Z" fill="#fff" /><path d="M48.8 52L45.199999999999996 51.1L47.599999999999994 46.6Z" fill="#fff" /><path d="M45 51.2L41.4 50.300000000000004L43.8 46.2Z" fill="#fff" /><path d="M41.4 50L37.8 49.1L40.599999999999994 45.6Z" fill="#fff" /><path d="M38.4 47.6L34.8 46.7L38.199999999999996 44.0Z" fill="#fff" /><path d="M39 21.500L50 24.500Q48 28.500 43 27.500Q40 26 39 21.500Z" fill="#0a1822" /><path d="M43.500 23.500L48 24.700Q47 27 44.500 26.300Z" fill="#ffd23a" /><path d="M36.500 18.500L51.500 22.500L50.500 25L38 22Z" fill="#35566c" /><path d="M29 27Q25 33 28 39" fill="none" stroke="#2c4b61" stroke-width="1.700" stroke-linecap="round"/><path d="M24.5 28.5Q20.5 34.5 23.5 40.5" fill="none" stroke="#2c4b61" stroke-width="1.700" stroke-linecap="round"/><path d="M20 30.5Q16 36.5 19 42.5" fill="none" stroke="#2c4b61" stroke-width="1.700" stroke-linecap="round"/><path d="M55.500 23.800L58 25L56 25.500Z" fill="#2c4b61" /><path d="M14 47L6 63L27 54Z" fill="#35566c" /><path d="M14 47L6 63L18 55Z" fill="#4d768f" />',
avM('<circle cx="32" cy="32" r="32" fill="#12081f"/><circle cx="32" cy="33" r="25" fill="#43207a"/>','<path d="M12.500 23L11 5.500L26 14Z" fill="#2a1f42"/><path d="M14.700 18.500L14 10L22 14.500Z" fill="#8a5be0"/><path d="M32 12L24 13L14 20L8.500 32L12 42L17 51L25 58L32 60.500Z" fill="#33274f"/><path d="M14 21L24 17L29 30L15 26.500Z" fill="#43345f"/><path d="M9 33L19 37L24 48L25 58L17 51L12 42Z" fill="#1b1330"/><path d="M32 12L27.500 17L29 29L32 36Z" fill="#6a559a"/><path d="M32 27L28.800 32L27 42L32 44Z" fill="#7d68ad"/><path d="M32 43L26 42.500Q19.500 46 22.500 52L28 56.500L32 57Z" fill="#5a4785"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#080410"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#c4ff3d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#080410"/></g><path d="M13 28L28.500 33.200L28 36L14.500 31Z" fill="#120b20"/><path d="M32 41L26 41L28.800 45.500L32 47Z" fill="#0d0818"/><path d="M32 49L24.200 50.200Q26 56 32 57Z" fill="#5e0f2a"/><path d="M25.200 50L28.300 49.500L27.200 55Z" fill="#fff"/><path d="M11 38L4 36.500L11 40Z M13 43L5.500 43.500L13.500 45.500Z" fill="#b9a3ea"/>','M32 12L24 13L14 20L8.500 32L12 42L17 51L25 58L32 60.500Z',''),
'<circle cx="32" cy="32" r="32" fill="#4a1606"/><circle cx="32" cy="33" r="25" fill="#f08a2c"/><circle cx="32" cy="27" r="17" fill="#ffc35a"/><path d="M10 45Q20 38 32 43Q46 39 54 45L50 56H14Z" fill="#b4501a" /><path d="M3 60Q7 47.500 22 49.500Q32 51 42 49.500Q57 47.500 61 60Q50 69 32 68Q14 69 3 60Z" fill="#15131c" /><path d="M7 58.500Q11 51 22 52.500Q32 54 42 52.500Q53 51 57 58.500Q48 64 32 63.500Q16 64 7 58.500Z" fill="#3b3649" /><path d="M10 57.500Q14 53.500 23 54.800Q17 57.500 12 60Z" fill="#6d6685" /><path d="M54 57.500Q50 53.500 41 54.800Q47 57.500 52 60Z" fill="#544e69" /><path d="M32 8.500C25 6 13 7.500 7.500 16.500C3.500 25 7 36 16 43C22 47 24.500 51 25 57H32Z" fill="#15131c" /><path d="M32 11C25 9 15.500 11 10.500 18C7.500 25 11 34 18.500 40.500C24.500 45 27 49 27 56H32Z" fill="#3b3649" /><path d="M10.600 18.500Q17 17.500 23 23.500Q16 21 9.300 21.500Z" fill="#f6b92c" /><path d="M9 25Q16 23.500 23 28.500Q16 27 9.600 28.500Z" fill="#f6b92c" /><path d="M11 32Q17.500 29.500 24 33.500Q18 33 12.800 35.300Z" fill="#f6b92c" /><path d="M16 38.500Q20.500 35.500 25.500 38Q21.500 38.800 18.700 41Z" fill="#f6b92c" /><path d="M12.500 15.500Q18 10.800 26 11Q20.500 13.500 17 17Q14.500 15.800 12.500 15.500Z" fill="#7d7598" /><g transform="matrix(-1 0 0 1 64 0)"><path d="M32 8.500C25 6 13 7.500 7.500 16.500C3.500 25 7 36 16 43C22 47 24.500 51 25 57H32Z" fill="#15131c" /><path d="M32 11C25 9 15.500 11 10.500 18C7.500 25 11 34 18.500 40.500C24.500 45 27 49 27 56H32Z" fill="#3b3649" /><path d="M10.600 18.500Q17 17.500 23 23.500Q16 21 9.300 21.500Z" fill="#f6b92c" /><path d="M9 25Q16 23.500 23 28.500Q16 27 9.600 28.500Z" fill="#f6b92c" /><path d="M11 32Q17.500 29.500 24 33.500Q18 33 12.800 35.300Z" fill="#f6b92c" /><path d="M16 38.500Q20.500 35.500 25.500 38Q21.500 38.800 18.700 41Z" fill="#f6b92c" /><path d="M12.500 15.500Q18 10.800 26 11Q20.500 13.500 17 17Q14.500 15.800 12.500 15.500Z" fill="#7d7598" /></g><path d="M27 38Q32 41 37 38L38 58Q32 61 26 58Z" fill="#ffe3a0" /><path d="M26.300 44.5Q32 47.1 37.700 44.5L37.700 45.8Q32 48.4 26.300 45.8Z" fill="#d08a20" /><path d="M26.300 48.5Q32 51.1 37.700 48.5L37.700 49.8Q32 52.4 26.300 49.8Z" fill="#d08a20" /><path d="M26.300 52.5Q32 55.1 37.700 52.5L37.700 53.8Q32 56.4 26.300 53.8Z" fill="#d08a20" /><path d="M32 9.500C26 9.500 22 14 20.300 20.500C19.300 26 21 31 25 35Q28 39 32 39.500Z" fill="#2a2636" /><path d="M32 9.500C27.500 10 24.500 14 23.500 19.500L26 28L32 31Z" fill="#574f6e" /><path d="M32 11L28.200 16.500L29.500 25L32 28Z" fill="#f6b92c" /><path d="M32 14L30 17.500L30.700 23L32 25Z" fill="#fff0b0" /><path d="M21.800 31L25.500 30L28.500 33.500L25 35Z" fill="#574f6e" /><path d="M20.700 21.500L30 26.500L28.500 30.500Q23 30 20.700 21.500Z" fill="#08060c" /><path d="M22.800 23.800L28.800 27.100L27.800 29.500Q24.300 28.700 22.800 23.800Z" fill="#ff3d1f" /><path d="M23.800 24.900L27.500 26.900L27.200 27.800Q25 27 23.800 24.900Z" fill="#ffb03a" /><path d="M26 25.600L27.100 26.300L26.500 29.200L25.400 28.800Z" fill="#08060c" /><path d="M19.600 18.600L31 24.800L30 27.200L20.300 22.300Z" fill="#15131c" /><path d="M29.200 31.500L30.700 32.200L29.900 33.400Z" fill="#08060c" /><g transform="matrix(-1 0 0 1 64 0)"><path d="M32 9.500C26 9.500 22 14 20.300 20.500C19.300 26 21 31 25 35Q28 39 32 39.500Z" fill="#2a2636" /><path d="M32 9.500C27.500 10 24.500 14 23.500 19.500L26 28L32 31Z" fill="#574f6e" /><path d="M32 11L28.200 16.500L29.500 25L32 28Z" fill="#f6b92c" /><path d="M32 14L30 17.500L30.700 23L32 25Z" fill="#fff0b0" /><path d="M21.800 31L25.500 30L28.500 33.500L25 35Z" fill="#574f6e" /><path d="M20.700 21.500L30 26.500L28.500 30.500Q23 30 20.700 21.500Z" fill="#08060c" /><path d="M22.800 23.800L28.800 27.100L27.800 29.500Q24.300 28.700 22.800 23.800Z" fill="#ff3d1f" /><path d="M23.800 24.900L27.500 26.900L27.200 27.800Q25 27 23.800 24.900Z" fill="#ffb03a" /><path d="M26 25.600L27.100 26.300L26.500 29.200L25.400 28.800Z" fill="#08060c" /><path d="M19.600 18.600L31 24.800L30 27.200L20.300 22.300Z" fill="#15131c" /><path d="M29.200 31.500L30.700 32.200L29.900 33.400Z" fill="#08060c" /></g><path d="M24.500 34.500Q32 38 39.500 34.500Q40 43 32 46.500Q24 43 24.500 34.500Z" fill="#5a0c1c" /><path d="M27.500 42.500Q32 39.500 36.500 42.500Q34.500 45.300 32 46.300Q29.500 45.300 27.500 42.500Z" fill="#e0506e" /><path d="M25.800 35.100L29.500 36.300L27.300 43.800Z" fill="#fff" /><g transform="matrix(-1 0 0 1 64 0)"><path d="M25.800 35.100L29.500 36.300L27.300 43.800Z" fill="#fff" /></g><path d="M32 42V50L29 54.500M32 50L35 54.500" fill="none" stroke="#e3122e" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/>'
];
const avSvg=(i,sz)=>`<svg class="avclip" viewBox="0 0 64 64" width="${sz}" height="${sz}" aria-hidden="true">${AVS[i]}</svg>`;
const okPh=p=>typeof p=="string"&&p.length<40000&&/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(p);
const okFr=f=>typeof f=="string"&&/^fr_[a-z]+$/.test(f);
// hesap başına son görünüm (en çok 3 hesap): çıkış yapıp yeniden girince resim beklenmeden gelir. Hesap silinince temizlenir (sunucu.js)
const lkMem=()=>{try{const a=JSON.parse(localStorage.getItem("fa_lkc")||"[]");return Array.isArray(a)?a.filter(x=>x&&x.u):[]}catch(e){return[]}};
const lkKeep=(u,a,p,f)=>{const o={u:u||null,a,p,f};try{localStorage.setItem("fa_look",JSON.stringify(o))}catch(e){__ce(e)}if(u)try{localStorage.setItem("fa_lkc",JSON.stringify([o,...lkMem().filter(x=>x.u!==u)].slice(0,3)))}catch(e){__ce(e)}};
const lkSelf=()=>{try{let o=JSON.parse(localStorage.getItem("fa_look")||"null");const cu=LKU||(typeof WAL!="undefined"&&WAL.u)||(typeof MEID!="undefined"&&MEID)||null;if(!o||!o.u||(cu?o.u!==cu:!localStorage.getItem("fa_nick")))o=cu&&lkMem().find(x=>x.u===cu)||null;return{a:o&&o.a!=null&&AVS[o.a]?+o.a:null,p:o&&okPh(o.p)?o.p:null,f:o&&okFr(o.f)?o.f:null}}catch(e){return{a:null,p:null,f:null}}};
const avH=(lk,sz,nick)=>{sz=sz||46;const st=`width:${sz}px;height:${sz}px`,fc=lk&&okFr(lk.f)?" fr-"+lk.f.slice(3):"";
 if(lk&&lk.p&&okPh(lk.p))return`<span class="pfa${fc}" style="${st}"><img alt="" src="${lk.p}"></span>`;
 if(lk&&lk.a!=null&&AVS[lk.a])return`<span class="pfa${fc}" style="${st}">${avSvg(lk.a,sz)}</span>`;
 if(nick==="Sen")nick=typeof ME!=="undefined"&&ME&&ME.nick||"";/* kendi resmi seçilmemişse adının baş harfi */
 const ch=nick?[...String(nick).trim()][0]:"";if(ch&&/[\p{L}\p{N}]/u.test(ch)){let h=0;for(const c of String(nick))h=(h*31+c.charCodeAt(0))%360;const hs=`background:linear-gradient(145deg,hsl(${h} 52% 52%),hsl(${h} 52% 32%));font:800 ${Math.round(sz*.46)}px/1 system-ui,sans-serif;font-style:normal;transform:none;color:#fff;text-shadow:0 1px 2px #0006`,H=ch.toLocaleUpperCase("tr");
  // çerçeve kendi zeminini çizer: harf çerçevenin içinde ayrı bir dairedir
  return fc?`<span class="pfa${fc}" style="${st}"><span class="pfh" style="${hs}">${H}</span></span>`:`<span class="pfa ini" style="${st};${hs}">${H}</span>`}
 return`<span class="pfa${fc}" style="${st}">${avSvg(0,sz)}</span>`};/* ad da yoksa düz simge yerine çizili karakter (kullanıcı istedi) */
let LOOK={},LKU=null;window.LVL=window.LVL||{};
const lvT=id=>{const l=id&&window.LVL[id];return l?`<span class="lvt">${l}</span>`:""};
const avL=(id,lk,sz,n)=>`<span class="lvw">${avH(lk,sz,n)}${lvT(id)}</span>`;window.avL=avL;window.lvT=lvT;
const BLK=(()=>{try{const a=JSON.parse(localStorage.getItem("fa_blk")||"[]");return Array.isArray(a)?a:[]}catch(e){__ce(e);return[]}})();
const blkHas=id=>!!id&&BLK.some(x=>x.id===id);window.blkHas=blkHas;
function blkSave(){try{localStorage.setItem("fa_blk",JSON.stringify(BLK.slice(-200)))}catch(e){__ce(e)}}
let BLKU="";
async function blkSync(){const sb=SBX();if(!sb||!sb.blkList)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}const u=s&&s.user&&s.user.id||"";if(!u||BLKU===u)return;BLKU=u;
 try{let own="";try{own=localStorage.getItem("fa_blkown")||""}catch(e){__ce(e)}
  const m=new Map();((await sb.blkList())||[]).forEach(x=>m.set(x.target,{id:x.target,n:String(x.nick||"").slice(0,16)}));
  if(!own||own===u){for(const x of BLK.slice()){if(m.has(x.id))continue;m.set(x.id,x);try{await sb.blkAdd(x.id,x.n)}catch(e){__ce(e)}}}
  BLK.length=0;m.forEach(v=>BLK.push(v));blkSave();try{localStorage.setItem("fa_blkown",u)}catch(e){__ce(e)}
  BLK.forEach(x=>{if(LOOK[x.id])LOOK[x.id].p=null})}catch(e){__ce(e)}}
window.blkSync=blkSync;
const LKF={};
async function looksLoad(ids){const sb=SBX();if(!sb||!sb.looksGet)return;const wt=new Set(),need=[...new Set(ids)].filter(i=>{if(i&&LKF[i]){wt.add(LKF[i]);return false}return i&&(!LOOK[i]||Date.now()-LOOK[i].t>60000)});
 if(need.length){const p=looks0(sb,need);need.forEach(i=>{LKF[i]=p});wt.add(p);p.finally(()=>need.forEach(i=>{if(LKF[i]===p)delete LKF[i]}))}await Promise.all(wt)}
async function looks0(sb,need){const lv=lvls0(sb,need),old={};need.forEach(i=>{old[i]=LOOK[i]});
 try{const r=await sb.looksGet(need);need.forEach(i=>{LOOK[i]={a:null,p:null,f:null,t:Date.now()}});(r||[]).forEach(x=>{LOOK[x.id]={a:x.avatar==null?null:+x.avatar,p:okPh(x.photo)&&!blkHas(x.id)?x.photo:null,f:okFr(x.frame)?x.frame:null,x:/^fx_[a-z]+$/.test(x.fx||"")?x.fx:null,u:UNV[x.un]?x.un:null,k:okKt(x.kt),t:Date.now()}});if(LKU&&need.includes(LKU)&&LOOK[LKU]){const l=LOOK[LKU];lkKeep(LKU,l.a,l.p,l.f)}}catch(e){need.forEach(i=>{LOOK[i]=old[i]&&!old[i].e?old[i]:{a:null,p:null,e:1,t:Date.now()-52000}})}
 if(LKU&&need.includes(LKU))try{acctDraw()}catch(e){__ce(e)}
 await lv}
async function lvls0(sb,need){try{if(sb.levelsGet){const r=await sb.levelsGet(need);need.forEach(i=>{window.LVL[i]=1});(r||[]).forEach(x=>{window.LVL[x.id]=+x.lvl||1});if(WAL&&WAL.u&&XP&&XP.x!=null)window.LVL[WAL.u]=lvOf(XP.x).l}}catch(e){__ce(e)}}
// oturum açılır açılmaz (sunucu.js) resim ve cüzdan birlikte istenir; menü çizildiğinde hazır olur
window.lkPre=u=>{if(!u)return Promise.resolve();LKU=u;if(WAL.u!==u)walLoad(true).then(()=>{if(WAL.u)return catLoad()}).then(()=>shTag()).catch(e=>__ce(e));return looksLoad([u]).catch(e=>__ce(e))};
setTimeout(()=>{if(window.__au)window.lkPre(window.__au)},0);
window.lkEnsure=async f=>{if(window.__lke)return;window.__lke=1;try{const sb=SBX();if(!sb)return;const s=await sb.session();if(!s)return;LKU=s.user.id;const o=LOOK[LKU];if(o&&Date.now()-o.t<60000){f&&acctDraw();return}await looksLoad([LKU]);acctDraw()}catch(e){__ce(e)}finally{window.__lke=0}};setTimeout(()=>window.lkEnsure(1),400);setTimeout(()=>window.lkEnsure(1),2500);
async function lookSave(a,p,f){const c=(WAL&&WAL.u&&LOOK[WAL.u])||lkSelf();if(a===undefined)a=c.a;if(p===undefined)p=c.p;if(f===undefined)f=c.f;
 const sb=SBX();let s=null;try{s=sb&&await sb.session()}catch(e){__ce(e)}
 if(s&&s.user)LKU=s.user.id;
 lkKeep(s&&s.user?s.user.id:null,a,p,f);
 if(s)LOOK[s.user.id]={a,p,f,t:Date.now()};
 let okS=false;try{if(!(sb&&sb.lookSet))throw 0;let ok=false,err=null;
  for(let t=0;t<3&&!ok;t++){try{await sb.lookSet(a,p,f);ok=true}catch(e){err=e;const m=String(e&&e.message||"");
   if(/çerçeve/i.test(m)&&f){f=null;continue}
   if(/fotoğraf/i.test(m)&&p){p=await shrinkPh(p);if(p)continue}
   break}}
  if(!ok)throw err;okS=true;
  if(s){LOOK[s.user.id]={a,p,f,t:Date.now()};lkKeep(s.user.id,a,p,f)}
 }catch(e){const m=e&&e.message?String(e.message):"";toast("Profil resmi kaydedilemedi"+(m?": "+m:"")+". Şimdilik yalnızca bu cihazda görünür.")}try{acctDraw()}catch(e){__ce(e)}return okS}
function shrinkPh(d){return new Promise(r=>{try{const im=new Image();im.onload=()=>{try{const c=document.createElement("canvas");c.width=c.height=120;const x=c.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,120,120);x.drawImage(im,0,0,120,120);r(c.toDataURL("image/jpeg",.6))}catch(e){r(null)}};im.onerror=()=>r(null);im.src=d}catch(e){r(null)}})}
// fotoğrafı kare kırpıp küçült
function photoJpeg(src,w,h){const c=document.createElement("canvas");c.width=c.height=160;const x=c.getContext("2d");const s=Math.min(w,h),sx=(w-s)/2,sy=(h-s)/2;x.fillStyle="#fff";x.fillRect(0,0,160,160);x.drawImage(src,sx,sy,s,s,0,0,160,160);
 let q=.75,d=c.toDataURL("image/jpeg",q);while(d.length>28000&&q>.3){q-=.1;d=c.toDataURL("image/jpeg",q)}return d}
const natAv=()=>!window.FetihNative||(window.FetihNative.lv&&window.FetihNative.lv()>=4);
function pickGallery(done){if(!natAv()){toast("Fotoğraf eklemek için uygulamayı güncellemen gerekiyor.");return}
 const i=document.createElement("input");i.type="file";i.accept="image/*";i.style.display="none";document.body.appendChild(i);
 i.onchange=async()=>{const f=i.files&&i.files[0];i.remove();if(!f)return;try{const u=URL.createObjectURL(f);const im=new Image();im.onload=()=>{try{done(photoJpeg(im,im.naturalWidth,im.naturalHeight))}catch(e){toast("Fotoğraf işlenemedi")}URL.revokeObjectURL(u)};im.onerror=()=>{URL.revokeObjectURL(u);toast("Fotoğraf açılamadı")};im.src=u}catch(e){toast("Fotoğraf açılamadı")}};
 i.click()}
function pickCamera(done){if(!natAv()){toast("Kamera için uygulamayı güncellemen gerekiyor.");return}
 if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){toast("Kamera bu cihazda kullanılamıyor.");return}
 navigator.mediaDevices.getUserMedia({video:{facingMode:"user",width:{ideal:640},height:{ideal:640}},audio:false}).then(st=>{
  const e=document.createElement("div");e.className="cfm cam";e.innerHTML='<div class="cfb camb"><b>Fotoğraf çek</b><div class="camv"><video playsinline muted autoplay></video></div><div class="tbn"><button class="sk">İptal</button><button class="nx">📷 Çek</button></div></div>';document.body.appendChild(e);
  const v=e.querySelector("video");v.srcObject=st;v.play().catch(()=>{});const stop=()=>{st.getTracks().forEach(t=>t.stop());e.remove()};
  e.querySelector(".sk").onclick=()=>{sfx("tikla");stop()};
  e.querySelector(".nx").onclick=()=>{sfx("tikla");if(!v.videoWidth){toast("Kamera hazır değil");return}try{const d=photoJpeg(v,v.videoWidth,v.videoHeight);stop();done(d)}catch(er){stop();toast("Fotoğraf alınamadı")}}
 }).catch(()=>toast("Kamera izni verilmedi."))}
// kalem düğmesiyle açılır: profil resmi ve arka plan (tb: "kt") bölümleri
async function avatarScreen(bk,tb){
 const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);
 let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const cur=()=>LOOK[s.user.id]||lkSelf();
 const gp=SB.gHas&&SB.gHas(s.user)?SB.gPic(s.user):"",gpc=()=>{try{return localStorage.getItem("fa_gph_"+s.user.id)||""}catch(e){return""}};
 const gpM=()=>{if(gp&&!(s.user.user_metadata||{}).gp)SB.metaSet({gp:1}).catch(e=>__ce(e))};
 let son=null;const sh=(t,h)=>{const b=shell(t,"",h);if(son!=null)b.style.animation="none";son=h;return b};
 const draw=oto=>{const c=cur(),gc=gpc();const hd=`<div class="avh"><button class="stb${tb=="kt"?"":" on"}" data-tb="av">Profil Resmi</button><button class="stb${tb=="kt"?" on":""}" data-tb="kt">Arka Plan</button><small>${tb=="kt"?"Set tamamlayarak kazanılır":"Bir hayvan seç ya da fotoğraf ekle"}</small></div>`,tw=b=>{b.parentNode.classList.add("wd");b.querySelectorAll("[data-tb]").forEach(x=>x.onclick=()=>{sfx("tikla");tb=x.dataset.tb;draw()});[...b.querySelectorAll("button.mi")].pop().onclick=()=>{sfx("tikla");bk?bk():profileScreen()}};
  if(tb=="kt"){const o=document.querySelector("#menu .avh~.env")?$("menu").scrollTop:0,h=`${hd}<div class="env">${ktGrid(c,nk)}</div>${btn("‹","Geri")}`;if(oto===1&&h===son)return;const b=sh("Arka Plan",h);tw(b);$("menu").scrollTop=o;shWire(b,()=>draw(),()=>draw());ktSee(b);b.querySelectorAll("[data-ks]").forEach(x=>x.onclick=()=>{sfx("tikla");ktGo(x.dataset.ks,()=>avatarScreen(bk,"kt"))});return}
  const h=`${hd}<div class="avx"><div class="avl"><div class="avcur">${avH(c,88,nk)}</div><div class="avk"><button data-k="cam"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13.5" r="3.5"/></svg><span>Kamera</span></button><button data-k="gal"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/></svg><span>Galeri</span></button></div><p class="avnote">Fotoğrafın oyundaki tüm oyuncular tarafından görülür.</p></div><div class="avg2">${gp?`<button class="avb avim${c.p&&gc&&c.p===gc?" on":""}" data-k="gg" title="Google profil resmi"><img alt="" referrerpolicy="no-referrer" src="${esc(gc||gp)}"></button>`:""}<button class="avb avim${c.a==null&&!c.p?" on":""}" data-k="lt" title="Baş harf">${avH({a:null,p:null,f:null},52,nk)}</button>${AVS.map((_,i)=>{if(AVPRE[i]&&!shVis(AVPRE[i]))return"";const lk=AVPRE[i]&&!WAL.own.includes(AVPRE[i]);return`<button class="avb${c.a===i&&!c.p?" on":""}${lk?" lck":""}" data-i="${i}" title="${AVN[i]}">${avSvg(i,52)}${lk?`<u>${VLK}</u>`:""}</button>`}).join("")}</div></div>${btn("‹","Geri")}`;if(oto===1&&h===son)return;const o=son!=null&&document.querySelector("#menu .avg2")?$("menu").scrollTop:0,b=sh("Profil Resmi",h);$("menu").scrollTop=o;
  tw(b);
  b.querySelectorAll(".avb[data-i]").forEach(x=>x.onclick=async()=>{sfx("tikla");const i=+x.dataset.i;if(AVPRE[i]&&!WAL.own.includes(AVPRE[i])){window.jsRet=()=>avatarScreen(bk);shopScreen("av");return}await lookSave(i,null);gpM();draw()});
  const set=async d=>{await lookSave(null,d);gpM();draw()};
  const gg=b.querySelector('[data-k="gg"]');if(gg)gg.onclick=async()=>{sfx("tikla");let d=gpc();if(!d){try{d=await gJpeg(gp);try{localStorage.setItem("fa_gph_"+s.user.id,d)}catch(e){__ce(e)}}catch(e){toast(String(e&&e.message||e));return}}set(d)};
  b.querySelector('[data-k="lt"]').onclick=async()=>{sfx("tikla");await lookSave(null,null);gpM();draw()};
  b.querySelector('[data-k="cam"]').onclick=()=>{sfx("tikla");pickCamera(set)};
  b.querySelector('[data-k="gal"]').onclick=()=>{sfx("tikla");pickGallery(set)}};
 draw();await Promise.allSettled([looksLoad([s.user.id]),walLoad(),catLoad()]);if($("menu").querySelector(".avh"))draw(1)}
async function avAsk(n){n=n||0;if(avAsk.p)return;const m=$("menu");if(document.body.matches(".egm,.tutm")||!m||!m.classList.contains("mm")||document.body.classList.contains("ing"))return;
 if(document.querySelector(".cfm,#bk,#gacv")){if(n<4)setTimeout(()=>avAsk(n+1),3500);return}
 const SB=SBX();if(!SB||!SB.looksGet)return;avAsk.p=1;
 try{const ss=await SB.session();if(!ss||!ss.user)return;const id=ss.user.id,k="fa_avq_"+id;let d=null;try{d=localStorage.getItem(k)}catch(e){__ce(e)}if(d)return;
  const r=await SB.looksGet([id]),x=(r||[]).find(q=>q.id===id);if(x&&(x.avatar!=null||okPh(x.photo)))return;
  const l=lkSelf();if(l.a!=null||l.p)return;
  if(document.querySelector(".cfm,#bk")||document.body.classList.contains("ing")||!m.classList.contains("mm"))return;
  let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
  try{localStorage.setItem(k,"1")}catch(e){__ce(e)}
  const e=document.createElement("div");e.className="cfm";e.innerHTML='<div class="cfb"><div style="display:flex;justify-content:center;margin:2px 0 12px">'+avH(l,84,nk)+'</div><b>Profilini Seç</b><p>Oyuncular seni profil resminle görür.</p><div class="tbn"><button class="sk">Sonra</button><button class="nx">Profil Resmi Seç</button></div></div>';
  document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector(".nx").onclick=()=>{sfx("tikla");e.remove();avatarScreen()}
 }catch(e){__ce(e)}finally{avAsk.p=0}}
window.avAsk=avAsk;
// ===== ALTIN & MAĞAZA =====
const SHOP=[
 ["jks1","jk","Şıklı Joker Slotu","3. şıklı joker hakkı",800],
 ["jks2","jk","Tahmin Joker Slotu","2. tahmin joker hakkı",800],
 ["jks3","jk","Harita Joker Slotu","Harita joker hakkı",900],
 ["jk4","jk","Doğru Cevap","Kalıcı olarak açılır",900],
 ["jk5","jk","Tam Cevap","Kalıcı olarak açılır",900],
 ["jk7","jk","Kategori","Kalıcı olarak açılır",500],
 ["jk8","jk","Casus","Kalıcı olarak açılır",900],
 ["jk9","jk","Soru Değiştir","Kalıcı olarak açılır",700],
 ["jk11","jk","Çifte Saldırı","Kalıcı olarak açılır",900],
 ["jk13","jk","Sabotaj","Kalıcı olarak açılır",500],
 ["jk16","jk","Kalkan","Kalıcı olarak açılır",700],
 ["jk17","jk","Köprü","Kalıcı olarak açılır",500],
 ["jk18","jk","İki Deneme","Kalıcı olarak açılır",700],
 ["fr_gumus","fr","Gümüş Çerçeve","Profil resmine gümüş çerçeve",120],
 ["fr_altin","fr","Altın Çerçeve","Profil resmine parlak altın çerçeve",200],
 ["fr_ates","fr","Ateş Çerçevesi","Nabız gibi atan ateş çerçevesi",300],
 ["fr_gok","fr","Gökkuşağı Çerçeve","Renk renk akan çerçeve",400],
 ["fr_elmas","fr","Elmas Çerçeve","Kesme elmaslarla süslü çerçeve",500],
 ["av_kurt","av","Kurt","Özel avatar",250,11],
 ["av_kaplan","av","Kaplan","Özel avatar",250,12],
 ["av_boga","av","Boğa","Özel avatar",250,13],
 ["av_ejder","av","Ejderha","Özel avatar",400,14],
 ["av_aslan","av","Aslan Kral","Özel avatar",0,16],
 ["av_sahin","av","Şahin","Özel avatar",0,17],
 ["av_kopek","av","Köpek Balığı","Özel avatar",0,18],
 ["av_panter","av","Panter","Özel avatar",0,19],
 ["av_kobra","av","Kobra","Özel avatar",0,20],
 ["fr_celik","fr","Çelik Çerçeve","Dört yönü perçinli çelik çerçeve",0],
 ["fr_yildirim","fr","Yıldırım Çerçevesi","Elektrik akan çerçeve",0],
 ["fr_dalga","fr","Dalga Çerçevesi","Profil resmini dalgalar sarar",0],
 ["fr_golge","fr","Gölge Çerçevesi","Karanlık alevlerden çerçeve",0],
 ["fr_kum","fr","Kum Çerçevesi","Turkuaz taşlı altın çerçeve",0],
 ["fr_demir","fr","Demir Çerçeve","Sivri uçlu dövme demir çerçeve",0],
 ["av_anka","av","Anka","Sezon 1 koleksiyon profil avatarı",0,15],
 ["fr_kor","fr","Kor Halkası","Kızgın kor parçalarıyla yanan çerçeve",0],
 ["fr_ejder","fr","Ejder Çerçevesi","Ejder Ateşi setinin çerçevesi",0],
 ["fr_kutup","fr","Kutup Tacı","Kutup Fırtınası setinin çerçevesi",0],
 ["fr_sultan","fr","Altın Taç","Altın Çağ setinin çerçevesi",0],
 ["fr_fatih","fr","Büyük Fetih Çerçevesi","Büyük Fetih setinin çerçevesi",0],
 ["fr_firtina","fr","Fırtına Kanatları","Fırtına setinin çerçevesi",0],
 ["fr_okyanus","fr","Okyanus Tacı","Derin Sular setinin çerçevesi",0],
 ["fr_ay","fr","Ay Tacı","Gece Avcısı setinin çerçevesi",0],
 ["fr_firavun","fr","Firavun Tacı","Çöl setinin çerçevesi",0],
 ["fr_boynuz","fr","Arena Boynuzları","Demir Arena setinin çerçevesi",0],
 ["fr_anka","fr","Anka Kanatları","Sezon 1 koleksiyon çerçevesi",0],
 ["fx_anka","fx","Anka Yükselişi","Sezon 1 koleksiyon fetih efekti",0],
 ["fx_yok","fx","Standart","Varsayılan fetih efekti",0],
 ["fx_alev","fx","Alev Fethi","Bölge aldığında alevler yükselir",250],
 ["fx_yildiz","fx","Yıldız Yağmuru","Bölge aldığında yıldızlar saçılır",250],
 ["fx_simsek","fx","Şimşek","Bölge aldığında şimşek çakar",300],
 ["fx_konfeti","fx","Konfeti","Bölge aldığında konfeti patlar",200],
 ["fx_altin","fx","Altın Yağmuru","Bölge aldığında altın paralar saçılır",350],
 ["fx_kilic","fx","Kılıç Darbesi","Bölge aldığında kılıçlar çapraz iner",350],
 ["fx_buz","fx","Buz Patlaması","Bölge aldığında buz kristalleri dağılır",300],
 ["fx_dalga","fx","Dev Dalga","Bölge aldığında dev bir dalga kıyıya vurur",0],
 ["fx_pence","fx","Gölge Pençesi","Bölge aldığında karanlıktan pençeler iner",0],
 ["fx_kum","fx","Kum Fırtınası","Bölge aldığında kum hortumu yükselir",0],
 ["fx_sarsinti","fx","Deprem","Bölge aldığında savaş çekici yeri yarar",0],
 ["rc_yok","rc","Standart","Atanan takım rengi",0],
 ["rc_mor","rc","Mor","Bölgeleriniz ve kaleniz mor renkte görünür",150],
 ["rc_turuncu","rc","Turuncu","Bölgeleriniz ve kaleniz turuncu renkte görünür",150],
 ["rc_turkuaz","rc","Turkuaz","Bölgeleriniz ve kaleniz turkuaz renkte görünür",150],
 ["rc_pembe","rc","Pembe","Bölgeleriniz ve kaleniz pembe renkte görünür",150],
 ["rc_altin","rc","Altın","Bölgeleriniz ve kaleniz altın sarısı renkte görünür",200],
 ["rc_gece","rc","Gece","Bölgeleriniz ve kaleniz koyu lacivert renkte görünür",200],
 ["bay_yok","bay","Bayraksız","Başkentte bayrak gösterilmez",0],
 ["bay_kartal","bay","Kartal Bayrağı","Başkentin üzerinde kartal amblemi dalgalanır",200],
 ["bay_aslan","bay","Aslan Bayrağı","Başkentin üzerinde aslan amblemi",200],
 ["bay_kurt","bay","Kurt Bayrağı","Başkentin üzerinde kurt amblemi",200],
 ["bay_kaplan","bay","Kaplan Bayrağı","Başkentin üzerinde kaplan amblemi",200],
 ["bay_boga","bay","Boğa Bayrağı","Başkentin üzerinde boğa amblemi",200],
 ["bay_ejder","bay","Ejderha Bayrağı","Başkentin üzerinde ejderha amblemi",250],
 ["mu_klasik","mu","Klasik Fanfar","Varsayılan zafer sesi",0],
 ["mu_mehter","mu","Mehter Marşı","Nefesli çalgılarla fetih marşı",300],
 ["mu_epik","mu","Epik Fanfar","Orkestrayla görkemli zafer",300],
 ["mu_nese","mu","Neşeli Kutlama","Parlak ve şen bir zafer melodisi",200],
 ["mu_canlar","mu","Zafer Çanları","Fanfar ve çan sesleriyle zafer",250],
 ["mu_ejder","mu","Ejder Kükreyişi","Karanlık ve görkemli orkestra",0],
 ["mu_firtina","mu","Fırtına Marşı","Gök gürültüsüyle başlayan orkestra marşı",0],
 ["mu_deniz","mu","Kaptanın Zaferi","Dalga sesi, gemi çanı ve trompet",0],
 ["mu_golge","mu","Gölge Adımları","Koto ve bambu flütle gizemli ezgi",0],
 ["mu_col","mu","Çöl Rüzgârı","Gizemli doğu ezgisi",0],
 ["mu_savas","mu","Savaş Davulları","Arenayı titreten davullar ve fanfar",0],
 ["mu_anka","mu","Küllerden Doğuş","Sezon 1 koleksiyon zafer müziği",0]
];
window.CHPK={sp:[
 {id:"sp1",d:"Kibar ve sportmen",n:"Nazik Oyuncu",pr:150,t:["Güzel oyundu","Tebrikler, hak ettin","İyi şanslar","Sağ ol","Keyifli maçtı","Rica ederim"]},
 {id:"sp2",d:"Rakibine meydan oku",n:"Rekabet",pr:200,t:["Bu bölge benim","Başkentini alıyorum","Sınırlarını koru","Meydan okuyorum","Arenaya hoş geldin","Sıra sende"]},
 {id:"sp3",d:"Maça neşe katar",n:"Esprili",pr:200,t:["Tamamen tahmindi","Süreyle aram iyi değil","Bu soru beni aştı","Şans bugün benden yana","Joker imdada yetişti","Cevap dilimin ucundaydı"]},
 {id:"sp4",d:"Hamlelerini anlat",n:"Stratejist",pr:250,t:["Plan yapıyorum","Önce başkenti koru","Sınır bölgeyi seçiyorum","Hamle sırası bende","Jokeri saklıyorum","Strateji hazır"]},
 {id:"sp5",d:"Zaferini duyur",n:"Zafer Nidaları",pr:250,t:["Zafer çok yakın","Fetih sürüyor","Bugün tarih yazılıyor","Sancak artık bizde","Arenanın hâkimi benim","Taht sahibini buldu"]},
 {id:"sp6",d:"Samimi ve sıcak",n:"Dostluk",pr:150,t:["Rövanş alalım mı?","Seninle oynamak güzel","Bir el daha","Kolay gelsin","Bugün şanslı günüm","Güzel mücadeleydi"]}],
 em:[{id:"em1",f:["Havalı","Kral","Uykulu","Çapkın","Şakacı"],n:"Havalı Yüzler",pr:300,d:"Güneş gözlüklü, kral, uykulu, göz kırpan ve dil çıkaran 5 özel tepki"},
 {id:"em2",f:["Hayran","Düşünen","Üşüyen","Korkmuş","Şeytan"],n:"Muzip Yüzler",pr:300,d:"Yıldız gözlü, düşünen, üşüyen, korkmuş ve şeytan 5 özel tepki"}]};
CHPK.sp.forEach(x=>SHOP.push([x.id,"sp",x.n,"6 hazır mesaj: "+x.t.join(" · "),x.pr]));CHPK.em.forEach(x=>SHOP.push([x.id,"em",x.n,x.d,x.pr]));
const RC_SOON=true;
// ===== KATALOG: nadirlik, unvan, set, sezon. Fiyat, seviye ve indirimler sunucudan gelir (shop_state). O fonksiyon yoksa yeni ürünler görünmez =====
const RRN=["","Sıradan","Nadir","Destansı","Efsanevi"],RAR=/*RAR*/{jk4:4,jk5:4,jk7:1,jk8:2,jk9:2,jk11:4,jk13:3,jk16:3,jk17:2,jk18:2,jks1:2,jks2:3,jks3:3,fr_gumus:1,fr_altin:2,fr_ates:2,fr_gok:2,fr_elmas:3,fr_kor:4,av_kurt:2,av_kaplan:3,av_boga:2,av_ejder:3,av_anka:4,fx_konfeti:1,fx_alev:2,fx_yildiz:2,fx_simsek:2,fx_altin:2,fx_kilic:2,fx_buz:3,fx_anka:4,mu_nese:1,mu_canlar:1,mu_epik:2,mu_mehter:3,av_aslan:3,av_sahin:2,av_kopek:2,av_panter:2,av_kobra:3,fr_celik:2,fr_yildirim:3,fr_dalga:3,fr_golge:3,fr_kum:3,fr_demir:3,fx_dalga:2,fx_pence:3,fx_kum:3,fx_sarsinti:2,mu_ejder:2,mu_firtina:2,mu_deniz:2,mu_golge:1,mu_col:2,mu_savas:2,mu_anka:4,un_firtina:2,un_deniz:2,un_golge:3,un_col:3,un_demir:3,fr_sultan:3,fr_kutup:3,fr_firtina:3,fr_okyanus:3,fr_ay:3,fr_firavun:3,fr_boynuz:3,fr_ejder:3,fr_fatih:4,fr_anka:4,un_akinci:1,un_muhafiz:1,un_sancak:2,un_bilge:2,un_hazine:2,un_kuzey:2,un_strateji:3,un_ejder:3,un_serdar:3,un_efendi:4,un_fatih:4,un_cihan:4,un_anka:4,rc_mor:2,rc_turuncu:2,rc_turkuaz:2,rc_pembe:2,rc_altin:3,rc_gece:3,sp1:1,sp6:1,sp2:1,sp3:1,sp4:1,sp5:1,em1:2,em2:2}/*RAR*/;
const UNV={un_akinci:"Akıncı",un_muhafiz:"Muhafız",un_sancak:"Sancaktar",un_bilge:"Bilge",un_hazine:"Hazinedar",un_kuzey:"Kuzey Bekçisi",un_strateji:"Strateji Ustası",un_ejder:"Ejder Süvarisi",un_serdar:"Serdar",un_fatih:"Fatih",un_efendi:"Arenanın Efendisi",un_cihan:"Cihan Hakimi",un_firtina:"Fırtına Habercisi",un_deniz:"Deniz Kurdu",un_golge:"Gölge Avcısı",un_col:"Çöl Hükümdarı",un_demir:"Sarsılmaz",un_anka:"Küllerinden Doğan"};
SHOP.push(["un_yok","un","Unvansız","Adının altında unvan görünmez",0]);for(const k in UNV)SHOP.push([k,"un",UNV[k],k=="un_anka"?"Sezon 1 koleksiyon unvanı":"Adının altında görünür",0]);
// her set beş parça: avatar, çerçeve, fetih efekti, zafer müziği, unvan. nw: v298 ile eklenen parça, o sunucu yoksa set dört parçayla gösterilir
const SETS=[
 {id:"altin",n:"Altın Çağ",a:16,it:["av_aslan","fr_altin","fx_altin","mu_epik","un_hazine"],nw:"av_aslan",rw:"fr_sultan"},
 {id:"kutup",n:"Kutup Fırtınası",a:11,it:["av_kurt","fr_elmas","fx_buz","mu_canlar","un_kuzey"],nw:"mu_canlar",rw:"fr_kutup"},
 {id:"firtina",n:"Fırtına",a:17,it:["av_sahin","fr_yildirim","fx_simsek","mu_firtina","un_firtina"],rw:"fr_firtina"},
 {id:"deniz",n:"Derin Sular",a:18,it:["av_kopek","fr_dalga","fx_dalga","mu_deniz","un_deniz"],rw:"fr_okyanus"},
 {id:"gece",n:"Gece Avcısı",a:19,it:["av_panter","fr_golge","fx_pence","mu_golge","un_golge"],rw:"fr_ay"},
 {id:"col",n:"Çöl",a:20,it:["av_kobra","fr_kum","fx_kum","mu_col","un_col"],rw:"fr_firavun"},
 {id:"demir",n:"Demir Arena",a:13,it:["av_boga","fr_demir","fx_sarsinti","mu_savas","un_demir"],rw:"fr_boynuz"},
 {id:"ejder",n:"Ejder Ateşi",a:14,it:["av_ejder","fr_ates","fx_alev","mu_ejder","un_ejder"],nw:"mu_ejder",rw:"fr_ejder"},
 {id:"fetih",n:"Büyük Fetih",a:12,it:["av_kaplan","fr_celik","fx_kilic","mu_mehter","un_fatih"],nw:"fr_celik",rw:"fr_fatih"},
 {id:"anka",n:"Sezon 1: Anka",a:15,it:["av_anka","fr_kor","fx_anka","mu_anka","un_anka"],nw:"mu_anka",rw:"fr_anka"}];
// v300: rf (gösterişli çerçeve) setin kendi parçası olur, ödül satılmayan set kartıdır (kt_<set>): kart, maça giriş gösterisi ve rozet. SQL çalışana kadar eski düzen sürer.
SETS.forEach(x=>{x.al=x.it;x.rf=x.rw;x.nf=x.al.map(i=>/^fr_/.test(i)?x.rf:i)});
const SZS=SETS.find(x=>x.id=="anka"),SZI=SZS.nf,RWF=new Set(SETS.map(x=>x.rf)),RWD={},rwSet=()=>{for(const k in RWD)delete RWD[k];SETS.forEach(x=>RWD[x.rw]=x)};rwSet();
// v298 ürünleri: sunucu kataloğunda yoksa mağazada görünmez
const N298=new Set(["av_aslan","mu_ejder","fr_celik","mu_anka",...SETS.filter(x=>!x.nw).flatMap(x=>[...x.al,x.rw]).filter(i=>!["fx_simsek","av_boga"].includes(i))]),v298=()=>!!CAT&&!!CAT.it.av_aslan;
const v300=()=>!!CAT&&!!CAT.it.fr_sultan;
// halkanın dışına taşan çerçeveler mağazada küçültülür
const tacF=id=>RWF.has(id)||N298.has(id)||id=="fr_kor"||id=="fr_elmas";
const NEWI=new Set(["fr_kor",...SZI,...N298,...RWF,...SETS.map(x=>"kt_"+x.id),...SHOP.filter(x=>x[1]=="un").map(x=>x[0])]);
let CAT=null;
const catNow=()=>Date.now()+(CAT&&CAT.df||0),tn=n=>Number(n||0).toLocaleString("tr-TR");
const szSt=()=>!CAT||!CAT.sf?"":catNow()<CAT.sf?"once":catNow()<CAT.st?"acik":"bitti";
const shVis=id=>!NEWI.has(id)||(!!CAT&&(!N298.has(id)||v298())&&(!(SZI.includes(id)||id=="kt_anka")||WAL.own.includes(id)||szSt()!="bitti"));
const dlOf=id=>CAT&&CAT.u===WAL.u&&catNow()<CAT.de?CAT.dl.find(d=>d[0]==id):null,prOf=it=>{const d=dlOf(it[0]);return d?d[2]:it[4]};
const unT=id=>UNV[id]?`<span class="unv r${RAR[id]||1}" data-t="${UNV[id]}">${UNV[id]}</span>`:"",unOf=u=>u&&u===WAL.u?WAL.eq&&WAL.eq.un:u&&LOOK[u]&&LOOK[u].u,unL=u=>{const t=unT(unOf(u));return t?`<em class="unl">${t}</em>`:""};
function catSet(c){CAT=c;for(const x of SHOP){const v=c.it[x[0]];if(v){x[4]=+v[0];JLV[x[0]]=+v[1]||0;RAR[x[0]]=+v[2]||1}}for(const x of SETS){const n=v300();x.it=n?x.nf:v298()||!x.nw?x.al:x.al.filter(i=>i!=x.nw);x.rw=n?"kt_"+x.id:x.rf}rwSet()}
async function catLoad(yeni){const sb=SBX();if(!sb||!sb.shopState||yeni===0&&CAT&&CAT.u===WAL.u&&Date.now()-CAT.t<30000)return;const r=await sb.shopState();if(!r||!r.items)return;
 catSet({u:WAL.u,it:r.items,dl:r.deals||[],df:Date.parse(r.now)-Date.now(),de:Date.parse(r.day_end),sf:Date.parse(r.season_from),st:Date.parse(r.season_to),so:+r.set_off||0,t:Date.now()});try{localStorage.setItem("fa_cat",JSON.stringify(CAT))}catch(e){__ce(e)}
 if(r.set){WAL.own.includes(r.set)||WAL.own.push(r.set);walSave();setDone(r.set)}}
const SHT=()=>[...(CAT?[["on","Öne Çıkanlar"],["st","Setler"]]:[]),...(CAT&&szSt()!="bitti"?[["sz",szAd(1)]]:[]),["jk","Jokerler"],...(CAT?[["un","Unvanlar"]]:[]),["fr","Çerçeveler"],["av","Avatarlar"],["fx","Fetih Efekti"],["mu","Zafer Müziği"],["rc","Takım Rengi"],["sp","Konuşma Paketleri"],["em","Emoji Paketleri"],["info","Altın Kazan"]];
const AVPRE={11:"av_kurt",12:"av_kaplan",13:"av_boga",14:"av_ejder",15:"av_anka",16:"av_aslan",17:"av_sahin",18:"av_kopek",19:"av_panter",20:"av_kobra"};
let WAL={g:null,own:[],eq:{},u:null,t:0};
try{const o=JSON.parse(localStorage.getItem("fa_wal")||"null");if(o&&Array.isArray(o.own))WAL=Object.assign(WAL,{g:o.g,own:o.own,eq:o.eq||{},u:o.u})}catch(e){__ce(e)}
window.setTimeout(()=>{try{const c=JSON.parse(localStorage.getItem("fa_cat")||"null");if(c&&c.it&&!CAT)catSet(c)}catch(e){__ce(e)}},0);
const walSave=()=>{try{localStorage.setItem("fa_wal",JSON.stringify({g:WAL.g,own:WAL.own,eq:WAL.eq,u:WAL.u}))}catch(e){__ce(e)}};
const lvNeed=n=>100+50*(n-1);
function lvOf(x){x=Math.max(0,+x||0);let l=1,n=100;while(x>=n&&l<999){x-=n;l++;n=lvNeed(l)}return{l,c:x,n}}
let XP=null;try{XP=JSON.parse(localStorage.getItem("fa_xp")||"null")}catch(e){__ce(e)}
const xpOk=()=>XP&&XP.x!=null&&(!WAL.u||XP.u===WAL.u);
function xpSet(v){if(v==null)return;XP={x:+v,u:WAL.u};if(WAL.u)window.LVL[WAL.u]=lvOf(XP.x).l;try{localStorage.setItem("fa_xp",JSON.stringify(XP))}catch(e){__ce(e)}xpDraw()}
function xpDraw(){try{const c=document.querySelector("#ab3 .pin2");if(c&&xpOk()){const o=c.querySelector("small");const t=document.createElement("span");t.innerHTML=window.xpSmall();if(o)o.replaceWith(t.firstChild);else c.appendChild(t.firstChild)}const p=document.getElementById("plv");if(p)p.outerHTML=xpHTML()}catch(e){__ce(e)}}
function xpHTML(){if(!xpOk())return'<div id="plv"></div>';const v=lvOf(XP.x);return`<div id="plv" class="plv"><div class="pvh"><span class="pvl">Seviye ${v.l}</span><span class="pvx">${v.c} / ${v.n} TP</span></div><div class="plt"><i style="width:${Math.max(3,Math.round(v.c*100/v.n))}%"></i></div></div>`}
window.xpHTML=xpHTML;window.xpDraw=xpDraw;window.xpSmall=()=>{if(!xpOk())return"";const v=lvOf(XP.x);return`<small class="clv"><em>Seviye ${v.l}</em><i><u style="width:${Math.max(4,Math.round(v.c*100/v.n))}%"></u></i></small>`};
async function xpLoad(){const sb=SBX();if(!sb||!sb.xpMe)return;try{const r=await sb.xpMe();if(r&&r.xp!=null)xpSet(r.xp)}catch(e){__ce(e)}}
async function xpEarn(kind,amt,key){const sb=SBX();if(!sb||!sb.xpEarn||!(amt>0))return null;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return null;
 try{const r=await sb.xpEarn(kind,Math.round(amt),key||null);if(r&&r.xp!=null){xpSet(r.xp);if(r.gold!=null&&r.reward>0){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}if(r.up)setTimeout(()=>lvUp(r.level,r.reward),1400)}return r}catch(e){return null}}
const lvCel=()=>{const u="lc"+(++BU);return`<svg viewBox="4 14 192 172" aria-hidden="true"><defs><linearGradient id="${u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c0"/><stop offset=".45" stop-color="#f3bf45"/><stop offset="1" stop-color="#8f5a10"/></linearGradient><radialGradient id="${u}b" cx=".5" cy=".3" r=".85"><stop offset="0" stop-color="#2f6699"/><stop offset=".6" stop-color="#123560"/><stop offset="1" stop-color="#071a33"/></radialGradient></defs>${vMir(vLeaf(100,96,74,112,236,10,"#f0b93c","#6b4110"))}<circle cx="100" cy="96" r="58" fill="url(#${u})" stroke="#38210a" stroke-width="1.6"/><circle cx="100" cy="96" r="50" fill="url(#${u}b)" stroke="#38210a" stroke-width="1.6"/><circle cx="100" cy="96" r="46.500" fill="none" stroke="#ffe6a0" stroke-opacity=".45"/><path d="M100 153L106.500 165.500 120 167.500 110 177 112.500 190 100 183.500 87.500 190 90 177 80 167.500 93.500 165.500Z" transform="translate(30 50.500) scale(.7)" fill="url(#${u})" stroke="#38210a" stroke-width="1.600" stroke-linejoin="round"/></svg>`};
function lvUp(l,rw){if(document.querySelector(".ovl.lvu"))return;const e=document.createElement("div");e.className="ovl lvu";e.innerHTML=`<div class="lvx"><div class="lvr"></div><small>Seviye Atladın</small><div class="lvn">${lvCel()}<b${l>99?' class="u"':""}>${l}</b></div>${rw>0?`<div class="lvg">${GC(pcU(22))}<b>+${rw}</b></div>`:""}</div>`;document.body.appendChild(e);try{sfx("sira")}catch(x){__ce(x)}const c=()=>{if(e.isConnected){e.classList.add("out");setTimeout(()=>e.remove(),300)}};e.onclick=c;setTimeout(c,3600)}
function xpChip(r){const en=document.querySelector(".ovl.end .enb");if(!en||en.querySelector(".xpn"))return;const v=lvOf(r.xp),v0=lvOf(Math.max(0,r.xp-r.added)),d=document.createElement("div");d.className="xpn";d.innerHTML=`<span class="plb">${v0.l}</span><div class="plr"><small><b>+${r.added} TP</b><em>${r.not||v.c+" / "+v.n}</em></small><div class="plt"><i style="width:${v0.l<v.l?0:Math.round(v0.c*100/v0.n)}%"></i></div></div>`;en.insertBefore(d,en.querySelector(".eb"));const bar=d.querySelector(".plt i"),nb=d.querySelector(".plb");setTimeout(()=>{bar.style.width=Math.round(v.c*100/v.n)+"%";nb.textContent=v.l},350)}
window.walReset=()=>{LKU=null;XP=null;SHT0=0;try{localStorage.removeItem("fa_xp")}catch(e){__ce(e)}WAL={g:null,own:[],eq:{},u:null,t:0};LOOK={};try{localStorage.removeItem("fa_wal")}catch(e){__ce(e)}};window.walG=()=>WAL.g;window.walD=()=>WAL.g==null?"…":(WAL.adm?"∞":WAL.g);window.WOWN=id=>WAL.own.includes(id);
// kullanıcı adı değiştirme ücreti (sunucuda change_nick ile aynı olmalı)
const nkPr=()=>WAL.adm?0:200;
function nickAsk(o,v){const pr=nkPr(),have=WAL.g||0,ok=WAL.adm||have>=pr,e=document.createElement("div");e.className="shq";
 e.innerHTML=`<div class="shc nka"><b class="shn">Kullanıcı Adını Değiştir</b><div class="nkc"><span>${esc(o||"")}</span><i>›</i><b>${esc(v)}</b></div><div class="shpc">${GC(20)}<b>${tn(pr)}</b></div>${WAL.adm?"":ok?`<div class="shbl"><span>Bakiye</span><b>${tn(have)}</b><i>›</i><b class="shnw">${tn(have-pr)}</b></div>`:`<div class="shlw"><div class="shbar"><i style="width:${Math.max(4,Math.min(100,have/pr*100))}%"></i></div><span>${tn(pr-have)} altın eksik</span></div>`}<div class="err" id="nke"></div><div class="shbt"><button class="shx">${ok?"Vazgeç":"Kapat"}</button><button class="shy${ok?"":" shw"}">${ok?"Değiştir":"Altın Kazan"}</button></div></div>`;document.body.appendChild(e);
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200)},y=e.querySelector(".shy"),er=e.querySelector("#nke");
 e.onclick=ev=>{if(ev.target===e&&!y.disabled){sfx("tikla");cl()}};e.querySelector(".shx").onclick=()=>{if(y.disabled)return;sfx("tikla");cl()};
 y.onclick=async()=>{sfx("tikla");if(!ok){cl();window.jsRet=()=>api.changeNick(WAL.u,o);shopScreen("info");return}
  y.disabled=true;y.textContent="Kaydediliyor…";er.textContent="";
  try{const SB=SBX(),r=await SB.nickChange(v,pr);if(r&&r.gold!=null&&!WAL.adm){WAL.g=+r.gold;WAL.t=Date.now();walSave()}
   try{localStorage.setItem("fa_nick",v)}catch(x){__ce(x)}try{ME.nick=v}catch(x){__ce(x)}SB.metaSet({nick:v}).catch(x=>__ce(x));
   try{sfx("badge")}catch(x){__ce(x)}try{acctDraw()}catch(x){__ce(x)}cl();toast("Kullanıcı adın değiştirildi");api.account()}
  catch(x){y.disabled=false;y.textContent="Değiştir";er.textContent=String(x&&x.message||x);walLoad(true).catch(z=>__ce(z))}}}
const walApply=r=>{if(!r)return;WAL.g=+r.gold||0;WAL.adm=!!r.admin;WAL.nm=!!r.normal;WAL.own=WAL.adm?[...SHOP.map(x=>x[0]),...SETS.map(x=>"kt_"+x.id)]:(Array.isArray(r.owned)?r.owned:[]);WAL.eq=r.equipped&&typeof r.equipped=="object"?r.equipped:{};WAL.t=Date.now();walSave();walMenu();if(MW=="game"&&MF<3)window.muHaz()};
function walMenu(){try{const b=[...document.querySelectorAll("#menu .mi")].find(x=>{const t=x.querySelector("b");return t&&t.textContent=="Mağaza"});if(b){const s=b.querySelector("small");if(s)s.innerHTML=WAL.g==null?"Altınla alışveriş":GC(12)+" "+(WAL.adm?"∞":WAL.g)+" altın"}const g=document.querySelector("#abg b");if(g)g.textContent=WAL.g==null?"…":(WAL.adm?"∞":WAL.g)}catch(e){__ce(e)}}
let WLT=0;
async function walLoad(force){const sb=SBX();if(!sb||!sb.wallet)return WAL;if(!force&&Date.now()-WAL.t<20000)return WAL;let s=null,sok=false;try{s=await sb.session();sok=true}catch(e){__ce(e)}if(!s){if(sok&&WAL.u){WAL={g:null,own:[],eq:{},u:null,t:0};XP=null;try{localStorage.removeItem("fa_wal");localStorage.removeItem("fa_xp")}catch(e){__ce(e)}xpDraw()}return WAL}
 if(WAL.u&&WAL.u!==s.user.id){WAL={g:null,own:[],eq:{},u:null,t:0}}WAL.u=s.user.id;
 try{walApply(await sb.wallet());WLT=Date.now();frGuard()}catch(e){__ce(e)}xpLoad();return WAL}
let FRG=0;async function frGuard(){if(FRG)return;FRG=1;try{if(!WAL.u)return;await looksLoad([WAL.u]);const l=LOOK[WAL.u]||lkSelf();
 if(!WAL.adm){if(l&&l.f&&!WAL.own.includes(l.f)){try{localStorage.setItem("fa_admfr",l.f)}catch(e){__ce(e)}await lookSave(undefined,undefined,null);try{acctDraw()}catch(e){__ce(e)}}}
 else{let f=null;try{f=localStorage.getItem("fa_admfr")}catch(e){__ce(e)}if(f&&l&&!l.f){try{localStorage.removeItem("fa_admfr")}catch(e){__ce(e)}await lookSave(undefined,undefined,f);try{acctDraw()}catch(e){__ce(e)}}}}catch(e){__ce(e)}finally{FRG=0}}
async function walEarn(kind,amt,key){const sb=SBX();if(!sb||!sb.goldEarn||!(amt>0))return null;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return null;
 try{const r=await sb.goldEarn(kind,Math.round(amt),key||null);if(r&&r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}return r}catch(e){return null}}
async function walPen(amt){if(WAL.adm)return null;const sb=SBX();if(!sb||!sb.goldPenalty)return null;try{const r=await sb.goldPenalty(Math.round(amt));if(r&&r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}return r}catch(e){return null}}
window.walPen=walPen;
let DLG="",DLB=0,DLP=0;
async function dlgLogin(){if(DLB||WAL.adm||DLG&&DLG===window.__au||navigator.onLine===false)return;DLB=1;let u="";try{const sb=SBX();if(!sb||!sb.dailyLogin)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}u=s&&s.user&&s.user.id||"";if(!u||DLG===u)return;
 if(sb.wallet&&(WAL.adm==null||WAL.u!==u))await walLoad(true);if(WAL.adm)return;   // yönetici modunda cüzdan dondurulur (v274), ödül normal modda alınır
 DLG=u;const r=await sb.dailyLogin();if(!r)return;if(r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}if(!r.claimed)return;DLP=1;
 let n=0;const go=()=>{if($("menu").style.display!=="flex"&&++n<80)return setTimeout(go,1500);dlgShow(r)};setTimeout(go,900)}catch(e){if(u){const x=u;setTimeout(()=>{if(DLG===x)DLG=""},60000)}try{window.__rp&&window.__rp("GİRİŞ ÖDÜLÜ",e&&e.message||e,"daily_login",null,2)}catch(x){__ce(x)}}finally{DLB=0}}
window.setInterval(()=>{try{if(!document.hidden&&$("menu").style.display==="flex")dlgLogin()}catch(e){__ce(e)}},2500);
// pencere ölçü birimi (--q) kadar piksel: css ile büyüyen pencerelerin içindeki hazır çizimler için
const pcU=n=>Math.round(n*Math.max(.74,Math.min(1.55,innerHeight/430,innerWidth/760)));
function dlgShow(r){DLP=0;const R=r.rewards||[10,15,20,25,30,35,50],p=r.pos||1,e=document.createElement("div");e.className="ovl nws";
 e.innerHTML=`<div class="nwb gun"><small class="nwk">Günlük Giriş Ödülü</small><div class="dgr">${R.map((a,i)=>`<div class="dgc${i+1<p?" dn":i+1==p?" nw":""}${i==6?" bg":""}" style="--i:${i}"><small>${i+1}. gün</small><span>${i==6?`<svg viewBox="-17 -15 34 29" aria-hidden="true">${HZS}</svg>`:GC(pcU(29))}</span><b>${a}</b>${i+1<p?'<i><svg viewBox="0 0 24 24" width="14" height="14"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></i>':""}</div>`).join("")}</div><div class="nwa"><b class="nwt">${GC(pcU(31))}+${r.added} altın</b><button class="nw1">Tamam</button></div></div>`;
 document.body.appendChild(e);try{sfx("badge")}catch(x){__ce(x)}
 const cg=document.querySelector("#abg b"),fin=r.gold!=null?+r.gold:WAL.g;if(cg&&fin!=null&&!WAL.adm)cg.textContent=fin-(r.added||0);let cl=0;
 e.querySelector(".nw1").onclick=()=>{if(cl)return;cl=1;sfx("tikla");altUc(e,e.querySelector(".nwt"),r.added,fin)}}
// ödül penceresini kapatır, altınları src öğesinden menüdeki altın sayacına uçurur
function altUc(e,src,add,fin){const tg=document.querySelector("#abg"),cg=document.querySelector("#abg b"),old=(fin!=null&&!WAL.adm)?fin-(add||0):null;
  if(!tg||!src||document.body.classList.contains("low")||!e.animate){e.remove();walMenu();return}
  const sr=src.getBoundingClientRect(),tr=tg.getBoundingClientRect(),N=Math.min(14,4+Math.round((add||10)/5)),per=(add||0)/N;let got=0;
  e.style.transition="opacity .5s ease .2s";e.style.opacity="0";window.setTimeout(()=>e.classList.add("gd"),620); // altınlar uçarken görünmeyen pencere dokunuşu yutmasın
  for(let i=0;i<N;i++){const c=document.createElement("div");c.innerHTML=GC(26);c.style.cssText="position:fixed;z-index:120;left:0;top:0;pointer-events:none;will-change:transform";document.body.appendChild(c);
   const sx=sr.left+sr.width/2-13+(Math.random()-.5)*90,sy=sr.top+sr.height/2-13+(Math.random()-.5)*24,ex=tr.left+tr.width*.3,ey=tr.top+tr.height/2-13,mx=(sx+ex)/2+(Math.random()-.5)*120,my=Math.min(sy,ey)-30-Math.random()*50;
   const an=c.animate([{transform:`translate(${sx}px,${sy}px) scale(1)`,opacity:1},{transform:`translate(${mx}px,${my}px) scale(1.15)`,opacity:1,offset:.45},{transform:`translate(${ex}px,${ey}px) scale(.55)`,opacity:.9}],{duration:900+Math.random()*250,delay:i*70,easing:"cubic-bezier(.45,.05,.55,.95)",fill:"both"});
   an.onfinish=()=>{c.remove();got++;if(cg&&old!=null)cg.textContent=Math.min(fin,Math.round(old+per*got));try{sfx("tikla")}catch(x){__ce(x)}tg.animate([{transform:"scale(1)"},{transform:"scale(1.14)"},{transform:"scale(1)"}],{duration:160});if(got==N){walMenu();e.remove()}}}
  setTimeout(()=>{if(e.isConnected){e.remove();walMenu()}},4500)}
// yeni yıl hediyesi (v312): düğmeye basınca sunucu verir; başka pencere açıkken bekler
const YLS=Date.parse("2027-01-08T00:00:00+03:00");let YLU="",YLB=0;
// ana menü açık ve üstünde başka hiçbir pencere yok mu
const mnBos=()=>{const m=$("menu");return m.style.display==="flex"&&m.classList.contains("mm")&&!document.querySelector(".ovl,.cfm,.updo,#gacv,#gnk,#gir,#eg,#bk,#blkov")&&!document.body.matches(".ing,.egm,.tutm")};
async function yilBak(){if(YLB||Date.now()>YLS||!WAL.u||WAL.adm||YLU===WAL.u||DLB||DLP||DLG!==WAL.u||!mnBos()||!agAcik())return;const sb=SBX(),u=WAL.u;if(!sb||!sb.yilHediye)return;YLB=1;
 try{if(localStorage.getItem("fa_yil27")===u){YLU=u;return}const r=await sb.yilHediye(false);if(!r||!r.var){YLU=u;return}if(WAL.u===u&&mnBos()){YLU=u;yilShow(+r.altin||0)}}catch(e){YLU=u;__ce(e)}finally{YLB=0}}
window.setInterval(()=>{if(!document.hidden)yilBak()},2500);
function yilShow(n){const u=WAL.u,e=document.createElement("div");e.className="ovl nws";
 e.innerHTML=`<div class="nwb yil"><span class="yl-r"><i class="lvr"></i><img alt="" src="data:image/webp;base64,${IM3.o}"></span><div class="yl-y"><b class="yl-n">2027</b><b class="nwt">Fethi bol bir yıl dileriz</b><p>Bu yıl zafer senin olsun.</p><div class="nwa"><button class="nw1">${GC(pcU(30))}<b>+${n}</b></button></div><small>Hediyeni almak için dokun</small></div></div>`;
 document.body.appendChild(e);try{sfx("badge")}catch(x){__ce(x)}
 const y=e.querySelector(".nw1");y.onclick=async()=>{if(y.disabled)return;y.disabled=true;sfx("tikla");
  try{const r=await SBX().yilHediye(true);try{localStorage.setItem("fa_yil27",u)}catch(x){__ce(x)}
   if(r&&r.verildi&&r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();try{sfx("badge")}catch(x){__ce(x)}altUc(e,y,n,WAL.g)}else{e.remove();walLoad(true)}}
  catch(x){y.disabled=false;toast("Bağlantı kurulamadı. Tekrar dene.")}}}
window.dlgLogin=dlgLogin;window.dlgShow=dlgShow;
// ===== TELEFON BİLDİRİMLERİ (v7.24) =====  Yalnızca Android uygulamasının bildirim köprüsü olan sürümünde (FetihNative.bld); tarayıcıda hiçbir şey görünmez.
// fa_bld: oyuncunun seçimi (2 tümü, 1 davet ve arkadaşlık, 0 kapalı, yok: daha sorulmadı)   fa_blk: sunucudaki kayıt {u,k,h,z}   fa_blz: "Şimdi Değil" {n,z}
// BLT telefon kimliği, BLU bu açılışta kimliği sorulan hesap, BLS izin Ayarlar'dan mı istendi, BLA dokunulan bildirim, BLY kayıt sürüyor, BLN hatadan sonra bekleme
let BLT="",BLU="",BLS=0,BLA=null,BLY=0,BLN=0;
const bldVar=()=>{try{return !!window.FetihNative&&typeof window.FetihNative.bld==="function"}catch(e){return false}},bldIs=x=>{try{window.FetihNative.bld(x)}catch(e){__ce(e)}};
const bldOku=(k,d)=>{try{const x=localStorage.getItem(k);return x==null?d:JSON.parse(x)}catch(e){return d}},bldKoy=(k,x)=>{try{x==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(x))}catch(e){__ce(e)}};
const bldSec=()=>bldOku("fa_bld",null);
window.faBld=(st,v)=>{
 if(st==="ok"){BLT=String(v||"");BLS=0;bldYaz()}
 else if(st==="red"||st==="hata"){BLT="";const a=BLS;BLS=0;if(st==="red")bldSil();if(a){bldKoy("fa_bld",0);bldCiz();if(st==="red"){toast("Bildirimlere telefonun ayarlarından izin ver.");if(a===2)bldIs("ayar")}else toast("Bildirimler bu telefonda açılamadı.")}}
 else if(st==="yeni")bldIs("ac");
 else if(st==="ac"){try{const o=JSON.parse(v);if(o&&typeof o==="object")BLA={o,z:Date.now()}}catch(e){__ce(e)}bldBak()}};
// kimliği sunucuya yazar; değişmediyse haftada bir yeniler
async function bldYaz(){const u=WAL.u,h=bldSec()!==1,e=bldOku("fa_blk",null),sb=SBX();if(!BLT||!u||!bldSec()||BLY||Date.now()<BLN||!sb||!sb.bildirimKayit||!agAcik())return;if(e&&e.u===u&&e.k===BLT&&e.h===h&&Date.now()-e.z<6048e5)return;
 BLY=1;try{const k=BLT;await sb.bildirimKayit(k,h);bldKoy("fa_blk",{u,k,h,z:Date.now()})}catch(x){BLN=Date.now()+6e5;__ce(x)}finally{BLY=0}}
function bldSil(){const e=bldOku("fa_blk",null),sb=SBX();bldKoy("fa_blk",null);if(e&&e.k&&sb&&sb.bildirimSil)sb.bildirimSil(e.k)}
const bldCiz=()=>document.querySelectorAll("#bld button").forEach(x=>x.classList.toggle("on",+x.dataset.i===(bldSec()||0)));
// Ayarlar > Bildirimler
window.bldAyar={var:bldVar,sec:()=>bldSec()||0,degis:n=>{const o=bldSec()||0;bldKoy("fa_bld",n);bldCiz();if(!n){BLT="";bldSil();bldIs("sil")}else if(o&&BLT)bldYaz();else{BLS=2;bldIs("sor")}}};
function bldBak(){if(!bldVar())return;if(!BLU)bldIs("ac");if(WAL.u&&BLU!==WAL.u){BLU=WAL.u;if(bldSec())bldIs("al")}else if(!BLU)BLU="-";if(BLT)bldYaz();
 if(BLA&&Date.now()-BLA.z>3e5)BLA=null;if(!mnBos()||!WAL.u||WAL.u&&DLB||DLP)return;
 if(BLA){const o=BLA.o;BLA=null;if(o.tur==="davet"&&/^[a-z0-9]{5}$/.test(String(o.kod||""))){RES={c:o.kod,pw:""};open()}else if(o.tur==="istek"||o.tur==="kabul")friendsScreen(null);return}
 if(bldSec()!==null||!bldOku("fa_blm",0)||!agAcik())return;const z=bldOku("fa_blz",null);if(z&&(z.n>1||Date.now()-z.z<6048e5))return;bldKart(z?z.n:0)}
window.setInterval(()=>{if(!document.hidden)bldBak()},2500);
const BLZ='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#ffcf5c" d="M12 22a2.3 2.3 0 0 0 2.3-2.200H9.700A2.300 2.300 0 0 0 12 22m7-6.200V11c0-3.300-1.800-6-5-6.800v-.7a2 2 0 0 0-4 0v.7C6.800 5 5 7.700 5 11v4.800l-2 2v1h18v-1z"/></svg>';
// İlk maçtan sonra bir kez sorulur, "Şimdi Değil" denirse bir hafta sonra bir kez daha
function bldKart(n){const e=document.createElement("div");e.className="ovl nws";
 e.innerHTML=`<div class="nwb bldk"><div class="nwc">${BLZ}</div><b class="nwt">Bildirimleri Aç</b><p>Oyun davetlerini ve günlük ödüllerini kaçırma.</p><div class="nwa"><button class="nw2">Şimdi Değil</button><button class="nw1">Bildirimleri Aç</button></div></div>`;
 document.body.appendChild(e);e.querySelector(".nw2").onclick=()=>{sfx("tikla");e.remove();bldKoy("fa_blz",{n:n+1,z:Date.now()})};
 e.querySelector(".nw1").onclick=()=>{sfx("tikla");e.remove();bldKoy("fa_bld",2);BLS=1;bldIs("sor")}}
async function walBuy(id){const sb=SBX(),it=SHOP.find(x=>x[0]==id);const r=await sb.shopBuy(id,CAT?prOf(it):null);walApply(r);if(r&&r.set)setTimeout(()=>setDone(r.set),500);return r}
// --- kazanç kancaları
// Maç bileti: maç başında sunucudan alınır, maç sonu altın, TP ve görev ödülünü sunucu bu bilete göre hesaplayıp verir (supabase-v306.sql).
// MBL süren maçın bileti, MBE sunucuda bilet yok (eski yol). Gönderilemeyen sonuçlar fa_bt'de sırayla bekler (en çok 5 saat), bağlantı gelince
// her biri kendi biletiyle gönderilir. MBG: şu an gönderilen biletler, aynı sonuç iki koldan gönderilmez.
let MBL=null,MBE=0,GMS=null;
function mbAc(mid){if(MBE||(typeof TUT!=="undefined"&&TUT.on))return;const b=MBL={mid:mid||null,id:null};let n=0;
 const run=async()=>{if(MBL!==b||b.id||MBE)return;const sb=SBX();try{if(!sb||!sb.matchOpen||!await sb.session())return;const r=await sb.matchOpen(b.mid);if(r===false){MBE=1;return}b.id=r}catch(e){__ce(e)}if(!b.id&&++n<12)window.setTimeout(run,20000)};run()}
window.mbAc=mbAc;
const MBG=new Set(),mbOku=()=>{try{const x=JSON.parse(localStorage.getItem("fa_bt")||"null");return(Array.isArray(x)?x:[x]).filter(o=>o&&o.t&&Date.now()-o.z<=5*36e5)}catch(e){__ce(e);return[]}},/* v7.25 ve öncesi tek nesne yazıyordu */
 mbYaz=l=>{try{if(l.length)localStorage.setItem("fa_bt",JSON.stringify(l.slice(-20)));else localStorage.removeItem("fa_bt")}catch(e){__ce(e)}},mbSil=t=>mbYaz(mbOku().filter(x=>x.t!==t));
async function mbKapat(u,t,o){const sb=SBX();bldKoy("fa_blm",1);mbYaz(mbOku().filter(x=>x.t!==t).concat({u,t,o,z:Date.now()}));MBG.add(t);
 try{for(const w of[0,3000,9000]){if(w)await new Promise(z=>window.setTimeout(z,w));try{const r=await sb.matchClose(t,o);if(r){mbSil(t);ROZ=0;return r}}catch(e){mbSil(t);__ce(e);return null}}return null}finally{MBG.delete(t)}}
let MBS=0;
// matchClose ağ hatasında null döner: sonuç sırada kalır. Sunucu reddederse hata fırlatır: yalnızca o sonuç düşer.
async function mbSon(){if(MBS){MBS=2;return}if(navigator.onLine===false)return;const l=mbOku();mbYaz(l);if(!l.length)return;
 MBS=1;let g=0;try{const sb=SBX();if(sb&&sb.matchClose)for(const x of l){if(MBG.has(x.t)||Date.now()-x.z<15000)continue;
  if(g)await new Promise(z=>window.setTimeout(z,3700));/* önceki ödülün yazısı okunsun, yeni yazı eskisini siler */g=0;if(navigator.onLine===false)break;const s=await sb.session();if(!s)break;if(x.u!==s.user.id)continue;
  try{const r=await sb.matchClose(x.t,x.o);if(r){mbSil(x.t);g=r.added>0;mbGoster(r,0)}}catch(e){mbSil(x.t);__ce(e)}}}catch(e){__ce(e)}finally{const y=MBS>1;MBS=0;if(y)mbSon()}}/* gönderim sürerken gelen çağrı unutulmaz, sonunda bir kez daha bakılır */
window.addEventListener("online",()=>window.setTimeout(mbSon,2000));
/* Takım Savaşı'nda kalesi düşüp maçtan çıkan oyuncu (kullanıcı kararı): izleseydi alacağı ödülün aynısını alır, ama maç sonuçlanınca.
   Online maçta sonucu maçı bitiren oyuncular belirler, sunucu match_late ile verir (supabase-v308.sql). Bekleyen maçlar fa_gec'te durur, ana menüde sorulur.
   Botlarla oynanan maçta kalan savaş o anda hesaplanır. */
let GEL=null,GCB=0;
const gecOku=()=>{try{const l=JSON.parse(localStorage.getItem("fa_gec")||"[]");return Array.isArray(l)?l.filter(x=>x&&x.t&&x.u&&Date.now()-x.z<4*36e5):[]}catch(e){return[]}},
 gecYaz=l=>{try{if(l.length)localStorage.setItem("fa_gec",JSON.stringify(l.slice(-5)));else localStorage.removeItem("fa_gec")}catch(e){__ce(e)}};
// kalan sıralar: her saldırı yarı yarıya, alınan bölgenin puanı takım değiştirir
function botBitir(){const t=[TSC(0),TSC(1)];for(let r=round,i=oi+1;r<=ROUNDS;r++,i=0)for(;i<ord.length;i++){const p=ord[i],w=p&1;if(elim[p]||Math.random()<.5)continue;const L=RG.filter(x=>x.o>=0&&(x.o&1)!=w&&!x.cap);if(!L.length)continue;const v=+L[Math.floor(Math.random()*L.length)].v||0;t[w]+=v;t[1-w]-=v}return t[0]==t[1]?Math.random()<.5:t[0]>t[1]}
window.elCik=function(){if(!M4||!elim[0]||ph=="over"||typeof TUT!=="undefined"&&TUT.on)return;
 const b=MBL,ms=(OL.g?GEL:STS[0])||{},o={m4:true,ok:+ms.ok||0,fe:+ms.rg||0,dw:+ms.dw||0,rg:0,d:dlDay()},diger=OL.on&&(OL.g||RS().some(s=>OL.rem[s]));MBL=null;GEL=null;
 if(diger){const u=ME.id||WAL.u;if(b&&b.id&&u)gecYaz(gecOku().concat({t:b.id,u,mid:b.mid,o,s:{ok:o.ok,q:+ms.q||0,rg:o.fe,dw:o.dw,fast:+ms.fast||0},z:Date.now()}));/* çıkış anı sunucuda hemen yazılır, sonuç sonra ana menüde sorulur */(async()=>{try{const sb=SBX();if(b&&b.id&&sb&&sb.matchLate)await sb.matchLate(b.id,o)}catch(e){__ce(e)}})();return}
 const won=botBitir();try{dlRecord(OL.g?ms:null,won);dlToast()}catch(e){__ce(e)}
 (async()=>{const sb=SBX();let s=null;try{s=sb&&sb.matchClose&&await sb.session()}catch(e){__ce(e)}if(!s||!b||!b.id)return;
  const r=await mbKapat(s.user.id,b.id,Object.assign(o,{place:won?1:2,es:null}));if(r&&!r.why&&!r.dup)macKart(r,won,null)})()};
const anaMenu=()=>{const m=$("menu");return m&&m.style.display!="none"&&m.classList.contains("mm")&&!document.body.classList.contains("ing")&&!document.querySelector(".cfm,.ovl,.jsel")};
async function gecBak(){if(document.hidden||GCB||navigator.onLine===false||!anaMenu())return;const l=gecOku();if(!l.length)return;GCB=1;let x=null;
 try{const sb=SBX(),s=sb&&sb.matchLate&&await sb.session();if(!s)return;x=l.find(y=>y.u===s.user.id);if(!x)return;
  const r=await sb.matchLate(x.t,x.o);if(!r||r.wait)return;gecYaz(gecOku().filter(y=>y.t!==x.t));if(r.why||r.dup)return;
  const won=r.place===1;try{window.__dlG=0;dlRecord(sySay(x.s),won);dlToast()}catch(e){__ce(e)}
  let k=null;for(let i=0;i<3&&!k;i++){if(i)await new Promise(z=>window.setTimeout(z,1500));try{k=x.mid?await sb.matchResult(x.mid):null}catch(e){break}}
  macKart(r,won,k)}catch(e){if(x)gecYaz(gecOku().filter(y=>y.t!==x.t));__ce(e)}finally{GCB=0}}
function macKart(r,won,k){let n=0;const ac=()=>{if(!anaMenu()){if(n++<400)window.setTimeout(ac,1500);return}
  const e=document.createElement("div");e.className="cfm";
  e.innerHTML=`<div class="cfb mso"><b>Maç Sonuçlandı</b><p>Kalen düştükten sonra takımın savaşı ${won?"kazandı":"kaybetti"}.</p><div class="msr"><span>${GC(20)}<b>+${+r.added||0}</b><small>altın</small></span><span><b>+${+r.xadd||0}</b><small>TP</small></span>${k?`<span><b>${k.delta>=0?"+":""}${+k.delta||0}</b><small>kupa</small></span>`:""}</div><div class="tbn"><button class="nx">Tamam</button></div></div>`;
  document.body.appendChild(e);sfx(won?"win":"tikla");
  e.querySelector(".nx").onclick=()=>{sfx("tikla");e.remove();mbGoster(r,-1);if(k)try{walTier(k);kFx(k);const a=ssKey(),o=JSON.parse(localStorage.getItem(a)||"null");if(o)localStorage.setItem(a,JSON.stringify({s:o.s,c:k.cups,t:k.tier}))}catch(x){__ce(x)}}};ac()}
window.gecBak=gecBak;window.setInterval(gecBak,15000);
{const o=showMenu;showMenu=function(){const r=o.apply(this,arguments);window.setTimeout(gecBak,1200);return r}}
function mbGoster(r,place){if(r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}
 if(place){
  // altın ve TP her maç sonunda birlikte yazar, 0 ise nedeni de (kullanıcı istedi). Bilet bulunamadıysa (why yok/gec) ödül bilgisi yoktur
  if(r.why!="yok"&&r.why!="gec"){const kis=r.why=="erken",g=+r.added||0,x=+r.xadd||0;walChip(g,g?"altın":kis?"altın · kısa maç":r.why?"altın · sonuç doğrulanamadı":"altın · sınır doldu");
   xpChip({xp:r.xm!=null?r.xm:r.xp,added:x,not:x?"":kis?"çok kısa maç":r.why?"sonuç doğrulanamadı":WAL.adm?"Normal modda verilir":"günlük sınır doldu"})}}else if(r.added>0)toast("Maç ödülün geldi: +"+r.added+" altın");
 if(r.xp!=null)xpSet(r.xp);if(r.up)setTimeout(()=>lvUp(r.level,r.reward),1400);
 if(r.tg>0||r.tx>0)window.setTimeout(()=>toast((r.ta?"Tüm görevler tamam: +":"Görev ödülü: +")+r.tg+" altın"+(r.tx>0?" · +"+r.tx+" TP":"")),2600)}
function walChip(add,note){const en=document.querySelector(".ovl.end .enb");if(!en||en.querySelector(".gnp"))return;const d=document.createElement("div");d.className="gnp";d.innerHTML=`<span class="gni">${GC(18)}</span><b>+0</b><small>${note||"altın kazandın"}</small>`;en.insertBefore(d,en.querySelector(".eb"));sfx("ok");const b=d.querySelector("b");const t0=performance.now();const tk=n=>{const k=Math.min(1,(n-t0)/900);b.textContent="+"+Math.round(add*k);if(k<1)requestAnimationFrame(tk)};requestAnimationFrame(tk)}
async function walMatch(a){if(typeof TUT!=="undefined"&&TUT.on)return;const sb=SBX();if(!sb||!sb.goldEarn)return;
 // değerler beklemeden alınır: rövanş hızlı başlarsa harita ve sayılar sıfırlanır. Konukta sayılar oda sahibinden gelir (GMS)
 const w=a[0],m4=!!M4,el=!m4&&!!a[2],b=MBL,es=m4&&OL.on?(OL.g?GU:seatU(0))[2]||null:null,on=OL.on,ms=(OL.g?GMS:STS[0])||{};MBL=null;let sc=[0,0,0],rg=0;
 try{sc=OL.g&&Array.isArray(a[3])?a[3]:m4?[TSC(0),TSC(1)]:[0,1,2].map(k=>SC(k));rg=ms.fr!=null?ms.fr:RG.filter(r=>r.o===0).length}catch(e){__ce(e)}
 const place=m4?(w==0?1:2):w==0?1:Math.min(3,1+[1,2].filter(k=>sc[k]>sc[0]).length),okc=+ms.ok||0;
 let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;
 if(!MBE){if(!b||!b.id)return;
  const r=await mbKapat(s.user.id,b.id,{m4,es,place,el,rg,fe:+ms.rg||0,ok:okc,dw:+ms.dw||0,d:dlDay()});if(r)mbGoster(r,place);return r}
 // sunucuda bilet yoksa eski yol
 let amt=(m4?[0,40,15,8]:[0,30,15,8])[place]+Math.min(20,rg*2);if(el)amt=Math.min(amt,8);if(on)amt=Math.round(amt*1.5);
 const r=await walEarn("match",amt,null);if(r&&r.added>0)walChip(r.added,"altın");else if(r&&r.capped)walChip(0,"")
 let tp=[0,50,30,20][place]+Math.min(20,okc*2);if(el)tp=Math.min(tp,20);if(on)tp=Math.round(tp*1.5);
 const x=await xpEarn("match",tp,null);if(x&&x.added>0)xpChip(x)}
function walTier(r){try{if(r.tier!=r.tier0&&r.cups>r.before){const i=TIERS.findIndex(t=>t[0]==r.tier);if(i>0)walEarn("tier",50*i,"t:"+r.tier).then(x=>{if(x&&x.added>0)toast("Lig atladın: +"+x.added+" altın")})}}catch(e){__ce(e)}}
window.walDaily=walDaily; let WMP=null;async function walDaily(keys){let R=null;try{R=await WMP}catch(e){__ce(e)}for(const k of keys){if(/^dls:/.test(k)){const n=+k.slice(4),sb=SBX();try{const x=sb&&sb.streakClaim?await sb.streakClaim(n):null;if(x){if(x.gold!=null){WAL.g=+x.gold;WAL.t=Date.now();walSave();walMenu()}if(x.added>0)toast(n+" günlük seri ödülü: +"+x.added+" altın")}}catch(e){__ce(e)}continue}if(!MBE&&!(R&&R.eski&&(+k.split(":")[2]||3)>R.nd))continue;const big=/^dla:/.test(k);const y=await xpEarn("task",big?50:25,k);const x=await walEarn("task",big?20:10,k);if(x&&x.added>0)toast((big?"Tüm görevler tamam: +":"Görev ödülü: +")+x.added+" altın"+(y&&y.added>0?" · +"+y.added+" TP":""))}}
{const o=window.showEnd;window.showEnd=function(...a){const r=o.apply(this,a);try{WMP=walMatch(a)}catch(e){__ce(e)}return r}}
// cüzdan ve TP: açılışta, uygulamaya dönüşte (1 dk'dan eskiyse) ve 5 dk'da bir okunur; mağaza, profil, envanter ve maç sonu ayrıca kendileri okur
window.setTimeout(()=>walLoad(Date.now()-WLT>20000).then(()=>{mbSon();return WAL.u&&catLoad(0)}).catch(e=>__ce(e)),2500);window.setInterval(()=>{if(agAcik())walLoad()},300000);document.addEventListener("visibilitychange",()=>{if(!document.hidden&&Date.now()-WLT>60000)window.setTimeout(()=>walLoad().catch(e=>__ce(e)),900)});
// Ana menüde mağaza ikonunun önündeki şerit her zaman durur: günün en yüksek indirimi, bilgi yoksa "FIRSATLAR". Mağaza o gün açılınca hareket durur.
const dlTop=()=>{if(!CAT||!WAL.u||CAT.u!==WAL.u||CAT.de<=catNow())return 0;const f=l=>Math.max(0,...l.map(d=>+d[1]||0));return f(CAT.dl.filter(d=>!WAL.own.includes(d[0])))||f(CAT.dl)};
let SHT0=0;
function shTag(){if(WAL.u&&(!CAT||CAT.u!==WAL.u||CAT.de<=catNow())&&Date.now()-SHT0>6e4&&performance.now()>6e3){SHT0=Date.now();catLoad().catch(e=>__ce(e))}
 const b=document.querySelector('#menu.mm .mi[data-k="shop"]');if(!b)return;
 const m=dlTop(),t=m?"%"+m+" İNDİRİM":"FIRSATLAR";let sn="";try{sn=localStorage.getItem("fa_shs")}catch(e){__ce(e)}
 b.classList.toggle("shyn",m>0&&sn!=String(CAT.de));let e=b.querySelector(".shsr");
 if(!e){e=document.createElement("i");e.className="shsr";b.querySelector(".ic").appendChild(e)}if(e.textContent!=t)e.textContent=t}
LOOP(shTag,1000);
// ana menüdeki sezon plaketi: sezon bitince görünmez, dokununca koleksiyon açılır
function anmSz(){const b=$("anmz");if(!b)return;const st=szSt();b.style.display=st=="bitti"?"none":"";const t=st=="acik"?"Bitmesine "+cdT(CAT.st-catNow()):!st||szBl(CAT.sf)?"Çok yakında":"Başlamasına "+cdT(CAT.sf-catNow()),e=b.querySelector(":scope>span");if(e.textContent!=t)e.textContent=t;const i=b.querySelector("i");if(!i.firstChild)i.innerHTML=avH({a:15,p:null,f:"fr_anka"},anmU(33));
 b.onclick=()=>{sfx("tikla");shopScreen("sz")}}
LOOP(anmSz,1000);
{const _m=showMenu;showMenu=function(){const r=_m.apply(this,arguments);try{shTag();anmSz()}catch(e){__ce(e)}return r}}
// --- Mağaza ekranı
const INFO=()=>`<div class="inf"><h4>Altın nasıl kazanılır?</h4><ul><li><b>Maçlar:</b> Maç sonunda 1. olana 30, 2. olana 15, 3. olana 8 altın verilir. Takım Savaşı’nda kazanan takımın oyuncuları 40, kaybeden takımın oyuncuları 15 altın alır. Maç bitiminde sahip olunan her bölge için ayrıca 2 altın eklenir (en fazla 20).</li><li><b>Seviye atlama:</b> Her yeni seviyede 25 altın, her 5. seviyede 100 altın verilir. TP maçlardan ve günlük görevlerden kazanılır.</li><li><b>Online maçlar:</b> Kazanılan altın 1,5 katına çıkar.</li><li><b>Günlük görevler:</b> Tamamlanan her görev için 10 altın verilir. Üç görevin tamamı bitirildiğinde ek olarak 20 altın kazanılır.</li><li><b>Seri ödülleri:</b> Art arda oynanan gün sayısı 3, 7, 14 ve 30 olduğunda sırasıyla 50, 120, 300 ve 700 altın verilir.</li><li><b>Günlük giriş:</b> Türkiye saatiyle her gün 00.00-24.00 arasında girildiğinde 7 günlük seride ödül verilir; 7. gün ödülü en yüksektir. Bir gün atlanırsa seri 1. güne döner.</li><li><b>Lig atlama:</b> Üst lige çıkıldığında Bronz için 50, Gümüş için 100, Altın için 150, Elmas için 200, Efsane için 250 altın verilir.</li><li><b>Başlangıç hediyesi:</b> Yeni hesaplara 100 altın tanımlanır.</li></ul><p>Bir maçtan en fazla 70 altın kazanılabilir. Maçlardan elde edilen günlük kazanç sınırı 400 altındır. Elenen oyuncular maçtan en fazla 8 altın alır. Eğitim modunda altın kazanılmaz.</p></div>`;
const SPIK={sp1:["#7ee2a8",'<path d="M8.6 8.4h.01M15.4 8.4h.01" stroke-width="2.4"/><path d="M8 11.4q4 4 8 0"/>'],sp2:["#ff7b72",'<path d="M8 6.5l7.5 7.5M16 6.5L8.5 14M7.6 12.2l2.7 2.7M16.4 12.2l-2.7 2.7"/>'],sp3:["#ffd54a",'<path d="M7.5 8.6l1.4-1.2 1.4 1.2M13.7 8.6l1.4-1.2 1.4 1.2"/><path d="M8 11h8q-.6 4-4 4t-4-4z" fill="#ffd54a"/>'],sp4:["#79c0ff",'<path d="M9 14.8V6.2M9 6.6h6.6l-1.7 2.2 1.7 2.2H9"/>'],sp5:["#ffb52e",'<path d="M7.6 13.6L6.8 7.4l3 2.3L12 6.4l2.2 3.3 3-2.3-.8 6.2z" fill="#ffb52e55"/>'],sp6:["#ff9bce",'<path d="M12 14.6l-4-3.8a2.4 2.4 0 0 1 4-2.6 2.4 2.4 0 0 1 4 2.6z" fill="#ff9bce66"/>']};
const shopPrev=it=>{const[id,ty,,,,ix]=it;if(ty=="jk"&&id.startsWith("jks")){const c={jks1:"#3b82f6",jks2:"#ef4444",jks3:"#a855f7"}[id]||"#3b82f6";return`<span class="spv jk" style="--jc:${c}"><svg class="jsv" viewBox="0 0 24 24"><path d="M10.5 4h3v6.5H20v3h-6.5V20h-3v-6.5H4v-3h6.5z"/></svg></span>`}
 if(ty=="jk"){const k=+id.slice(2);return`<span class="spv jk" style="--jc:${JKD[k].c}">${typeof JSV=="function"?JSV(k):"★"}</span>`}
 if(ty=="av")return`<span class="spv">${avSvg(ix,56)}</span>`;
 if(ty=="un")return`<span class="spv"><svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="var(--rr,#9fb3c8)" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round">${id=="un_yok"?FXI.fx_yok:'<path d="M6 7.5H3l1.6 3.7L3 15h4.5M18 7.5h3l-1.6 3.7L21 15h-4.5" fill="#ffffff14"/><path d="M6 5.5h12V17l-6 3-6-3z" fill="color-mix(in srgb,var(--rr,#9fb3c8) 34%,#0b1b2b)"/><path d="m12 8.2 1.1 2.3 2.5.3-1.8 1.7.4 2.5-2.2-1.2-2.2 1.2.4-2.5-1.8-1.7 2.5-.3z" fill="var(--rr,#9fb3c8)" stroke="none"/>'}</svg></span>`;
 if(ty=="rc"){const d=RCS[id];return`<span class="spv"><i class="rcsw${id=="rc_gece"?" gece":id=="rc_altin"?" altin":d?"":" std"}" style="--c:${d?d[0]:"#888"}"></i></span>`}
 if(ty=="bay"){const ix=BAYI[id];return ix==null?fxIc("fx_yok"):`<span class="spv">${avSvg(ix,52)}</span>`}
 if(ty=="fx"||ty=="mu")return fxIc(id);
 if(ty=="sp"){const[c,d]=SPIK[id]||SPIK.sp1;return`<span class="spv"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="${c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-7l-5 4v-4H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="${c}26"/>${d}</svg></span>`}
 if(ty=="em"){const pk=+id.slice(2)-1;return`<span class="spv">${window.CHFACE?CHFACE(pk,0,52):""}</span>`}
 const l=LOOK[WAL.u]||lkSelf();let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}return`<span class="spv">${avH({a:l.a,p:l.p,f:id},tacF(id)?40:56,nk)}</span>`};
// zafer müzikleri altın plak olarak çizilir (data/plak.js mağaza ya da envanter ilk açılınca yüklenir)
const muSrc=id=>{const D=FA_D.plak;if(D)return"data:image/webp;base64,"+(D[id]||D.mu_klasik);window.FA_get("plak",()=>document.querySelectorAll(".plk img:not([src])").forEach(e=>{e.src=muSrc(e.dataset.m)}));return""},
 muIc=id=>{const s=muSrc(id);return`<span class="spv plk"><img alt="" data-m="${id}"${s?` src="${s}"`:""}></span>`},
 // çalarken plak nabız gibi atar
 muCal=(id,sn)=>{document.querySelectorAll(".plk.cal").forEach(e=>e.classList.remove("cal"));clearTimeout(muCal.t);document.querySelectorAll(`.sit[data-id="${id}"] .plk`).forEach(e=>e.classList.add("cal"));muCal.t=setTimeout(()=>document.querySelectorAll(".plk.cal").forEach(e=>e.classList.remove("cal")),sn*1000)};
const FXI={fx_dalga:"<path d=\"M2.500 20C5 19 6 15 7.500 11.500C9.500 7 13 4.500 17 5.500C20.500 6.500 21.500 9.500 20.500 12C19.500 10 17.500 9.500 16 10.500C13.500 12 14.500 17 21.500 20Z\" fill=\"#26a9d8\" stroke=\"#c9f6ff\"/><path d=\"M9 17c.6-3.500 2-6 4.500-7.500\" stroke=\"#c9f6ff\" stroke-width=\"1.200\"/>",fx_pence:"<path d=\"M5.500 3.500C9 8 9 14.500 5 20.500C6 14.500 6.500 9 5.500 3.500ZM11 2.500C15 8 15 15.500 10.500 21.500C11.800 15 12 8.500 11 2.500ZM16.800 3.500C20.500 8.500 20.300 15 16.300 20.500C17.500 14.500 17.800 9 16.800 3.500Z\" fill=\"#9a5bff\" stroke=\"#e3cdff\" stroke-width=\"1\"/>",fx_kum:"<path d=\"M4 5.500C8 3.500 16 3.500 20 5.500C16 7.500 8 7.500 4 5.500ZM6 10C9 8.600 15 8.600 18.500 10C15 11.500 9 11.500 6 10ZM8.500 14.200C10.500 13.200 14 13.200 16.500 14.200C14 15.500 10.500 15.500 8.500 14.200ZM10.500 18C11.500 17.400 13 17.400 14 18L12 21.500Z\" fill=\"#e0a23c\" stroke=\"#ffe6ae\" stroke-width=\"1.100\"/>",fx_sarsinti:"<path d=\"M7 3.500H17V9H7Z\" fill=\"#8b99ab\" stroke=\"#eef3f8\"/><path d=\"M12 9V15\" stroke=\"#c98a4a\" stroke-width=\"2.400\"/><path d=\"M2.500 17.500L7 16.500L9.500 19L12 16L14.500 19.500L17.500 16.800L21.500 17.500M9.500 19L8.500 21.500M14.500 19.500L16 21.500\" stroke=\"#ff7a3c\"/>","fx_anka": "<path d=\"M18.2 6.5Q18.31 3.53 19.86 1.57Q20.31 4.18 18.8 6.7ZM17.47 7.44Q19.31 4.2 21.93 2.57Q20.86 5.63 17.93 7.86ZM16.76 8.38Q19.8 5.96 22.95 5.32Q20.73 7.85 17.04 8.94ZM16.07 9.31Q19.54 8.12 22.53 8.64Q19.75 10.21 16.13 9.93ZM15.38 10.21Q18.72 10.19 21.1 11.64Q18.22 12.23 15.22 10.83ZM14.67 11.08Q17.51 11.95 19.01 13.95Q16.37 13.72 14.33 11.61ZM13.95 11.88Q16.15 13.36 16.74 15.54Q14.5 14.67 13.45 12.27ZM13.2 12.49Q14.7 14.29 14.46 16.29Q12.72 15.01 12.6 12.71ZM5.2 6.7Q3.69 4.18 4.14 1.57Q5.69 3.53 5.8 6.5ZM6.07 7.86Q3.14 5.63 2.07 2.57Q4.69 4.2 6.53 7.44ZM6.96 8.94Q3.27 7.85 1.05 5.32Q4.2 5.96 7.24 8.38ZM7.87 9.93Q4.25 10.21 1.47 8.64Q4.46 8.12 7.93 9.31ZM8.78 10.83Q5.78 12.23 2.9 11.64Q5.28 10.19 8.62 10.21ZM9.67 11.61Q7.63 13.72 4.99 13.95Q6.49 11.95 9.33 11.08ZM10.55 12.27Q9.5 14.67 7.26 15.54Q7.85 13.36 10.05 11.88ZM11.4 12.71Q11.28 15.01 9.54 16.29Q9.3 14.29 10.8 12.49ZM12 17.2C10.3 15.4 10.4 12.7 11.3 11.2 11 9.8 11 8.4 12 7.6c.8-.5 1.7-.1 1.9.6l1.5.8-1.5.3c-.5.6-.6 1.2-.4 1.9C14.2 12.7 13.7 15.4 12 17.2ZM12.26 16.51Q11.73 19.61 9.9 21.59Q9.97 18.9 11.74 16.29ZM12.29 16.4Q12.95 20.14 12 23.2Q11.05 20.14 11.71 16.4ZM12.26 16.29Q14.03 18.9 14.1 21.59Q12.27 19.61 11.74 16.51Z\" fill=\"#ff7a1a\" stroke=\"#ffd257\" stroke-width=\".35\"/>", "fx_yok": "<circle cx=\"12\" cy=\"12\" r=\"8\"/><path d=\"M6.3 17.7L17.7 6.3\"/>", "fx_alev": "<path d=\"M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.2 2-4 .2 1.6 1 2.4 2 2.6C10.6 8.6 11 5.6 12 3z\" fill=\"#ff8a2a\" stroke=\"#ffd08a\"/>", "fx_yildiz": "<path d=\"M12 3l2.7 5.8 6.3.8-4.6 4.3 1.2 6.3L12 17.1 6.4 20.2l1.2-6.3L3 9.6l6.3-.8z\" fill=\"#ffd54a\" stroke=\"#fff3b0\"/>", "fx_simsek": "<path d=\"M13.5 2.5L5.5 13h5.2l-1.2 8.5L18.5 10h-5.4z\" fill=\"#7fd4ff\" stroke=\"#e6f6ff\"/>", "fx_konfeti": "<rect x=\"4\" y=\"6\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#ff4d6d\" stroke=\"none\" transform=\"rotate(-25 5 9)\"/><rect x=\"11\" y=\"3.5\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#4cc9f0\" stroke=\"none\" transform=\"rotate(20 12 6)\"/><rect x=\"16\" y=\"11\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#ffd54a\" stroke=\"none\" transform=\"rotate(-15 17 14)\"/><rect x=\"7\" y=\"14\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#7bd88f\" stroke=\"none\" transform=\"rotate(35 8 17)\"/>", "fx_altin": "<circle cx=\"12\" cy=\"12\" r=\"8\" fill=\"#ffc933\" stroke=\"#8a5a05\"/><circle cx=\"12\" cy=\"12\" r=\"5.2\" stroke=\"#fff2a8\"/><path d=\"M12 8.5v7\" stroke=\"#8a5a05\"/>", "fx_kilic": "<path d=\"M5 19L18 6M14 6h4v4\" stroke=\"#e8eef6\"/><path d=\"M19 19L6 6M6 10V6h4\" stroke=\"#ffd08a\"/><path d=\"M4 20l2.4-2.4M20 20l-2.4-2.4\" stroke=\"#b8860b\"/>", "fx_buz": "<path d=\"M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9\" stroke=\"#bfe9ff\"/><path d=\"M12 3l-2 2.2M12 3l2 2.2M12 21l-2-2.2M12 21l2-2.2\" stroke=\"#bfe9ff\"/>"};const FXV={"fx_kilic": "<svg viewBox=\"0 0 48 48\" style=\"width:46px!important;height:46px!important\" aria-hidden=\"true\"><defs><linearGradient id=\"swb\" x1=\"0\" x2=\"1\"><stop offset=\"0\" stop-color=\"#7b879b\"/><stop offset=\".48\" stop-color=\"#f7fbff\"/><stop offset=\".56\" stop-color=\"#c8d3e2\"/><stop offset=\"1\" stop-color=\"#7f8ba0\"/></linearGradient><linearGradient id=\"swg\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#fff1a8\"/><stop offset=\".55\" stop-color=\"#e0a826\"/><stop offset=\"1\" stop-color=\"#8a5a05\"/></linearGradient><radialGradient id=\"swf\"><stop offset=\"0\" stop-color=\"#fff\" stop-opacity=\".95\"/><stop offset=\"1\" stop-color=\"#ffd08a\" stop-opacity=\"0\"/></radialGradient></defs><g transform=\"translate(24 22) scale(.92) translate(-24 -24) rotate(36 24 30)\"><path d=\"M24 2.5l3 6.2v21.3h-6V8.7z\" fill=\"url(#swb)\" stroke=\"#4d586a\" stroke-width=\".7\" stroke-linejoin=\"round\"/><path d=\"M24 7v21\" stroke=\"#5b6678\" stroke-width=\".9\"/><path d=\"M22.6 8v20\" stroke=\"#fff\" stroke-opacity=\".8\" stroke-width=\".5\"/><path d=\"M16.5 30.2q.6-2.3 3-2.2h9q2.4-.1 3 2.2-.6 2.4-3 2.2h-9q-2.4.2-3-2.2z\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".7\"/><rect x=\"22.6\" y=\"32.2\" width=\"2.8\" height=\"7\" rx=\".8\" fill=\"#5a3218\" stroke=\"#2e170a\" stroke-width=\".5\"/><circle cx=\"24\" cy=\"41.6\" r=\"2.4\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".6\"/><circle cx=\"24\" cy=\"41.6\" r=\".9\" fill=\"#d7263d\"/></g><g transform=\"translate(24 22) scale(.92) translate(-24 -24) rotate(-36 24 30)\"><path d=\"M24 2.5l3 6.2v21.3h-6V8.7z\" fill=\"url(#swb)\" stroke=\"#4d586a\" stroke-width=\".7\" stroke-linejoin=\"round\"/><path d=\"M24 7v21\" stroke=\"#5b6678\" stroke-width=\".9\"/><path d=\"M22.6 8v20\" stroke=\"#fff\" stroke-opacity=\".8\" stroke-width=\".5\"/><path d=\"M16.5 30.2q.6-2.3 3-2.2h9q2.4-.1 3 2.2-.6 2.4-3 2.2h-9q-2.4.2-3-2.2z\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".7\"/><rect x=\"22.6\" y=\"32.2\" width=\"2.8\" height=\"7\" rx=\".8\" fill=\"#5a3218\" stroke=\"#2e170a\" stroke-width=\".5\"/><circle cx=\"24\" cy=\"41.6\" r=\"2.4\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".6\"/><circle cx=\"24\" cy=\"41.6\" r=\".9\" fill=\"#d7263d\"/></g><circle cx=\"24\" cy=\"15\" r=\"7\" fill=\"url(#swf)\"/><path d=\"M24 9.5v11M18.5 15h11\" stroke=\"#fff\" stroke-width=\".9\" stroke-linecap=\"round\" opacity=\".9\"/></svg>", "fx_buz": "<svg viewBox=\"0 0 48 48\" style=\"width:46px!important;height:46px!important\" aria-hidden=\"true\"><defs><linearGradient id=\"icl\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#6fb4ee\"/><stop offset=\"1\" stop-color=\"#2c6fc0\"/></linearGradient><linearGradient id=\"icr\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#f2fbff\"/><stop offset=\"1\" stop-color=\"#8fcdf5\"/></linearGradient><radialGradient id=\"icg\"><stop offset=\"0\" stop-color=\"#bfe9ff\" stop-opacity=\".9\"/><stop offset=\"1\" stop-color=\"#bfe9ff\" stop-opacity=\"0\"/></radialGradient></defs><ellipse cx=\"24\" cy=\"41\" rx=\"20\" ry=\"5\" fill=\"url(#icg)\"/><g stroke=\"#fff\" stroke-width=\".8\" stroke-linejoin=\"round\"><g transform=\"rotate(-24 14 40)\"><path d=\"M9.5 40V22l4.5-8v26z\" fill=\"url(#icl)\"/><path d=\"M14 14l4.5 8v18H14z\" fill=\"url(#icr)\"/><path d=\"M9.5 22L14 14l4.5 8z\" fill=\"#fff\" fill-opacity=\".55\"/></g><g transform=\"rotate(24 34 40)\"><path d=\"M29.5 40V24l4.5-7v23z\" fill=\"url(#icl)\"/><path d=\"M34 17l4.5 7v16H34z\" fill=\"url(#icr)\"/><path d=\"M29.5 24L34 17l4.5 7z\" fill=\"#fff\" fill-opacity=\".55\"/></g><path d=\"M17.5 41V15L24 3.5V41z\" fill=\"url(#icl)\"/><path d=\"M24 3.5L30.5 15v26H24z\" fill=\"url(#icr)\"/><path d=\"M17.5 15L24 3.5 30.5 15z\" fill=\"#fff\" fill-opacity=\".6\"/></g><path d=\"M20.4 18v16\" stroke=\"#fff\" stroke-opacity=\".65\" stroke-width=\".8\" stroke-linecap=\"round\"/><path d=\"M40 8l1 2.4 2.4 1-2.4 1-1 2.4-1-2.4-2.4-1 2.4-1zM7 11l.7 1.6 1.6.7-1.6.7L7 15.6l-.7-1.6-1.6-.7 1.6-.7z\" fill=\"#fff\"/></svg>"};const fxIc=id=>/^mu_/.test(id)?muIc(id):FXV[id]?`<span class="spv">${FXV[id]}</span>`:id=="fx_altin"?`<span class="spv">${GC(44)}</span>`:`<span class="spv"><svg viewBox="0 0 24 24" width="42" height="42" fill="none" stroke="#e8eef6" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">${FXI[id]||FXI.fx_yok}</svg></span>`;
const JLV={fr_gumus:2,sp1:3,sp6:3,rc_mor:3,rc_turuncu:3,rc_turkuaz:3,rc_pembe:3,fr_altin:5,fx_konfeti:5,fx_altin:7,fx_kilic:9,fx_buz:12,rc_altin:5,rc_gece:5,bay_kartal:5,bay_aslan:5,bay_kurt:5,bay_kaplan:5,bay_boga:5,mu_nese:5,sp2:5,sp3:5,av_kurt:7,av_kaplan:7,av_boga:7,fx_alev:7,fx_yildiz:7,bay_ejder:7,mu_canlar:7,sp4:7,sp5:7,fr_ates:9,fx_simsek:9,mu_mehter:9,mu_epik:9,em1:9,em2:9,fr_gok:12,av_ejder:12,fr_elmas:15,jk9:2,jk7:3,jk13:4,jk17:6,jk8:8,jk18:10,jk16:12,jk11:14,jk4:16,jk5:18},myLv=()=>{try{if(xpOk())return lvOf(XP.x).l}catch(e){__ce(e)}return(window.LVL&&WAL&&WAL.u&&window.LVL[WAL.u])||1},lvLock=id=>!WAL.adm&&JLV[id]&&myLv()<JLV[id]?JLV[id]:0;
function lvLockPop(id){try{const need=JLV[id],it=SHOP.find(x=>x[0]==id)||[id,"",""],isj=/^jk\d/.test(id),k=+String(id).slice(2),D=isj&&JKD[k]?JKD[k]:{n:it[2],c:"#2f6fb0"},my=myLv();document.querySelectorAll(".lkp").forEach(e=>e.remove());const e=document.createElement("div");e.className="lkp";const f=Math.max(0,Math.min(1,(my-1)/Math.max(1,need-1)));
 e.innerHTML=`<div class="lkc" style="--jc:${D.c}"><div class="lki"><i class="jki2${isj?" jj":""}">${isj?JSV(k):(typeof shopPrev=="function"?shopPrev(it):"")}</i><svg class="lkl" viewBox="0 0 24 24"><path fill="#fff" d="M7 11V8a5 5 0 0 1 10 0v3h1.5v10h-13V11zm2 0h6V8a3 3 0 0 0-6 0z"/></svg></div><b>${D.n}</b><span>Seviye ${need}\u2019de açılır</span><div class="lkbr"><u style="--w:${Math.round(f*100)}%"></u></div><small>Seviyen ${my} / ${need}</small></div>`;
 document.body.appendChild(e);const x=()=>{e.classList.add("out");setTimeout(()=>e.remove(),260)};e.onclick=x;setTimeout(x,2600)}catch(er){tstShow("Bu joker daha sonra açılır",3000)}}
const rrT=id=>RAR[id]?`<i class="rrt">${RRN[RAR[id]]}</i>`:"",rrC=id=>RAR[id]?" rr"+RAR[id]:"";
// sağdaki düğme(ler): önizleme + durum
function shBtn(it,eq){const[id,ty]=it,own=WAL.own.includes(id),lk=lvLock(id),isd=/_(klasik|yok)$/.test(id),d=dlOf(id),use='<button class="sbn use" disabled>Kullanılıyor</button>';let a;
 if(ty=="rc"&&RC_SOON&&!isd)a='<button class="sbn soon" disabled>Yakında</button>';
 else if(own||isd){
  if(ty=="fr")a=eq.f==id?use:`<button class="sbn ok" data-e="${id}">Kullan</button>`;
  else if(ty=="av")a=eq.a==it[5]&&!eq.p?use:`<button class="sbn ok" data-a="${it[5]}">Kullan</button>`;
  else if(["fx","mu","rc","bay","un"].includes(ty)){const cu=WAL.eq[ty]||"";a=(isd?!cu:cu==id)?use:`<button class="sbn ok" data-q="${id}" data-s="${ty}">Kullan</button>`}
  else a=`<button class="sbn use" disabled>${ty=="sp"||ty=="em"?"Satın alındı":"Açık ✓"}</button>`}
 else if(RWD[id])a=`<button class="sbn soon" data-go="st" data-st="${RWD[id].id}">Set ödülü</button>`;
 else if(SZI.includes(id)&&szSt()!="acik")a='<button class="sbn soon" disabled>Çok yakında</button>';
 else if(lk)a=`<button class="sbn soon" data-lk="${lk}" data-id="${id}">Seviye ${lk}<em>${GC(11)}${tn(prOf(it))}</em></button>`;
 else a=`<button class="sbn buy" data-b="${id}">${GC(13)} ${d?`<s>${tn(it[4])}</s>`:""}${tn(prOf(it))}</button>`;
 return`<span class="sbs">${(ty=="fx"||ty=="mu")&&(!isd||id=="mu_klasik")?`<button class="sbn pv" data-p="${id}" title="Önizle">▶</button>`:""}${a}</span>`}
const shCard=(it,eq,st)=>{const id=it[0];return`<div class="sit${rrC(id)}${WAL.own.includes(id)?" own":""}" data-id="${id}">${(st?stPc(it):shopPrev(it))}<div class="sin"><b>${unT(id)||it[2]}</b>${rrT(id)}<small>${it[3]}</small></div>${shBtn(it,eq)}</div>`};
// konuşma ve emoji paketleri: içerik maçtaki görünümüyle listelenir, dokununca maçtaki gösterim oynar
const pkOf=id=>{const e=/^em/.test(id),i=+id.slice(2)-1;return{e,i,x:CHPK[e?"em":"sp"][i]}};
const pkIn=(id,z,t)=>{const{e,i,x}=pkOf(id),g=t?"button type=\"button\"":"span",c=t?"button":"span";return e?`<div class="pkf">${x.f.map((n,j)=>`<${g} data-ck="f" data-ci="${i*10+j}">${window.CHFACE?CHFACE(i,j,z):""}<small>${n}</small></${c}>`).join("")}</div>`:`<div class="pkm">${x.t.map((m,j)=>`<${g} data-ck="q" data-ci="${i*10+j}">${m}</${c}>`).join("")}</div>`};
const pkCard=(it,eq)=>{const id=it[0],{e,x}=pkOf(id);return`<div class="pkc${rrC(id)}${WAL.own.includes(id)?" own":""}" data-id="${id}"><div class="pkh">${e?"":shopPrev(it)}<div class="sin"><b>${x.n}</b><span>${rrT(id)}<small>${e?x.f.length+" hareketli emoji":x.t.length+" mesaj · "+x.d}</small></span></div>${shBtn(it,eq)}</div>${pkIn(id,54,1)}</div>`};
const pkTop=e=>`<div class="pkt"><i><svg viewBox="0 0 24 24"><path d="M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-7l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M7.5 10.5h.01M12 10.5h.01M16.5 10.5h.01" stroke-width="2.6"/></svg></i><span>Aldığın ${e?"emojileri":"mesajları"} maçta bu düğmeden gönderirsin, tüm oyuncular görür.<b>Denemek için bir ${e?"emojiye":"mesaja"} dokun.</b></span></div>`;
const cdT=ms=>{const s=Math.max(0,Math.floor(ms/1e3)),d=Math.floor(s/86400),h=Math.floor(s%86400/3600),z=n=>String(n).padStart(2,"0");return d>0?d+" gün "+h+" saat":z(h)+":"+z(Math.floor(s%3600/60))+":"+z(s%60)};
const cdH=t=>`<em class="cdn" data-cd="${t}">${cdT(t-catNow())}</em>`;
const stVis=()=>SETS.filter(x=>shVis(x.rw)),stN=x=>x.it.filter(i=>WAL.own.includes(i)).length;
const frE=(f,z)=>`<span class="pfa fr-${f.slice(3)}" style="width:${z}px;height:${z}px"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#0e2338"/></svg></span>`;
const stPv=(x,z)=>x.a==null?frE(x.rf,z):avH({a:x.a,p:null,f:x.rf},z,"");
const isKt=x=>/^kt_/.test(x.rw),rwN=x=>isKt(x)?"Profil Arka Planı":SHOP.find(y=>y[0]==x.rw)[2],RW3=["Profil Arka Planı","Maça giriş gösterisi","Rozet"];
const ktTh=x=>`<button type="button" class="ktp hk" data-gp="${x.id}" title="Gösteriyi izle">${ktH(x.rw)}<svg viewBox="0 0 24 24"><path d="M8 5.500v13l11-6.500z"/></svg></button>`;
const kiB=(x,c)=>`<button type="button" class="kti${c?" c":""}" data-ki="${x.id}" title="Set ödülleri"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.500"/><path d="M12 11v6M12 7.200h.01"/></svg>${c?"":"<span>Set ödülleri</span>"}</button>`;
const girMe=x=>{let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}return{k:"kt_"+x.id,lk:{a:x.a,p:null,f:x.rf},n:nk||"Oyuncu",un:x.it.find(i=>/^un_/.test(i)),c:"#ffd54a"}};
const girDemo=x=>girPlay([girMe(x)]);
// arka plan seçerken: gösteri setin parçalarıyla değil oyuncunun şu anki avatarı, çerçevesi ve unvanıyla oynar (maçta görüneceği gibi)
const girOwn=x=>{const l=lkCur()||{},u=WAL.eq&&WAL.eq.un;girPlay([Object.assign(girMe(x),{lk:{a:l.a,p:l.p,f:l.f},un:u&&u!="un_yok"?u:null})])};
const ITT={av:"Avatar",fr:"Çerçeve",fx:"Fetih efekti",mu:"Zafer müziği",un:"Unvan"};
// set parçası: çerçevenin içi boş çizilir, avatar sanılmasın
const stPc=it=>it[1]=="fr"?`<span class="spv">${frE(it[0],tacF(it[0])?42:50)}</span>`:shopPrev(it);
// set halinde alım (v297): kalan parçaların tamamı birlikte alınırsa indirimli. Fiyatı sunucu da aynı kuralla hesaplar.
const stBuy=x=>{const of=CAT&&CAT.so;if(!of||CAT.u!==WAL.u)return null;const L=x.it.filter(i=>!WAL.own.includes(i)).map(i=>SHOP.find(y=>y[0]==i));if(L.length<2)return null;
 // full: parçaların bugün tek tek alınınca tutan toplamı (kutularda yazan fiyatlar). Set daha ucuz değilse satır gösterilmez
 const full=L.reduce((t,i)=>t+prOf(i),0),pr=L.reduce((t,i)=>t+Math.min(Math.round(i[4]*(100-of)/1000)*10,prOf(i)),0);if(pr>=full)return null;
 return{of,L,full,pr,lv:L.map(i=>lvLock(i[0])).reduce((a,b)=>Math.max(a,b),0),soon:x.id=="anka"&&szSt()!="acik"}};
function stBtn(x){const s=stBuy(x);if(!s)return"";
 return`<div class="sty"><u>%${Math.round((1-s.pr/s.full)*100)}</u><span class="syt"><b>${s.L.length==x.it.length?"Set halinde":"Kalan "+s.L.length+" parça birlikte"}</b><small><s>${tn(s.full)}</s> yerine <em>${GC(15)}${tn(s.pr)}</em></small></span>${s.soon?'<button class="sbn soon" disabled>Çok yakında</button>':s.lv?`<button class="sbn soon" disabled>Seviye ${s.lv}</button>`:`<button class="sbn buy" data-sb="${x.id}">${s.L.length==x.it.length?"Seti Al":"Kalanı Al"}</button>`}</div>`}
function setAsk(sid,done,earn){const x=SETS.find(y=>y.id==sid),s=x&&stBuy(x);if(!s||s.soon||s.lv)return;const have=WAL.g||0,ok=have>=s.pr,e=document.createElement("div");e.className="shq";
 e.innerHTML=`<div class="shc sbk"><b class="shn">${x.n} Seti</b><div class="sbl">${s.L.map(i=>`<span class="${rrC(i[0]).trim()}">${stPc(i)}<b>${i[2]}</b><em>${ITT[i[1]]}</em></span>`).join("")}<i>+</i><span class="rw"><span class="spv">${isKt(x)?`<span class="ktp hk">${ktH(x.rw)}</span>`:stPv(x,44)}</span><b>${rwN(x)}</b><em>Hediye</em></span></div><small class="shs">${isKt(x)?"Hediye: profil arka planı, giriş gösterisi, rozet":"Set tamamlanır, "+rwN(x)+" hediye"}</small><div class="shpc"><s>${tn(s.full)}</s><i>yerine</i>${GC(20)}<b>${tn(s.pr)}</b></div>${ok?`<div class="shbl"><span>Bakiye</span><b>${tn(have)}</b><i>›</i><b class="shnw">${tn(have-s.pr)}</b></div>`:`<div class="shlw"><div class="shbar"><i style="width:${Math.max(4,Math.min(100,have/s.pr*100))}%"></i></div><span>${tn(s.pr-have)} altın eksik</span></div>`}<div class="shbt"><button class="shx">${ok?"Vazgeç":"Kapat"}</button>${ok?'<button class="shy">Seti Al</button>':'<button class="shy shw">Altın Kazan</button>'}</div></div>`;document.body.appendChild(e);
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200)},y=e.querySelector(".shy");e.onclick=v=>{if(v.target===e){sfx("tikla");cl()}};e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};
 y.onclick=async()=>{sfx("tikla");if(!ok){cl();earn&&earn();return}y.disabled=true;try{const r=await SBX().shopBuySet(sid,s.pr);walApply(r);sfx("badge");cl();done&&done();if(r&&r.set)setTimeout(()=>setDone(r.set),500)}catch(er){y.disabled=false;const m=String(er&&er.message||er);toast(m);if(/Fiyat değişti/.test(m)){cl();catLoad().then(()=>done&&done()).catch(z=>__ce(z))}}}}
// setin takılacak parçaları: avatar ve çerçeve görünüme, kalanı cüzdana yazılır. Yalnızca sahip olunanlar takılır
const stPt=x=>{const g=t=>x.it.find(i=>i.slice(0,3)==t+"_"&&WAL.own.includes(i))||null,a=g("av"),q={fx:g("fx"),mu:g("mu"),un:g("un"),kt:isKt(x)&&WAL.own.includes(x.rw)?x.rw:null};return{a:a?SHOP.find(y=>y[0]==a)[5]:null,f:WAL.own.includes(x.rf)?x.rf:g("fr"),q:Object.keys(q).filter(k=>q[k]).map(k=>[k,q[k]])}};
const stOn=(x,eq)=>{const p=stPt(x);return(p.a==null||eq.a==p.a&&!eq.p)&&(!p.f||eq.f==p.f)&&p.q.every(([k,v])=>WAL.eq[k]==v)};
async function stUse(x){const p=stPt(x),l=lkCur()||{},J=p.q.filter(([k,v])=>WAL.eq[k]!=v).map(([k,v])=>walEquip(k,v));if(p.a!=null&&(l.a!=p.a||l.p)||p.f&&l.f!=p.f)J.push(p.a!=null?lookSave(p.a,null,p.f||undefined):lookSave(undefined,undefined,p.f));
 const bad=(await Promise.allSettled(J)).find(r=>r.status=="rejected");if(bad)toast(String(bad.reason&&bad.reason.message||bad.reason));else if(stOn(x,lkCur()||{}))toast(x.n+" seti takıldı");walMenu()}
const stUb=(x,eq)=>stOn(x,eq)?'<button class="sbn use" disabled>Kullanılıyor</button>':`<button class="sbn ok" data-su="${x.id}">Seti Kullan</button>`;
// set satırı: parçalar ve ödül. v300'de ödül sütununda set kartı durur, dokununca giriş gösterisi oynar
const ktCol=(x,ow,eq)=>`<div class="str krw"><span class="ktw">${ktTh(x)}${ow?kiB(x,1):""}</span>${ow?stUb(x,eq)+(WAL.eq.kt==x.rw?`<button class="ktx" data-q="kt_yok" data-s="kt">Arka planı çıkar</button>`:""):kiB(x)}</div>`;
function stCard(x,eq){const n=stN(x),ow=WAL.own.includes(x.rw);
 return`<div class="stw${ow?" own":""}" data-sid="${x.id}"><div class="stt"><b>${x.n}</b><small>${ow?"Tamamlandı":n+" / "+x.it.length+" parça"}</small></div><div class="stp" style="--n:${x.it.length}">${x.it.map(i=>{const it=SHOP.find(y=>y[0]==i),o=WAL.own.includes(i);return`<button type="button" class="stk${rrC(i)}${o?" ok":""}" data-pc="${i}">${stPc(it)}<b>${it[2]}</b><em>${ITT[it[1]]}</em>${o||SZI.includes(i)&&szSt()!="acik"?"":`<u>${GC(10)}${tn(prOf(it))}</u>`}</button>`}).join("")}</div>${isKt(x)?ktCol(x,ow,eq):`<div class="str"><span class="stf">${stPv(x,52)}</span>${ow?"":`<b>${SHOP.find(y=>y[0]==x.rw)[2]}</b><small>Ödül çerçevesi</small>`}${ow?stUb(x,eq):""}</div>`}${stBtn(x)}</div>`}
const szTx=()=>szSt()=="once"?szBl(CAT.sf)?"Çok yakında":`Sezonun başlamasına ${cdH(CAT.sf)}`:`Sezonun bitmesine ${cdH(CAT.st)}`;
function onHTML(eq){const D=CAT.u===WAL.u&&catNow()<CAT.de?CAT.dl.map(d=>[d,SHOP.find(x=>x[0]==d[0])]).filter(x=>x[1]):[];
 return(D.length?`<div class="shcat">Günün Fırsatı<span class="gfs">Kalan süre ${cdH(CAT.de)}</span></div><div class="gfl">${D.map(([d,it],i)=>`<div class="gfk${rrC(it[0])}" data-id="${it[0]}"><u>%${d[1]}</u>${shopPrev(it)}<b>${unT(it[0])||it[2]}</b>${rrT(it[0])}${shBtn(it,eq)}${krs("mod"+(i%3+1))}</div>`).join("")}</div>`:"")
 +(szSt()!="bitti"?`<button type="button" class="szb" data-go="sz"><span class="szi">${avH({a:15,p:null,f:"fr_anka"},62)}</span><span class="szt"><small>Sezon 1 Koleksiyonu</small><b>Anka</b><span>${szTx()}</span></span><i>›</i></button>`:"")
 +`<div class="shcat">Setler</div>${stVis().filter(x=>x.id!="anka").map(x=>`<button type="button" class="stc${isKt(x)?" hk":""}" data-go="st" data-st="${x.id}">${isKt(x)?ktH(x.rw):""}<span class="stf">${stPv(x,46)}</span><span><b>${x.n}</b><span class="stb4">${x.it.map((_,i)=>`<i class="${i<stN(x)?"on":""}"></i>`).join("")}</span></span><em>${stN(x)}/${x.it.length}</em></button>`).join("")}`}
const szHTML=eq=>`<div class="szh"><span class="szi">${avH({a:15,p:null,f:"fr_anka"},74)}</span><div><small>Sezon 1 Koleksiyonu</small><b>Anka</b><span>${szTx()}</span></div></div>${SZI.filter(shVis).map(i=>shCard(SHOP.find(x=>x[0]==i),eq,1)).join("")}${stCard(SZS,eq)}`;
// mağaza ve envanterdeki ortak düğmeler: çerçeve, avatar, takma alanları, önizleme, gösteri ve mesaj denemesi
const shWire=(b,re,reA)=>{const on=(q,f)=>b.querySelectorAll(q).forEach(x=>x.onclick=()=>f(x));
 on("[data-e]",async x=>{sfx("tikla");x.disabled=true;await lookSave(undefined,undefined,x.dataset.e||null);if(b.isConnected)re()});
 on("[data-q]",async x=>{sfx("tikla");x.disabled=true;try{await walEquip(x.dataset.s,x.dataset.q)}catch(er){x.disabled=false;toast(String(er&&er.message||er));return}if(b.isConnected)re()});
 on("[data-a]",async x=>{sfx("tikla");x.disabled=true;await lookSave(+x.dataset.a,null);if(b.isConnected)reA()});
 on("[data-gm]",x=>{sfx("tikla");girOwn(SETS.find(y=>y.id==x.dataset.gm))});on("[data-p]",x=>shPlay(x.dataset.p));on("[data-gp]",x=>{sfx("tikla");girDemo(SETS.find(y=>y.id==x.dataset.gp))});
 on("[data-ck]",x=>{const n=Date.now(),em=x.dataset.ck=="f";if(n-(window.__pkt||0)<(em?2300:300))return;window.__pkt=n;let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}CHATSHOW(0,x.dataset.ck,+x.dataset.ci,{el:x,n:nk,c:"#4aa8ff"})})};
async function shopScreen(tab,fid){let au=!tab;tab=tab||(CAT?"on":"jk");const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);
 const JG={jks1:0,jks2:0,jks3:0,jk4:1,jk8:1,jk9:1,jk5:2,jk13:2,jk18:2,jk7:3,jk11:3,jk16:3,jk17:3},JGN=["Joker Slotları","Şıklı Soru Jokerleri","Tahmin Sorusu Jokerleri","Harita Jokerleri"];
 const list=eq=>{const L=v=>JLV[v[0]]||0,F=v=>/_(klasik|yok)$/.test(v[0])?0:RWD[v[0]]?9:RAR[v[0]]||1;
  return SHOP.filter(x=>x[1]==tab&&shVis(x[0])).sort((a,b)=>tab=="jk"?((JG[a[0]]??9)-(JG[b[0]]??9))||L(a)-L(b):F(a)-F(b)||L(a)-L(b)||a[4]-b[4]).map((it,i,ar)=>(tab=="jk"&&(!i||JG[ar[i-1][0]]!==JG[it[0]])?`<div class="shcat">${JGN[JG[it[0]]]||"Diğer"}</div>`:"")+(tab=="sp"||tab=="em"?(i?"":pkTop(tab=="em"))+pkCard(it,eq):shCard(it,eq))).join("")};
 const IH=()=>{const eq=lkCur()||{};return tab=="info"?INFO():tab=="on"&&CAT?onHTML(eq):tab=="sz"&&CAT&&szSt()!="bitti"?szHTML(eq):tab=="st"&&CAT?stVis().map(x=>stCard(x,eq)).join(""):list(eq)};
 const TB=()=>SHT().map(([t,n])=>`<button class="stb${t==tab?" on":""}${t=="sz"?" sz":""}" data-t="${t}">${n}${t=="rc"&&RC_SOON?'<i class="ysn">Yakında</i>':""}</button>`).join("");
 const go=(t,sid)=>{sfx("tikla");au=false;tab=t;draw(true);const m=menu().querySelector(".sgr"),k=m&&m.closest(".mb");if(k)k.scrollTop=0;const o=menu().querySelector(".stb.on");if(o&&o.scrollIntoView)o.scrollIntoView({block:"nearest",inline:"center"});
  const c=sid&&m&&m.querySelector(`.stw[data-sid="${sid}"]`);if(c){c.scrollIntoView({block:"center"});c.classList.add("sel")}};
 const draw=(part)=>{
  let b=part?menu().querySelector(".mb"):null;if(b&&b.querySelector(".sgr")){b.querySelector(".sgr").innerHTML=IH();const t=b.querySelector(".sht2");if(t.children.length!=SHT().length)t.innerHTML=TB();b.querySelectorAll(".stb").forEach(x=>x.classList.toggle("on",x.dataset.t==tab));const gg=b.querySelector("#shg");if(gg)gg.textContent=WAL.g==null?"…":(WAL.adm?"∞":tn(WAL.g))}else{b=shell("Mağaza","",`<button class="mi bkb" id="bk"><span class="ic">‹</span><span><b>Geri</b></span></button><div class="shh"><div class="sht"><b>Mağaza</b><small>Maç, görev ve lig ödülleriyle altın kazan</small></div><div class="shg">${GC(20)} <b id="shg">${WAL.g==null?"…":(WAL.adm?"∞":tn(WAL.g))}</b></div></div><div class="sht2">${TB()}</div><div class="sgr">${IH()}</div>`);b.parentNode.classList.add("wd")}
  window.__shd=()=>draw(true);
  const earn=()=>{tab="info";draw(true)},ask=id=>shopAsk(id,()=>draw(true),earn);
  b.querySelector("#bk").onclick=()=>{sfx("tikla");if(window.jsRet){const f=window.jsRet;window.jsRet=null;f()}else showMenu()};
  b.querySelectorAll(".stb").forEach(x=>x.onclick=()=>go(x.dataset.t));
  b.querySelectorAll("[data-go]").forEach(x=>x.onclick=()=>go(x.dataset.go,x.dataset.st));
  b.querySelectorAll("[data-lk]").forEach(x=>x.onclick=()=>{sfx("tikla");lvLockPop(x.dataset.id)});
  b.querySelectorAll("[data-b]").forEach(x=>x.onclick=()=>{sfx("tikla");ask(x.dataset.b)});
  b.querySelectorAll("[data-sb]").forEach(x=>x.onclick=()=>{sfx("tikla");setAsk(x.dataset.sb,()=>draw(true),earn)});
  b.querySelectorAll("[data-pc]").forEach(x=>x.onclick=()=>{sfx("tikla");const id=x.dataset.pc;if(!WAL.own.includes(id))ask(id)});
  b.querySelectorAll("[data-su]").forEach(x=>x.onclick=async()=>{sfx("tikla");x.disabled=true;x.textContent="Takılıyor…";await stUse(SETS.find(y=>y.id==x.dataset.su));draw(true)});
  shWire(b,()=>draw(true),draw);ktSee(b);
  b.querySelectorAll("[data-ki]").forEach(x=>x.onclick=()=>{sfx("tikla");kiOpen(SETS.find(y=>y.id==x.dataset.ki))});
  };
 const ort=()=>{const o=menu().querySelector(".stb.on");if(o&&o.scrollIntoView)o.scrollIntoView({block:"nearest",inline:"center"})};
 draw();ort();await Promise.all([walLoad(true),catLoad().catch(e=>__ce(e))]);try{if(CAT)localStorage.setItem("fa_shs",String(CAT.de))}catch(e){__ce(e)}if(!menu().querySelector(".sgr"))return;if(au&&CAT&&tab=="jk")tab="on";draw(true);if(!au)ort();
 if(fid&&!WAL.own.includes(fid)){const r=menu().querySelector(`.sit[data-id="${fid}"]`);if(r)r.scrollIntoView({block:"center"});shopAsk(fid,()=>draw(true),()=>{tab="info";draw(true)})}}
const shPlay=id=>{if(!mute&&VCAL===id)return;vicStop();if(/^mu_/.test(id)){if(mute)return toast("Ses kapalı");VCAL=id;const n=VNO,k=id=="mu_klasik"?"zafer":id;let b=0;Object.keys(SB).forEach(x=>{if(/^mu_/.test(x)&&x!==k)delete SB[x]});const f=()=>{if(b++||n!==VNO)return;if(vicRec(k)){musKis(.45);muCal(id,SB[k].duration)}else{VCAL=null;toast("Ses henüz hazır değil")}};
 try{const c=ac();c.state=="suspended"&&c.resume()}catch(e){__ce(e)}sesCoz(k=="zafer"?"snd":k,k).then(f);window.setTimeout(f,8000)}else{const c=PT()?[innerHeight/2,innerWidth/2]:[innerWidth/2,innerHeight/2];fxPlay(id,c[0],c[1])}};
// geri sayımlar yalnızca mağaza açıkken işler; süre dolunca katalog yeniden okunur
LOOP(()=>{const L=document.querySelectorAll("#menu .sgr [data-cd]");if(!L.length||!CAT)return;let z=0;L.forEach(e=>{const k=+e.dataset.cd-catNow();if(k<=0)z=1;setTxt(e,cdT(k))});if(z&&Date.now()-(CAT.t||0)>15e3){CAT.t=Date.now();catLoad().then(()=>{if(document.querySelector("#menu .sgr")&&window.__shd)window.__shd()}).catch(e=>__ce(e))}},1000);
// satın alma penceresindeki büyük önizleme
function shBig(it){const[id,ty]=it,l=lkCur()||{};let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 if(ty=="fr")return avH({a:l.a,p:l.p,f:id},84,nk);if(ty=="av")return avH({a:it[5],p:null,f:l.f},84,nk);
 if(ty=="sp"||ty=="em")return pkIn(id,46,0);
 if(ty=="un")return`<span class="unp">${avH(l,46,nk)}<span><b>${esc(nk)}</b>${unT(id)}</span></span>`;return shopPrev(it)}
function shopAsk(id,done,earn){const it=SHOP.find(x=>x[0]==id);if(!it)return;if(SZI.includes(id)&&szSt()!="acik"){toast("Sezon 1 koleksiyonu çok yakında açılacak");return}if(lvLock(id)){lvLockPop(id);return}
 if(["jk7","jk11","jk16","jk17"].includes(id)&&!WAL.adm&&!WAL.own.includes("jks3")){const sl=SHOP.find(x=>x[0]=="jks3"),q=document.createElement("div");q.className="shq";q.innerHTML=`<div class="shc"><div class="shp">${shopPrev(sl)}</div><b class="shn">Harita slotu gerekli</b><p style="margin:0 0 4px;font-size:13px;line-height:1.35;opacity:.9">${it[2]} jokerini kullanabilmek için önce Harita Joker Slotunu satın almalısın.</p><div class="shbt"><button class="shx">Vazgeç</button><button class="shy">Slota Git</button></div></div>`;document.body.appendChild(q);const c=()=>{q.classList.add("out");setTimeout(()=>q.remove(),200)};q.onclick=v=>{if(v.target===q){sfx("tikla");c()}};q.querySelector(".shx").onclick=()=>{sfx("tikla");c()};q.querySelector(".shy").onclick=()=>{sfx("tikla");c();shopAsk("jks3",done,earn)};return}
 const pr=prOf(it),dl=dlOf(id),st=CAT&&SETS.find(x=>x.it.includes(id)),have=WAL.g||0,ok=have>=pr;
 const e=document.createElement("div");e.className="shq";
 e.innerHTML=`<div class="shc${rrC(id)}"><div class="shp">${shBig(it)}</div><b class="shn">${it[2]}</b>${rrT(id)}${st?`<small class="shs">${st.n} setinin parçası${CAT.so?" · Set halinde %"+CAT.so+" indirimli":""}</small>`:""}<div class="shpc">${GC(20)}${dl?`<s>${tn(it[4])}</s>`:""}<b>${tn(pr)}</b></div>${ok?`<div class="shbl"><span>Bakiye</span><b>${tn(have)}</b><i>›</i><b class="shnw">${tn(have-pr)}</b></div>`:`<div class="shlw"><div class="shbar"><i style="width:${Math.max(4,Math.min(100,have/pr*100))}%"></i></div><span>${tn(pr-have)} altın eksik</span></div>`}<div class="shbt"><button class="shx">${ok?"Vazgeç":"Kapat"}</button>${ok?'<button class="shy">Satın Al</button>':(earn?'<button class="shy shw">Altın Kazan</button>':"")}</div></div>`;document.body.appendChild(e);
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200)};
 e.onclick=ev=>{if(ev.target===e){sfx("tikla");cl()}};
 e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};
 const w=e.querySelector(".shw");if(w)w.onclick=()=>{sfx("tikla");cl();earn&&earn()};
 const n=e.querySelector(".shy:not(.shw)");if(n)n.onclick=async()=>{sfx("tikla");n.disabled=true;try{await walBuy(id);sfx("badge");cl();toast(it[2]+" envanterine eklendi");done&&done()}catch(er){n.disabled=false;const m=String(er&&er.message||er);toast(m);if(/Fiyat değişti/.test(m)){cl();catLoad().then(()=>done&&done()).catch(x=>__ce(x))}}}}
// set tamamlanınca ödül çerçevesi kartı
function setDone(rw){const x=RWD[rw];if(!x||document.querySelector(".shq.std2"))return;if(isKt(x))return ktDone(x);const l=lkCur()||{};let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const e=document.createElement("div");e.className="shq std2";e.innerHTML=`<div class="shc rr4"><small class="stz">SET TAMAMLANDI</small><div class="shp">${avH({a:l.a,p:l.p,f:rw},92,nk)}</div><b class="shn">${SHOP.find(y=>y[0]==rw)[2]}</b><small class="shs">${x.n} setinin ödülü</small><div class="shbt"><button class="shx">Sonra</button><button class="shy">Kullan</button></div></div>`;document.body.appendChild(e);sfx("badge");
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200);if(document.querySelector("#menu .sgr")&&window.__shd)window.__shd()};
 e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};e.querySelector(".shy").onclick=async()=>{sfx("tikla");e.querySelector(".shy").disabled=true;await lookSave(undefined,undefined,rw);cl()}}
window.setDone=setDone;
// set kartı kazanıldı: takılı kart yoksa kendiliğinden takılır
async function ktDone(x){let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}const au=!WAL.eq.kt,l=lkCur()||{};if(au){try{await walEquip("kt",x.rw)}catch(e){__ce(e)}}const on=WAL.eq.kt==x.rw;
 const e=document.createElement("div");e.className="shq std2";e.innerHTML=`<div class="shc rr4 ktc"><small class="stz">SET TAMAMLANDI</small><b class="shn">${x.n}</b><div class="ktv hk">${ktH(x.rw)}${avH({a:l.a,p:l.p,f:x.rf},50,nk)}<span><b>${esc(nk||"Oyuncu")}</b>${unL(WAL.u)}</span></div><div class="kt3">${RW3.map((t,i)=>i==1?`<button type="button" class="ktg"><svg viewBox="0 0 24 24"><path d="M8 5.500v13l11-6.500z"/></svg>${t}</button>`:`<span>${t}</span>`).join("")}</div>${on?'<small class="shs">Arka planın takıldı. Profil resmi ekranından değiştirebilirsin</small>':'<small class="shs">Arka planını profil resmi ekranından takabilirsin</small>'}<div class="shbt"><button class="shx">${on?"Tamam":"Sonra"}</button><button class="shy">Seti Kullan</button></div></div>`;document.body.appendChild(e);sfx("badge");ktSee(e);
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200);if(document.querySelector("#menu .sgr")&&window.__shd)window.__shd()};e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};
 e.querySelector(".shy").onclick=async()=>{sfx("tikla");e.querySelector(".shy").disabled=true;await stUse(x);cl()};e.querySelector(".ktg").onclick=()=>{sfx("tikla");girDemo(x)}}
// ===== SET KARTI VE MAÇA GİRİŞ GÖSTERİSİ (v5.81) =====
const KTC={"altin":"a-nef pr","kutup":"a-nef dn","firtina":"a-sim dn","deniz":"d2 dr","gece":"a-par dr","col":"a-nef dr","demir":"a-ate up","ejder":"a-ate up","fetih":"fl up","anka":"a-nef up"},KTX={altin:"fx_altin",kutup:"fx_buz",firtina:"fx_simsek",deniz:"fx_dalga",gece:"fx_pence",col:"fx_kum",demir:"fx_sarsinti",ejder:"fx_alev",fetih:"fx_kilic",anka:"fx_alev"};
const okKt=k=>typeof k=="string"&&!!KTC[k.slice(3)]&&k.slice(0,3)=="kt_"?k:null,ktOf=u=>!u?null:u===WAL.u&&WAL.g!=null?okKt(WAL.eq&&WAL.eq.kt):LOOK[u]?LOOK[u].k||null:null;
const ktH=k=>okKt(k)?`<span class="kt kt-${k.slice(3)} ${KTC[k.slice(3)]}"></span>`:"";
// kart yalnızca ekranda görünürken hareket eder (uzun listelerde bellek ve pil için)
const KIO=typeof IntersectionObserver=="undefined"?null:new IntersectionObserver(L=>L.forEach(x=>x.target.classList.toggle("on",x.isIntersecting)));
const ktSee=r=>r&&r.querySelectorAll(".kt:not([data-o])").forEach(e=>{e.dataset.o=1;KIO?KIO.observe(e):e.classList.add("on")});
let GRT=0;
// Anka kartında kuş katmanlarına ayrılır: alevin içinden kanat çırparak yükselir (css .rise)
const girKt=(k,calm)=>{const h=ktH(k).replace('"kt ','"kt on ');return k=="kt_anka"&&!calm?h.replace('"kt ','"kt rise ').replace("></span>",'><i class="akb"><i></i><i></i><i></i></i><i class="akf"></i></span>'):h};
const girBox=(x,i,calm)=>{const t=SETS.find(y=>"kt_"+y.id==x.k);return`<div class="grb" style="--c:${x.c};--i:${i};--d:${i%2?1:-1}"><div class="grc hk">${girKt(x.k,calm)}<i class="grs"></i></div><span class="gra">${avH(x.lk,64,x.n)}</span><span class="grn"><small>${t.n} Seti</small><b>${esc(x.n)}</b>${x.un&&UNV[x.un]?`<em class="unl">${unT(x.un)}</em>`:""}</span></div>`};
// setin efektini kartın (a) manzara tarafında oynatır; kartla birlikte silinir
const girFx=(a,k,r,dx,ses)=>{fxPlay(KTX[k.slice(3)],0,0);const c=[...document.body.children].filter(y=>y.className=="cfxc").pop();if(!c)return;if(ses&&k=="kt_fetih")c.vur=()=>play("gir_kilic")||play("kilic");c.className="cfxc gfx";c.style.left=a.offsetWidth-a.offsetHeight*(dx||(k=="kt_anka"?1.66:1.85))-200+"px";c.style.top=a.offsetHeight*.94-350+"px";c.style.setProperty("--k",(a.offsetHeight/r).toFixed(3));a.appendChild(c)};
// L: [{k,lk,n,un,c}]. Bütün set sahipleri aynı anda tanıtılır, süre 2 saniyeyi geçmez
function girPlay(L){document.querySelectorAll(".gir,.rdx").forEach(e=>e.remove());clearTimeout(GRT);L=L.filter(x=>okKt(x.k)).slice(0,4);if(!L.length)return 0;
 const calm=document.body.classList.contains("lite2")||matchMedia("(prefers-reduced-motion:reduce)").matches,e=document.createElement("div");e.className="ovl gir g"+L.length+(calm?" calm":"");
 e.innerHTML=`<i class="grd"></i><div class="grl">${L.map((x,i)=>girBox(x,i,calm)).join("")}</div>`;
 document.body.appendChild(e);try{girSnd(L[0].k.slice(3));if(!mute&&L.some(x=>x.k=="kt_fetih"))sesCoz("gir","gir_kilic")}catch(x){__ce(x)}
 // fetih efekti kartın manzara tarafında oynar ve kartla birlikte çıkar; birden çok kart varken kendi kartının dışına taşmaz
 if(!calm)L.forEach((x,i)=>setTimeout(()=>{const a=e.isConnected&&e.querySelectorAll(L.length>1?".grc":".grb")[i];if(a)girFx(a,x.k,L.length>1?172:150,0,!i)},430+i*70));
 GRT=setTimeout(()=>e.remove(),2050);return 2000}
// Set ödülleri sayfası (mağazadaki i düğmesi): üç ödül, seçilen setin kendi görüntüsüyle anlatılır
let KIP=null;
function kiOpen(x){const m=girMe(x),calm=document.body.classList.contains("lite2")||matchMedia("(prefers-reduced-motion:reduce)").matches,bd=SBD.find(y=>y[0]==x.id),e=document.createElement("div");e.className="shq";
 e.innerHTML=`<div class="shc kis${calm?" calm":""}" style="--c1:${bd[3]};--c2:${bd[4]}"><div class="kih"><b>${x.n}</b><small>${x.it.length} parçayı tamamlayan üç ödülü birden alır</small></div><div class="kig"><section><div class="kst"><div class="ktv hk">${ktH(x.rw)}${avH(m.lk,46,m.n)}<span><b>${esc(m.n)}</b></span></div></div><h4>Profil Arka Planı</h4><p>Adının arkasında hareketli manzara olur. Profilinde, sıralamada ve üç kişilik maçta herkes görür.</p></section><section><button type="button" class="kst kgs" title="Tam ekran izle"><span class="kgb"></span><svg viewBox="0 0 24 24"><path d="M8 5.500v13l11-6.500z"/></svg></button><h4>Maça giriş gösterisi</h4><p>Arka planın takılıyken her maçın başında adın ve setin efekti ekrana gelir. Online maçta rakiplerin de görür.</p></section><section><div class="kst krz"><i></i><span>${medSvg("set_"+x.id)}</span></div><h4>Rozet</h4><p>Kariyer ekranında, Setler bölümünde durur. Profiline bakan herkes görür.<em class="kpz"></em></p></section></div><div class="shbt"><button class="shx">Kapat</button></div></div>`;
 document.body.appendChild(e);ktSee(e);
 const g=e.querySelector(".kgb"),pl=()=>{if(!e.isConnected)return clearInterval(tm);if(document.hidden||document.querySelector(".gir"))return;g.innerHTML=girBox(m,0,calm);const a0=g.firstChild;a0.style.setProperty("--kr",-.21*(a0.offsetHeight*7.5-a0.offsetWidth)+"px");if(!calm)setTimeout(()=>{const a=g.querySelector(".grb");if(a&&a.isConnected)girFx(a,m.k,150,.78)},430)};let tm=0;pl();if(!calm)tm=setInterval(pl,3450);
 const pz=()=>{const p=KIP&&KIP["set_"+x.id];if(p&&e.isConnected)e.querySelector(".kpz").innerHTML=`${GC(14)}${tn(p[0])} altın ve ${tn(p[1])} TP`};
 if(KIP)pz();else{const s=SBX();if(s&&s.badgeRewards)s.badgeRewards().then(r=>{KIP=r&&r.prizes||null;pz()}).catch(z=>__ce(z))}
 const cl=()=>{clearInterval(tm);e.classList.add("out");setTimeout(()=>e.remove(),200)};
 e.onclick=v=>{if(v.target===e){sfx("tikla");cl()}};e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};e.querySelector(".kgs").onclick=()=>{sfx("tikla");girDemo(x)}}
// online maçta koltuklardaki set sahipleri (görünümler gelmediyse en çok 0,9 sn beklenir), botlu maçta yalnızca oyuncunun kendi kartı
async function girShow(){try{const n=M4?4:3,S=OL.on?[...Array(n).keys()].map(k=>({k,u:seatUid(k)})).filter(x=>x.u):[{k:0,u:WAL.u}];let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 if(OL.on)await Promise.race([looksLoad(S.map(x=>x.u)),new Promise(r=>setTimeout(r,900))]);
 // seviyesi (toplam TP) en yüksek oyuncu en üstte; eşitlikte sıra bütün cihazlarda aynı olsun diye kimliğe bakılır
 const lv=u=>+(window.LVL&&window.LVL[u])||0;S.sort((a,b)=>lv(b.u)-lv(a.u)||(a.u<b.u?-1:1));
 return girPlay(S.map(({k,u})=>{const me=k==0;return{k:ktOf(u),lk:me?lkCur():LOOK[u],n:me?(ME.nick||nk||NM[0]):NM[k],un:unOf(u),c:cv(COL[k])}}))}catch(e){__ce(e);return 0}}
// joker ekranındaki portreler: oyuncuların görünümü gelince satır yeniden çizilir
window.jrBak=f=>{if(!OL.on)return;const g=GID,L=[...Array(M4?4:3).keys()].map(seatUid).filter(Boolean);if(L.some(u=>!LOOK[u]))looksLoad(L).then(()=>{g===GID&&f()}).catch(e=>__ce(e))};
window.girPlay=girPlay;window.girHas=()=>!!ktOf(WAL.u);
window.girG=(f,t)=>{const g=GID;girShow().then(ms=>{if(g===GID)gt(f,Math.max(t||0,ms))})};

const lkCur=()=>{const u=LKU||WAL.u||MEID,l=u&&LOOK[u],m=lkSelf();return l&&(l.a!=null||l.p)?l:(m.a!=null||m.p?Object.assign({},l||{},m):(l||m))};
// resim henüz bilinmiyorsa baş harf yerine boş halka çizilir, yanlış resim görünüp değişmez
window.avMe=(sz,n)=>{const l=lkCur(),u=LKU||WAL.u;return u&&!LOOK[u]&&LKF[u]&&!(l&&(l.a!=null||l.p))?`<span class="pfa lkw" style="width:${sz}px;height:${sz}px"></span>`:avH(l,sz,n)};
// ===== BÖLGE RENGİ & BAYRAK =====
const RCS={rc_mor:["#9b59d0",277],rc_turuncu:["#f08a1c",32],rc_turkuaz:["#12b5b0",178],rc_pembe:["#ff5fa2",331],rc_altin:["#e0b100",48],rc_gece:["#3b4252",null]};
const BAYI={bay_kartal:10,bay_aslan:6,bay_kurt:11,bay_kaplan:12,bay_boga:13,bay_ejder:14};
const CKH={b:215,r:5,g:125};
window.rcApply=()=>{if(typeof RC_SOON!="undefined"&&RC_SOON)return;const d=RCS[WAL.eq&&WAL.eq.rc];if(!d||typeof COL=="undefined")return;document.documentElement.style.setProperty("--rc",d[0]);COL[0]="--rc"};
window.rcFilter=()=>{if(typeof RC_SOON!="undefined"&&RC_SOON)return"";const d=RCS[WAL.eq&&WAL.eq.rc];if(!d)return"";if(d[1]==null)return"filter:grayscale(.9) brightness(.6);";return"filter:hue-rotate("+(((d[1]-(CKH[CK[0]]||215))%360+360)%360)+"deg);"};
// ===== ZAFER MÜZİĞİ: her müzik ayrı dosyada (data/mu_<ad>.js), yalnızca takılı olan maç başında iner ve çözülür; varsayılan "zafer" snd içindedir =====
// VCAL: dinletilen (ya da dinletilmek üzere inen) müzik; aynısına yeniden dokunulunca baştan başlamaz
let VDUR=null,VNO=0,VCAL=null;function vicStop(){VNO++;VCAL=null;musKis(1);if(VDUR){try{VDUR()}catch(e){__ce(e)}VDUR=null}}
function vicRec(n){const o=play(n),v=VNO;if(!o)return false;o.onended=()=>{if(v===VNO){VDUR=VCAL=null;musKis(1)}};VDUR=()=>{const t=ac().currentTime;o.g.gain.setTargetAtTime(0,t,.05);o.stop(t+.3)};return true}
const muVar=id=>!!id&&id!="mu_klasik"&&/^mu_/.test(id)&&SHOP.some(x=>x[0]==id);
// takılı müzik maç başında, her sıra geçişinde ve cüzdan yanıtı gelince hazırlanır: indirilemeyen ya da geç gelen müzik maç sonuna yetişsin
window.muHaz=()=>{const m=WAL.eq&&WAL.eq.mu;if(!mute&&muVar(m)&&!SB[m])sesCoz(m,m)};
// takılı müzik henüz hazır değilse 1,5 sn beklenir, gelmezse varsayılan çalar
function vicPlay(id){if(mute)return false;
 if(id!="mu_gir"){id=id||(WAL.eq&&WAL.eq.mu);if(!muVar(id))return false;vicStop();if(vicRec(id))return true;
  const n=VNO;let b=0;const f=x=>{if(b++||n!==VNO||mute)return;if(!x||!vicRec(id))vicRec("zafer")};sesCoz(id,id).then(f);window.setTimeout(f,1500);return true}
 let c;try{c=ac();c.state=="suspended"&&c.resume()}catch(e){return false}
 const T=c.currentTime+.06,out=c.createGain(),comp=c.createDynamicsCompressor();out.gain.value=.55*Math.max(.25,typeof SV=="number"?SV:1);
 comp.threshold.value=-14;comp.knee.value=14;comp.ratio.value=5;comp.attack.value=.004;comp.release.value=.2;
 if(!c.__rb){const len=c.sampleRate*2.2|0,b=c.createBuffer(2,len,c.sampleRate);for(let ch=0;ch<2;ch++){const a=b.getChannelData(ch);for(let i=0;i<len;i++)a[i]=(Math.random()*2-1)*Math.pow(1-i/len,2.6)}c.__rb=b}
 const cvb=c.createConvolver();cvb.buffer=c.__rb;const wet=c.createGain();wet.gain.value=.26;
 out.connect(comp);out.connect(cvb);cvb.connect(wet);wet.connect(comp);comp.connect(c.destination);
 const nz=(d)=>{const n=Math.max(64,c.sampleRate*d|0),b=c.createBuffer(1,n,c.sampleRate),a=b.getChannelData(0);for(let i=0;i<n;i++)a[i]=Math.random()*2-1;return b};
 const NB=nz(2.5);
 const env=(g,t,a,d,v,h)=>{g.gain.setValueAtTime(0,T+t);g.gain.linearRampToValueAtTime(v,T+t+a);g.gain.setValueAtTime(v,T+t+Math.max(a,d*(h||0)));g.gain.exponentialRampToValueAtTime(.0008,T+t+d)};
 const tone=(f,t,d,o)=>{o=o||{};const os=c.createOscillator(),g=c.createGain();os.type=o.w||"sine";os.frequency.setValueAtTime(f,T+t);if(o.dt)os.detune.value=o.dt;
  if(o.vib){const l=c.createOscillator(),lg=c.createGain();l.frequency.value=o.vib;lg.gain.setValueAtTime(0,T+t);lg.gain.linearRampToValueAtTime(f*.012,T+t+Math.min(.35,d*.5));l.connect(lg);lg.connect(os.frequency);l.start(T+t);l.stop(T+t+d+.1)}
  env(g,t,o.a||.012,d,o.v||.18,o.h);let nd=os;if(o.f){const bq=c.createBiquadFilter();bq.type="lowpass";bq.frequency.value=o.f;os.connect(bq);nd=bq}nd.connect(g);g.connect(o.o||out);os.start(T+t);os.stop(T+t+d+.05)};
 const noise=(t,d,o)=>{o=o||{};const s=c.createBufferSource();s.buffer=NB;const bq=c.createBiquadFilter();bq.type=o.ty||"highpass";bq.frequency.setValueAtTime(o.fq||5000,T+t);if(o.fq2)bq.frequency.exponentialRampToValueAtTime(o.fq2,T+t+d);if(o.q)bq.Q.value=o.q;const g=c.createGain();env(g,t,o.a||.002,d,o.v||.2,o.h);s.connect(bq);bq.connect(g);g.connect(out);s.start(T+t,Math.random()*1.5);s.stop(T+t+d+.05)};
 const kick=(t,v,f0,f1)=>{const os=c.createOscillator(),g=c.createGain();os.frequency.setValueAtTime(f0||150,T+t);os.frequency.exponentialRampToValueAtTime(f1||42,T+t+.22);g.gain.setValueAtTime(v||.6,T+t);g.gain.exponentialRampToValueAtTime(.001,T+t+.34);os.connect(g);g.connect(out);os.start(T+t);os.stop(T+t+.38);noise(t,.04,{v:(v||.6)*.35,fq:2500,ty:"lowpass"})};
 const timp=(f,t,v)=>{const os=c.createOscillator(),g=c.createGain();os.frequency.setValueAtTime(f*1.35,T+t);os.frequency.exponentialRampToValueAtTime(f,T+t+.09);g.gain.setValueAtTime(v||.5,T+t);g.gain.exponentialRampToValueAtTime(.001,T+t+1.1);os.connect(g);g.connect(out);os.start(T+t);os.stop(T+t+1.2);tone(f*2.01,t,.4,{v:(v||.5)*.25,a:.002});noise(t,.05,{v:(v||.5)*.4,fq:900,ty:"lowpass"})};
 const brass=(f,t,d,v)=>{v=v||.12;[-10,0,10].forEach(dt=>{const os=c.createOscillator(),bq=c.createBiquadFilter(),g=c.createGain();os.type="sawtooth";os.frequency.value=f;os.detune.value=dt;bq.type="lowpass";bq.Q.value=1.2;bq.frequency.setValueAtTime(f*1.2,T+t);bq.frequency.linearRampToValueAtTime(Math.min(5200,f*7),T+t+.09);bq.frequency.linearRampToValueAtTime(f*4,T+t+d);env(g,t,.035,d,v/3,.7);os.connect(bq);bq.connect(g);g.connect(out);os.start(T+t);os.stop(T+t+d+.05)})};
 const bell=(f,t,d,v)=>{[[1,1,1],[2.0,.55,.8],[2.76,.5,.7],[4.07,.3,.5],[5.4,.22,.4],[6.8,.12,.3]].forEach(([m,a,l])=>tone(f*m,t,d*l,{v:(v||.14)*a,a:.002}))};
 const F=s=>{const m=/^([A-G])([#b]?)(\d)$/.exec(s),b={C:0,D:2,E:4,F:5,G:7,A:9,B:11}[m[1]]+(m[2]=="#"?1:m[2]=="b"?-1:0);return 440*Math.pow(2,(b+12*(+m[3]+1)-69)/12)};
 {noise(0,.5,{v:.2,fq:400,fq2:5200,ty:"bandpass",q:.8,a:.4,h:.9});tone(F("D2"),0,.45,{w:"sawtooth",v:.05,f:300,a:.4,h:.9});const L=.42;kick(L,.95,120,34);timp(73.4,L,.8);noise(L,.9,{v:.13,fq:4200,fq2:8000,a:.003});["D3","A3","D4","F#4","A4"].forEach(n=>brass(F(n),L,1.05,.12));brass(F("D5"),L+.16,.9,.13);["A5","D6"].forEach((n,i)=>bell(F(n),L+.3+i*.1,1.2,.05))}
 return true}
window.vicPlay=vicPlay;window.vicStop=vicStop;
// ===== FETİH EFEKTLERİ =====
const FXS={fx_alev:["","#ff7a1a"],fx_yildiz:["","#ffd54a"],fx_simsek:["","#7fd4ff"],fx_konfeti:["","#ffffff"],fx_altin:["","#ffd54a"],fx_kilic:["","#ffffff"],fx_buz:["","#bfe9ff"],fx_anka:["","#ff9a3a"],fx_dalga:["","#4fc8f0"],fx_pence:["","#a05bff"],fx_kum:["","#e6b04a"],fx_sarsinti:["","#ff6a2a"]};
function fxPlay(id,x,y){const d=FXS[id];if(!d)return;const low=document.body.classList.contains("low"),dpr=low?1:Math.min(2,window.devicePixelRatio||1),W=400,H=500,AX=200,AY=350,q=low?.5:1,R=Math.random,TAU=Math.PI*2;
 const cv=document.createElement("canvas");cv.width=W*dpr;cv.height=H*dpr;cv.className="cfxc";cv.style.cssText=`left:${x-AX}px;top:${y-AY}px;width:${W}px;height:${H}px`;document.body.appendChild(cv);const g=cv.getContext("2d");if(!g){cv.remove();return}g.scale(dpr,dpr);
 const P=[],rings=[],add=p=>(P.push(p),p),pal=["#ffd54a","#ff4d6d","#4cc9f0","#7bd88f","#ffffff","#c77dff","#ff9f1c"];
 let flashS=0,lay=[],ev=[],slashes=[],flashT=0,flashC="255,230,160",bolts=[],T=0,last=performance.now(),dur=1.9;
 const ring=(r1,life,col,w,dl)=>rings.push({r1,life,col,w:w||3,d:dl||0});
 const star=(c,r,rot,pt)=>{g.beginPath();for(let i=0;i<pt*2;i++){const a=rot+i*Math.PI/pt-Math.PI/2,rr=i%2?r*.45:r;g.lineTo(c[0]+Math.cos(a)*rr,c[1]+Math.sin(a)*rr)}g.closePath()};
 const bolt=(x0,y0,x1,y1,dev)=>{let pts=[[x0,y0],[x1,y1]];for(let s=0;s<6;s++){const n=[pts[0]];for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,l=Math.hypot(b[0]-a[0],b[1]-a[1]);n.push([mx+(R()-.5)*l*dev,my+(R()-.5)*l*dev*.4],b)}pts=n}return pts};
 if(id=="fx_alev"){flashC="255,170,60";flashT=.18;ring(70,.7,"255,150,40",4);ring(110,.9,"255,90,20",2,.08);
  for(let i=0,n=70*q|0;i<n;i++)add({k:"f",x:(R()-.5)*34,y:R()*8,vx:(R()-.5)*26,vy:-(60+R()*120),life:.55+R()*.65,s:12+R()*16,d:R()*.5,sw:R()*TAU});
  for(let i=0,n=26*q|0;i<n;i++)add({k:"e",x:(R()-.5)*40,y:0,vx:(R()-.5)*50,vy:-(90+R()*170),life:.8+R()*.9,s:1.2+R()*1.8,d:R()*.4,sw:R()*TAU})}
 else if(id=="fx_yildiz"){flashC="255,226,120";flashT=.16;ring(95,.75,"255,213,74",3);ring(140,.95,"255,244,190",1.5,.1);
  for(let i=0,n=18*q|0;i<n;i++){const a=i/n*TAU+R()*.3,v=140+R()*190;add({k:"s",x:0,y:0,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:.9+R()*.6,s:7+R()*10,rot:R()*TAU,vr:(R()-.5)*7,d:R()*.08,pt:5})}
  for(let i=0,n=36*q|0;i<n;i++){const a=R()*TAU,v=60+R()*260;add({k:"t",x:0,y:0,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:.6+R()*.8,s:1+R()*2,d:R()*.15})}
  add({k:"fl",x:0,y:0,life:.7,s:70,d:0})}
 else if(id=="fx_simsek"){flashC="170,215,255";flashT=.22;dur=1.5;
  const b1=bolt(AX+(R()-.5)*60,-10,AX,AY,.5);bolts.push({p:b1,t0:0,life:.5,br:[]});
  for(let k=0;k<3;k++){const i=3+(R()*(b1.length-6)|0),s=b1[i];bolts[0].br.push(bolt(s[0],s[1],s[0]+(R()-.5)*170,s[1]+60+R()*90,.6))}
  bolts.push({p:bolt(AX+(R()-.5)*30,-10,AX,AY,.45),t0:.13,life:.35,br:[]});
  ring(80,.6,"110,190,255",4,.03);ring(130,.8,"190,230,255",2,.1);
  for(let i=0,n=30*q|0;i<n;i++){const a=-R()*Math.PI,v=90+R()*230;add({k:"sp",x:0,y:0,vx:Math.cos(a)*v*(R()<.5?-1:1),vy:Math.sin(a)*v,life:.4+R()*.5,s:1.4,d:.02+R()*.08,gv:520})}}
 else if(id=="fx_altin"){flashC="255,205,70";flashT=.18;dur=2.6;ring(85,.7,"255,205,70",3);ring(130,.95,"255,240,170",1.5,.08);
  const spr=window.__cs||(()=>{const S=96,c=document.createElement("canvas");c.width=c.height=S;const x=c.getContext("2d");x.scale(S/24,S/24);x.lineWidth=1.4;x.fillStyle="#f5b800";x.strokeStyle="#a86a00";x.beginPath();x.arc(12,12,10.5,0,TAU);x.fill();x.stroke();x.lineWidth=1.2;x.fillStyle="#ffd84a";x.strokeStyle="#d99a00";x.beginPath();x.arc(12,12,7.6,0,TAU);x.fill();x.stroke();x.fillStyle="#f5b800";x.fill(new Path2D("M12 6.6l1.5 3.1 3.4.5-2.5 2.4.6 3.4-3-1.6-3 1.6.6-3.4-2.5-2.4 3.4-.5z"));x.strokeStyle="#fff6c8";x.lineWidth=1.3;x.lineCap="round";x.stroke(new Path2D("M6.2 8.2A7 7 0 0 1 12 5"));return window.__cs=c})();
  lay.push(()=>{const f=Math.min(1,T/.6),gr=g.createRadialGradient(AX,AY+30,0,AX,AY+30,110*f);gr.addColorStop(0,"rgba(255,200,60,"+.5*(1-Math.min(1,Math.max(0,T-1.2)/1.2))+")");gr.addColorStop(1,"rgba(255,170,0,0)");g.fillStyle=gr;g.globalCompositeOperation="lighter";g.beginPath();g.ellipse(AX,AY+30,110*f,40*f,0,0,TAU);g.fill()});
  for(let i=0,n=(low?16:34);i<n;i++){const a=-Math.PI/2+(R()-.5)*1.5,v=330+R()*330;add({k:"gc",sim:1,x:(R()-.5)*14,y:0,vx:Math.cos(a)*v*.5,vy:Math.sin(a)*v,gv:1050,fl:42+R()*10,life:1.8+R()*.7,s:11+R()*5,ph:R()*TAU,sp:9+R()*9,tl:(R()-.5)*.8,d:R()*.22,sprite:spr})}
  for(let i=0,n=24*q|0;i<n;i++){const a=R()*TAU,v=40+R()*210;add({k:"tw",x:0,y:0,vx:Math.cos(a)*v,vy:Math.sin(a)*v-50,life:.8+R()*.8,s:3+R()*5,d:R()*.6,ph:R()*TAU})}}
 else if(id=="fx_kilic"){flashC="255,245,225";flashT=0;dur=1.7;
  const SW=70,SH=270,sp=document.createElement("canvas");sp.width=SW*2;sp.height=SH*2;{const x=sp.getContext("2d");x.scale(2,2);
   let gr=x.createLinearGradient(24,0,46,0);gr.addColorStop(0,"#7f8ca0");gr.addColorStop(.46,"#f7fbff");gr.addColorStop(.54,"#cfd9e6");gr.addColorStop(1,"#8794a8");
   x.fillStyle=gr;x.strokeStyle="#4d586a";x.lineWidth=1.2;x.beginPath();x.moveTo(35,4);x.lineTo(43,52);x.lineTo(44,192);x.lineTo(26,192);x.lineTo(27,52);x.closePath();x.fill();x.stroke();
   x.strokeStyle="rgba(70,82,100,.8)";x.lineWidth=2;x.beginPath();x.moveTo(35,34);x.lineTo(35,180);x.stroke();x.strokeStyle="rgba(255,255,255,.9)";x.lineWidth=1;x.beginPath();x.moveTo(33.2,40);x.lineTo(33.2,178);x.stroke();
   gr=x.createLinearGradient(0,192,0,206);gr.addColorStop(0,"#fff1a8");gr.addColorStop(.5,"#e0a826");gr.addColorStop(1,"#8a5a05");x.fillStyle=gr;x.strokeStyle="#6b4304";x.lineWidth=1.2;x.beginPath();x.moveTo(8,196);x.quadraticCurveTo(10,190,18,192);x.lineTo(52,192);x.quadraticCurveTo(60,190,62,196);x.quadraticCurveTo(60,206,52,205);x.lineTo(18,205);x.quadraticCurveTo(10,206,8,196);x.fill();x.stroke();
   gr=x.createLinearGradient(30,0,40,0);gr.addColorStop(0,"#2e170a");gr.addColorStop(.5,"#6b3d1c");gr.addColorStop(1,"#2e170a");x.fillStyle=gr;x.fillRect(31,205,8,46);x.strokeStyle="#d9a520";x.lineWidth=1;for(let y=210;y<250;y+=7){x.beginPath();x.moveTo(31,y);x.lineTo(39,y+4);x.stroke()}
   gr=x.createRadialGradient(33,255,1,35,258,10);gr.addColorStop(0,"#fff1a8");gr.addColorStop(.6,"#d9a520");gr.addColorStop(1,"#7a4c04");x.fillStyle=gr;x.beginPath();x.arc(35,258,9,0,TAU);x.fill();x.fillStyle="#d7263d";x.beginPath();x.arc(35,258,3,0,TAU);x.fill()}
  const sws=[{s:1,t0:0,x0:-190,y0:-30},{s:-1,t0:.08,x0:190,y0:-30}],TS=.27,ease=u=>u*u*u;
  const dsw=(w,u,al,extra)=>{const e=ease(u),rot=(w.s*(34+(1-e)*115)+(extra||0))*Math.PI/180,x=AX+w.x0*(1-e),y=AY-8+w.y0*(1-e);g.save();g.globalAlpha=al;g.translate(x,y-14);g.rotate(rot);g.drawImage(sp,-35,-150,SW,SH);g.restore()};
  lay.push(()=>{const fade=T>1.15?Math.max(0,1-(T-1.15)/.4):1;if(fade<=0)return;g.globalCompositeOperation="source-over";
   sws.forEach(w=>{const u=Math.min(1,Math.max(0,(T-w.t0)/TS));if(T<w.t0)return;if(u<1)for(let k=4;k>=1;k--)dsw(w,Math.max(0,u-k*.05),.14*fade*(1-k/5)+.04);const since=T-(w.t0+TS),sh=since>0?Math.sin(since*70)*3.2*Math.exp(-since*10):0;dsw(w,u,fade,sh)});
   const ti=T-.35;if(ti>0&&ti<.4){const f=1-ti/.4;g.globalCompositeOperation="lighter";const gr=g.createRadialGradient(AX,AY-22,0,AX,AY-22,70*f+10);gr.addColorStop(0,"rgba(255,250,230,"+f+")");gr.addColorStop(1,"rgba(255,200,120,0)");g.fillStyle=gr;g.beginPath();g.arc(AX,AY-22,70*f+10,0,TAU);g.fill();g.strokeStyle="rgba(255,255,255,"+f+")";g.lineWidth=2;for(let i=0;i<6;i++){const a=i*Math.PI/3+.3;g.beginPath();g.moveTo(AX,AY-22);g.lineTo(AX+Math.cos(a)*95*f,AY-22+Math.sin(a)*95*f);g.stroke()}}});
  ev.push({t:.35,fn:()=>{cv.vur&&cv.vur();flashC="255,240,210";flashT=.14;flashS=T;ring(70,.5,"255,255,255",4,T);ring(115,.7,"255,190,110",2,T+.04);
   for(let i=0,n=(low?24:60);i<n;i++){const a=R()*TAU,v=140+R()*380;add({k:"sp",x:0,y:-22,vx:Math.cos(a)*v,vy:Math.sin(a)*v-60,life:.4+R()*.6,s:1.4+R()*1.2,d:T,gv:520,fire:1,rel:1})}
   try{cv.animate([{transform:"translate(0,0)"},{transform:"translate(-5px,3px)"},{transform:"translate(4px,-3px)"},{transform:"translate(-2px,2px)"},{transform:"translate(0,0)"}],{duration:260})}catch(e){__ce(e)}}})}
 else if(id=="fx_buz"){flashC="190,230,255";flashT=.18;dur=2.4;
  const cr=[];for(let i=0;i<10;i++){const a=i/10*TAU+R()*.5,L=85+R()*55,pts=[[0,0]];for(let k=1;k<=5;k++){const r=L*k/5,j=(R()-.5)*.35;pts.push([Math.cos(a+j)*r,Math.sin(a+j)*r])}cr.push(pts)}
  const spk=[[-52,78,19,.14],[52,70,18,.16],[-24,112,22,.06],[24,104,21,.09],[0,132,26,0],[-80,56,14,.2],[80,52,14,.22]].map(([x,h,w,d],i)=>({x:x*.78,y:Math.abs(x)*.08,h,w,d,a:(x/110)*.5+(R()-.5)*.12}));
  const mist=Array.from({length:low?4:10},()=>({x:(R()-.5)*150,y:(R()-.5)*20,r:26+R()*26,d:R()*.5,vy:-(16+R()*28)}));
  const gone={v:false};
  lay.push(()=>{
   g.globalCompositeOperation="lighter";const fp=Math.min(1,T/.45),fa=1-Math.min(1,Math.max(0,T-1.3)/.9);
   g.save();g.translate(AX,AY+8);g.scale(1,.42);let gr=g.createRadialGradient(0,0,0,0,0,140*fp);gr.addColorStop(0,"rgba(190,235,255,"+.5*fa+")");gr.addColorStop(.7,"rgba(120,200,255,"+.22*fa+")");gr.addColorStop(1,"rgba(120,200,255,0)");g.fillStyle=gr;g.beginPath();g.arc(0,0,140*fp,0,TAU);g.fill();
   g.strokeStyle="rgba(225,247,255,"+.85*fa+")";g.lineWidth=1.6;cr.forEach(p=>{g.beginPath();const n=Math.max(1,Math.ceil(fp*(p.length-1)));for(let i=0;i<=n;i++){const q=p[i],s=i==n?(fp*(p.length-1)-(n-1)):1,pr=p[Math.max(0,i-1)];const X=i==n?pr[0]+(q[0]-pr[0])*Math.min(1,s):q[0],Y=i==n?pr[1]+(q[1]-pr[1])*Math.min(1,s):q[1];i?g.lineTo(X,Y):g.moveTo(X,Y)}g.stroke()});g.restore();
   mist.forEach(m=>{const t=T-m.d;if(t<0||t>1.8)return;const f=t/1.8,r=m.r*(1+f*.8),al=Math.sin(f*Math.PI)*.22,gm=g.createRadialGradient(AX+m.x,AY+m.y+m.vy*t,0,AX+m.x,AY+m.y+m.vy*t,r);gm.addColorStop(0,"rgba(200,235,255,"+al+")");gm.addColorStop(1,"rgba(200,235,255,0)");g.fillStyle=gm;g.beginPath();g.arc(AX+m.x,AY+m.y+m.vy*t,r,0,TAU);g.fill()});
   if(gone.v)return;g.globalCompositeOperation="source-over";
   spk.forEach(s=>{const u=Math.min(1,Math.max(0,(T-.05-s.d)/.3));if(u<=0)return;const e=1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2),h=s.h*e,w=s.w*(.6+.4*Math.min(1,e));g.save();g.translate(AX+s.x,AY+s.y);g.rotate(s.a);g.globalAlpha=Math.min(1,u*1.6);
    const sh=h*.68;g.fillStyle="rgba(70,140,215,.92)";g.beginPath();g.moveTo(-w/2,0);g.lineTo(-w/2,-sh);g.lineTo(0,-h);g.lineTo(0,0);g.closePath();g.fill();
    g.fillStyle="rgba(205,240,255,.95)";g.beginPath();g.moveTo(0,0);g.lineTo(0,-h);g.lineTo(w/2,-sh);g.lineTo(w/2,0);g.closePath();g.fill();
    g.fillStyle="rgba(255,255,255,.55)";g.beginPath();g.moveTo(-w/2,-sh);g.lineTo(0,-h);g.lineTo(w/2,-sh);g.closePath();g.fill();
    const lg=g.createLinearGradient(0,0,0,-h);lg.addColorStop(0,"rgba(60,120,200,.5)");lg.addColorStop(1,"rgba(255,255,255,0)");g.fillStyle=lg;g.fillRect(-w/2,-h,w,h);
    g.strokeStyle="rgba(255,255,255,.9)";g.lineWidth=1.1;g.beginPath();g.moveTo(-w/2,0);g.lineTo(-w/2,-sh);g.lineTo(0,-h);g.lineTo(w/2,-sh);g.lineTo(w/2,0);g.moveTo(0,0);g.lineTo(0,-h);g.stroke();g.strokeStyle="rgba(255,255,255,.55)";g.beginPath();g.moveTo(-w*.22,-h*.15);g.lineTo(-w*.22,-h*.55);g.stroke();g.restore()})});
  ev.push({t:1.2,fn:()=>{gone.v=true;flashC="200,235,255";flashT=.14;flashS=T;ring(100,.7,"190,230,255",3,T);ring(150,.9,"255,255,255",1.5,T+.05);
   spk.forEach(s=>{for(let k=0,n=low?3:5;k<n;k++){const a=-Math.PI/2+s.a+(R()-.5)*1.7,v=120+R()*260;add({k:"ic",x:s.x+(R()-.5)*s.w,y:s.y-s.h*R()*.7,vx:Math.cos(a)*v,vy:Math.sin(a)*v,gv:520,life:.9+R()*.5,s:5+R()*9,rot:R()*TAU,vr:(R()-.5)*10,d:T})}});
   for(let i=0,n=24*q|0;i<n;i++){const a=R()*TAU,v=30+R()*160;add({k:"sn",x:(R()-.5)*120,y:-R()*80,vx:Math.cos(a)*v,vy:Math.sin(a)*v*.6-30,gv:90,life:.9+R()*.8,s:1.2+R()*2.2,d:T})}}});
  add({k:"fl",x:0,y:-10,life:.5,s:70,d:0})}
 else if(id=="fx_anka"){flashC="255,150,60";flashT=.22;dur=2.7;ring(80,.7,"255,140,40",4);ring(135,.95,"255,214,110",1.6,.08);
  // Tüyler bir kez çizilip saklanır; her karede yalnızca döndürülür
  const SP=window.__ank||(window.__ank=(()=>{
   const mk=(w,h,ox,oy,fn)=>{const c=document.createElement("canvas");c.width=w*2;c.height=h*2;const x=c.getContext("2d");x.scale(2,2);x.translate(ox,oy);fn(x);return{c,w,h,ox,oy}};
   // tüy: orta çizgi kavisli, uca doğru sivrilen gövde + ince sap + tek yan ışığı
   const fe=(x,px,py,an,L,w,bd,col,rim)=>{x.save();x.translate(px,py);x.rotate(an);const A=[],B=[],C=[],N=16;for(let i=0;i<=N;i++){const u=i/N,cx=L*u,cy=bd*L*u*u,hw=w*Math.pow(Math.sin(Math.PI*Math.min(1,.09+u*.91)),.62)*(1-.38*u)*(u>.86?Math.sqrt(Math.max(0,(1-u)/.14)):1);A.push([cx,cy-hw*.82]);B.unshift([cx,cy+hw]);C.push([cx,cy])}
    const gr=x.createLinearGradient(0,0,L,bd*L);col.forEach(([o,c])=>gr.addColorStop(o,c));x.shadowColor="rgba(50,4,0,.75)";x.shadowBlur=7;x.shadowOffsetY=3;x.fillStyle=gr;x.beginPath();A.concat(B).forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fill();x.shadowColor="transparent";
    const li=(P,c,lw)=>{x.strokeStyle=c;x.lineWidth=lw;x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke()};
    const rg=x.createLinearGradient(0,0,L,0);rg.addColorStop(0,"rgba(255,190,90,0)");rg.addColorStop(.5,rim);rg.addColorStop(1,"rgba(255,245,200,0)");li(A.slice(2,-1),rg,.9);li(C.slice(1,-2),rg,.7);x.restore()};
   const lp=(a,b,t)=>a+(b-a)*t,BN=[[88,-104],[72,-70],[40,-20],[0,4]],on=t=>{const k=Math.min(2.999,t*3),i=k|0,f=k-i;return[lp(BN[i][0],BN[i+1][0],f),lp(BN[i][1],BN[i+1][1],f)]},D=Math.PI/180;
   const pri=[[0,"#6d0f04"],[.28,"#c72a08"],[.6,"#ff7a18"],[.84,"#ffc64d"],[1,"rgba(255,240,190,.15)"]],cov=[[0,"#5a0b03"],[.45,"#b32207"],[.8,"#ff6a14"],[1,"#ffb84a"]],sm=[[0,"#8c1a06"],[.6,"#ee4a0d"],[1,"#ffd071"]];
   const fly=mk(250,370,16,254,x=>{for(let i=19;i>=0;i--){const t=i/19,p=on(t),L=t<.18?lp(92,146,t/.18):t<.42?lp(146,126,(t-.18)/.24):lp(126,58,(t-.42)/.58);fe(x,p[0],p[1],lp(-73,76,Math.pow(t,.86))*D,L,lp(8.6,10.4,t),lp(-.1,.13,t),pri,"rgba(255,232,160,.8)")}});
   const top=mk(250,370,16,254,x=>{for(let i=15;i>=0;i--){const t=i/15,p=on(t);fe(x,p[0],p[1],lp(-68,72,Math.pow(t,.86))*D,lp(54,36,t),7.6,lp(-.12,.08,t),cov,"rgba(255,205,120,.7)")}
    for(let i=15;i>=0;i--){const t=i/15,p=on(t);fe(x,p[0],p[1],lp(-70,62,t)*D,lp(29,22,t),5.6,-.05,sm,"rgba(255,236,180,.8)")}
    const gr=x.createLinearGradient(0,4,88,-104);gr.addColorStop(0,"#ff9a2e");gr.addColorStop(.6,"#ffd777");gr.addColorStop(1,"rgba(255,245,205,.9)");x.strokeStyle=gr;x.lineCap="round";x.lineJoin="round";x.shadowColor="rgba(255,150,40,.9)";x.shadowBlur=9;for(const[w,o]of[[5,0],[1.6,-1.4]]){x.lineWidth=w;if(o)x.strokeStyle="rgba(255,252,230,.9)";x.beginPath();x.moveTo(0,4+o);x.quadraticCurveTo(44,-10+o,68,-62+o);x.quadraticCurveTo(80,-88+o,90,-108+o);x.stroke()}});
   const bod=mk(120,150,60,104,x=>{
    // sorguç
    for(const[a,l,b]of[[-178,40,.5],[-168,52,.5],[-158,58,.48],[-148,52,.44],[-138,38,.36]])fe(x,0,-76,a*D,l,1.9,b,[[0,"#a81d06"],[.45,"#f2560f"],[.85,"#ffb53a"],[1,"rgba(255,226,150,.4)"]],"rgba(255,226,150,.6)");
    const Q=[[0,40,2],[0,26,11],[0,8,18],[0,-10,18.5],[-2,-28,14],[-4,-44,9.5],[-3,-58,7.4],[1,-70,7.8],[5,-77,6.4],[9,-80,2]],L=[],R2=[];Q.forEach(q=>{L.push([q[0]-q[2],q[1]]);R2.unshift([q[0]+q[2],q[1]])});const pts=L.concat(R2);
    const body=()=>{x.beginPath();const n=pts.length;for(let i=0;i<n;i++){const p=pts[i],q=pts[(i+1)%n],m=[(p[0]+q[0])/2,(p[1]+q[1])/2];i?x.quadraticCurveTo(p[0],p[1],m[0],m[1]):x.moveTo(m[0],m[1])}x.closePath()};
    let gr=x.createLinearGradient(-20,0,20,0);gr.addColorStop(0,"#7a1204");gr.addColorStop(.35,"#d8380a");gr.addColorStop(.62,"#ff8420");gr.addColorStop(.85,"#ffc352");gr.addColorStop(1,"#e0560f");x.fillStyle=gr;x.shadowColor="rgba(255,110,20,.85)";x.shadowBlur=12;body();x.fill();x.shadowColor="transparent";
    // gaga
    gr=x.createLinearGradient(8,-80,24,-70);gr.addColorStop(0,"#ffcf5c");gr.addColorStop(1,"#8a4a08");x.fillStyle=gr;x.beginPath();x.moveTo(8,-79);x.quadraticCurveTo(19,-79,22,-68);x.quadraticCurveTo(16,-72,8.500,-70.500);x.closePath();x.fill();
    // göğüs tüyleri
    x.save();body();x.clip();for(let r=0;r<11;r++){const y=-52+r*8,n=4;for(let i=-n;i<=n;i++){const cx=i*7.6+(r%2?3.8:0)-1.5;x.strokeStyle="rgba(255,226,150,"+(.2+.4*(i+n)/(2*n))+")";x.lineWidth=1;x.beginPath();x.moveTo(cx-3.8,y);x.quadraticCurveTo(cx,y+9,cx+3.8,y);x.stroke()}}
    gr=x.createRadialGradient(4,-6,0,4,-6,24);gr.addColorStop(0,"rgba(255,244,200,.75)");gr.addColorStop(1,"rgba(255,180,60,0)");x.fillStyle=gr;x.fillRect(-30,-40,60,80);x.restore();
    // göz: akkor bir çizgi
    x.fillStyle="#3a0702";x.beginPath();x.moveTo(1,-75.500);x.quadraticCurveTo(5,-79,9,-74.500);x.quadraticCurveTo(5,-73,1,-75.500);x.fill();x.fillStyle="#fffbe0";x.shadowColor="#ffd257";x.shadowBlur=5;x.beginPath();x.ellipse(5.200,-75.600,1.900,1.050,.15,0,TAU);x.fill()});
   return{fly,top,bod}})());
  const ez=u=>1-Math.pow(1-u,3),cl=(a,b)=>Math.min(1,Math.max(0,(T-a)/(b-a))),ss=u=>u*u*(3-2*u),im=(s,a)=>{g.globalAlpha=a;g.drawImage(s.c,-s.ox,-s.oy,s.w,s.h)};
  // kanat çırpışı kesintisiz bir salınımdır (dn: aşağı vuruş), gövde her vuruşta yükselir; hiçbir an donmaz
  const pose=()=>{const op=ez(cl(.18,.72)),fz=(T-.72)*TAU/.64,ka=ss(cl(.4,.85)),dn=ka*Math.max(0,Math.sin(fz)),go=cl(1.3,2.5);return{op,rot:-52*(1-op)+ka*(29*Math.sin(fz)+8),sx:.34+.66*op-.1*dn,y:34-74*op-44*ss(cl(.5,1.75))-7*ka*Math.sin(fz-.9)-150*go*go,a:Math.min(1,cl(.12,.34))*(1-cl(1.95,2.3)),sc:.62*(.62+.38*op)*(1+.05*dn)}};
  const plume=(i,o,a)=>{const n=26,L=[122,150,178,205,178,150,122][i]*(.3+.7*o),sp=(i-3)*13,A=[],B=[],M=[];for(let k=0;k<=n;k++){const u=k/n,x=sp*Math.pow(u,1.2)*1.75+Math.sin(T*5.2-u*4.6+i*.9)*13*u*u,y=26+L*u*(1-Math.abs(i-3)*.012),v=(u-.72)/.28,w=(u<.72?2.1+1.5*Math.sin(u/.72*Math.PI):0)+(v>-.25?Math.max(0,Math.sin(Math.PI*Math.min(1,Math.pow((v+.25)/1.25,.8))))*7.4:0);A.push([x-w,y]);B.unshift([x+w,y]);M.push([x,y])}
   const pl=(q,c)=>{g.beginPath();q.forEach((p,k)=>k?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));if(c)g.closePath()},gr=g.createLinearGradient(0,26,0,26+L);gr.addColorStop(0,"#8f1905");gr.addColorStop(.4,"#e8450c");gr.addColorStop(.72,"#ff9226");gr.addColorStop(.9,"#ffd061");gr.addColorStop(1,"rgba(255,244,200,.1)");g.globalAlpha=a;g.fillStyle=gr;pl(A.concat(B),1);g.fill();
   g.strokeStyle="rgba(255,240,190,.75)";g.lineWidth=.8;pl(M);g.stroke();const e=M[Math.round(n*.86)],d=M[Math.round(n*.8)];g.save();g.translate(e[0],e[1]);g.rotate(Math.atan2(e[1]-d[1],e[0]-d[0])-Math.PI/2);for(const[w,h,c]of[[3.9,9,"#a81d06"],[2.1,5.4,"#fff0b8"]]){g.fillStyle=c;g.beginPath();g.moveTo(0,-h);g.quadraticCurveTo(w*1.5,0,0,h);g.quadraticCurveTo(-w*1.5,0,0,-h);g.fill()}g.restore()};
  const bird=(p,a)=>{g.translate(AX,AY-14+p.y);g.scale(p.sc,p.sc);for(const i of[0,6,1,5,2,4,3])plume(i,p.op,a);for(const s of[-1,1]){g.save();g.translate(s*8,-14);g.scale(s*p.sx,1);g.save();g.rotate((p.rot+(p.lag||0))*Math.PI/180);im(SP.fly,a);g.restore();g.rotate(p.rot*Math.PI/180);im(SP.top,a);g.restore()}im(SP.bod,a)};const sol=()=>1-ez(cl(1.75,2.15));
  let pr=0,lt=0;
  lay.push(()=>{const p=pose();
   // yerden yükselen alev sütunu ve ışık huzmeleri
   g.globalCompositeOperation="lighter";const c1=cl(0,.3)*(1-cl(.6,1.3));if(c1>0)for(const[rx,ry,y,cA,cB]of[[30,190,-95,"255,120,30",.5],[13,150,-80,"255,214,130",.6],[64,26,2,"255,150,50",.75]]){const k=ry>40?ez(cl(0,.42)):1;g.save();g.translate(AX,AY+y*k);g.scale(rx/100*(.7+.3*c1),ry*k/100+.001);const gr=g.createRadialGradient(0,0,0,0,0,100);gr.addColorStop(0,"rgba("+cA+","+cB*c1+")");gr.addColorStop(.5,"rgba("+cA+","+cB*.36*c1+")");gr.addColorStop(1,"rgba("+cA+",0)");g.fillStyle=gr;g.beginPath();g.arc(0,0,100,0,TAU);g.fill();g.restore()}
   if(p.a<=0)return;const cy=AY-24+p.y;g.save();g.translate(AX,cy);g.rotate(T*.18);for(let i=0;i<14;i++){const a=i/14*TAU,l=(i%2?150:195)*p.op,gr=g.createLinearGradient(0,0,0,-l);gr.addColorStop(0,"rgba(255,200,90,"+.24*p.a+")");gr.addColorStop(1,"rgba(255,150,40,0)");g.fillStyle=gr;g.save();g.rotate(a);g.beginPath();g.moveTo(-2,0);g.lineTo(-11,-l);g.lineTo(11,-l);g.lineTo(2,0);g.fill();g.restore()}g.restore();
   let gr=g.createRadialGradient(AX,cy,0,AX,cy,175);gr.addColorStop(0,"rgba(255,180,70,"+.6*p.a+")");gr.addColorStop(.45,"rgba(255,90,20,"+.26*p.a+")");gr.addColorStop(1,"rgba(255,50,0,0)");g.fillStyle=gr;g.beginPath();g.arc(AX,cy,175,0,TAU);g.fill();
   p.lag=Math.max(-13,Math.min(13,(pr-p.rot)*(1/Math.max(.008,T-lt))*.045));pr=p.rot;lt=T;
   g.globalCompositeOperation="source-over";g.save();bird(p,p.a*sol());g.restore();
   // akkor parıltı: aynı şekil bir kez de ışık olarak eklenir
   if(!low||T>1.75){g.globalCompositeOperation="lighter";g.save();bird(p,p.a*(.12+.5*ez(cl(1.7,2.05))));g.restore()}
   // kanat uçlarından savrulan kıvılcımlar
   if(p.op>.5&&T<2.25)for(let k=0,n=low?1:3;k<n;k++){const s=R()<.5?-1:1,t=(p.rot-55-R()*50+20)*Math.PI/180,l=(90+R()*85)*p.sc;add({k:"e",x:s*(8+Math.cos(t)*l*p.sx+30*p.sc),y:-24+p.y+Math.sin(t)*l,vx:s*(8+R()*34),vy:20+R()*46-(R()<.3?70:0),life:.5+R()*.75,s:.5+R()*1.1,d:T,sw:R()*TAU})}});
  for(let i=0,n=40*q|0;i<n;i++)add({k:"f",x:(R()-.5)*52,y:R()*10,vx:(R()-.5)*40,vy:-(50+R()*130),life:.5+R()*.6,s:9+R()*13,d:R()*.55,sw:R()*TAU});
  for(let i=0,n=26*q|0;i<n;i++){const a=R()*TAU,rr=70+R()*50;add({k:"e",x:Math.cos(a)*rr,y:Math.sin(a)*rr*.42,vx:-Math.cos(a)*rr*1.7,vy:-Math.sin(a)*rr*.6-60-R()*60,life:.55+R()*.35,s:1.2+R()*1.8,d:R()*.2,sw:R()*TAU})}
  ev.push({t:.95,fn:()=>{ring(150,.8,"255,190,90",3,T);ring(105,.6,"255,240,200",1.6,T+.05);for(let i=0,n=(low?14:40);i<n;i++){const a=R()*TAU,v=110+R()*230;add({k:"sp",x:0,y:-10,vx:Math.cos(a)*v,vy:Math.sin(a)*v*.45,life:.4+R()*.5,s:1.2+R(),d:T,gv:60,fire:1})}}});
  ev.push({t:1.95,fn:()=>{for(let i=0,n=(low?24:70);i<n;i++)add({k:R()<.25?"tw":"e",x:(R()-.5)*190,y:-150-R()*120,vx:(R()-.5)*50,vy:-(14+R()*60),life:.45+R()*.5,s:.7+R()*1.5,d:T+R()*.25,sw:R()*TAU,ph:R()*TAU})}})}
 else if(id=="fx_dalga"){dur=2.45;flashT=0;const IM=.95,cl=(a,b)=>Math.max(0,Math.min(1,(T-a)/(b-a))),E=u=>1-Math.pow(1-u,3),SS=u=>u*u*(3-2*u);
  // Dalganın kesiti zamana bağlı anahtar biçimlerden sürekli hesaplanır: kabarır, dikleşir, kıvrılır, kapanır, köpük olup yayılır. Dış eğri sırt ve tepe, iç eğri dalganın yüzü
  const KT=[0,.34,.62,.84,.98,1.3,1.75],KO=[[-150,0,-100,9,-52,22,-12,31,14,30,30,25],[-150,0,-98,24,-50,68,-12,112,14,128,34,122],[-150,0,-94,30,-48,92,-6,150,42,170,84,146],[-150,0,-92,27,-44,86,4,142,66,142,110,82],[-150,0,-92,21,-40,64,14,104,80,92,126,6],[-150,0,-88,10,-30,26,30,38,88,30,142,0],[-150,0,-80,3,-20,8,40,11,100,8,150,0]],
   KI=[[150,0,112,4,82,9,62,14,45,19,30,25],[150,0,102,5,68,22,48,56,40,92,34,122],[150,0,94,4,48,20,28,62,46,112,84,146],[150,0,88,3,40,17,24,58,58,100,110,82],[150,0,94,2,46,10,36,40,82,62,126,6],[150,0,112,0,66,2,56,9,96,12,142,0],[150,0,120,0,80,0,70,2,110,3,150,0]];
  const cr=(a,b,c,d,u)=>.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u*u*u),N=low?14:22;
  const shp=(K,t)=>{let i=0;while(i<KT.length-2&&t>KT[i+1])i++;const u=Math.max(0,Math.min(1,(t-KT[i])/(KT[i+1]-KT[i]))),k=j=>K[Math.max(0,Math.min(K.length-1,j))],p=[];for(let q2=0;q2<12;q2++)p.push(cr(k(i-1)[q2],k(i)[q2],k(i+1)[q2],k(i+2)[q2],u));
   const o=[],at=(j,c)=>p[Math.max(0,Math.min(5,j))*2+c];for(let n=0;n<=N;n++){const v=n/N*5,j=Math.min(4,v|0),w=v-j;o.push([cr(at(j-1,0),at(j,0),at(j+1,0),at(j+2,0),w),-Math.max(0,cr(at(j-1,1),at(j,1),at(j+1,1),at(j+2,1),w))])}return o};
  // köpük kümesi ve kıyıya yayılan köpük dantelası bir kez çizilir
  const mk=(w,h,f)=>{const c=document.createElement("canvas");c.width=w;c.height=h;f(c.getContext("2d"));return c};
  const fo=window.__fo||(window.__fo=mk(96,96,x=>{for(let i=0;i<26;i++){const a=R()*TAU,r=Math.sqrt(R())*27,s=8+R()*11,X=48+Math.cos(a)*r,Y=48+Math.sin(a)*r,gr=x.createRadialGradient(X-s*.25,Y-s*.3,0,X,Y,s);gr.addColorStop(0,"rgba(255,255,255,.95)");gr.addColorStop(.6,"rgba(236,250,255,.7)");gr.addColorStop(1,"rgba(190,232,248,0)");x.fillStyle=gr;x.beginPath();x.arc(X,Y,s,0,TAU);x.fill()}}));
  const la=window.__la||(window.__la=mk(384,384,x=>{const gr=x.createRadialGradient(192,192,10,192,192,186);gr.addColorStop(0,"rgba(255,255,255,.3)");gr.addColorStop(.5,"rgba(255,255,255,.55)");gr.addColorStop(.8,"rgba(255,255,255,.95)");gr.addColorStop(1,"rgba(255,255,255,.75)");x.fillStyle=gr;x.beginPath();const h=[0,1,2,3].map(()=>R()*TAU);for(let i=0;i<=120;i++){const a=i/120*TAU,rr=166+Math.sin(a*3+h[0])*7+Math.sin(a*7+h[1])*6+Math.sin(a*13+h[2])*4+Math.sin(a*23+h[3])*3;x.lineTo(192+Math.cos(a)*rr,192+Math.sin(a)*rr)}x.fill();x.globalCompositeOperation="destination-out";for(let i=0;i<620;i++){const a=R()*TAU,d=Math.sqrt(R())*180,s=(2+R()*R()*17)*(1.25-d/230);if(s<1)continue;x.globalAlpha=.75+R()*.25;x.beginPath();x.ellipse(192+Math.cos(a)*d,192+Math.sin(a)*d,s,s*(.65+R()*.35),R()*3,0,TAU);x.fill()}}));
  const FB=Array.from({length:low?20:40},(_,i)=>({s:(i+R())/(low?20:40),n:(R()-.35)*8,r:6+R()*7,w:R()*TAU,v:R()<.5?1:-1}));
  // tek dalga: sc ölçek, t0 gecikme, x0-x1 yol, al saydamlık
  const tr=(t,x0,x1)=>x0+(x1-x0)*(t<IM?.9*Math.pow(t/IM,.86):.9+.1*E(Math.min(1,(t-IM)/.7)));
  const wave=(sc,t0,x0,x1,dy,al)=>{const t=T-t0;if(t<=0)return;const a=al*SS(Math.min(1,t/.22))*(1-SS(Math.max(0,Math.min(1,(t-1.25)/.5))));if(a<=0)return;const o=shp(KO,t),n=shp(KI,t),top=Math.min(...o.map(p=>p[1]))-2;
   g.save();g.translate(AX+tr(t,x0,x1),AY+dy);g.scale(sc,sc);g.globalAlpha=a;g.globalCompositeOperation="source-over";g.lineCap=g.lineJoin="round";
   const pa=()=>{g.beginPath();o.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));for(let i=N;i>=0;i--)g.lineTo(n[i][0],n[i][1]);g.closePath()};
   let gr=g.createLinearGradient(0,top,0,2);gr.addColorStop(0,"rgba(150,240,250,.96)");gr.addColorStop(.2,"rgba(58,190,226,.97)");gr.addColorStop(.52,"rgba(14,118,186,.97)");gr.addColorStop(.84,"rgba(8,72,136,.9)");gr.addColorStop(1,"rgba(8,60,120,0)");pa();g.fillStyle=gr;g.fill();
   g.save();pa();g.clip();
   const fd=(c,m)=>{const q2=g.createLinearGradient(0,top,0,0);q2.addColorStop(0,`rgba(${c},${m})`);q2.addColorStop(.75,`rgba(${c},${m*.7})`);q2.addColorStop(1,`rgba(${c},0)`);return q2},ln=(u,f)=>{g.beginPath();for(let i=0;i<=N;i++){const x=o[i][0]+(n[i][0]-o[i][0])*u,y=o[i][1]+(n[i][1]-o[i][1])*u;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()};
   // iç yüzün gölgesi, tepeden geçen ışık, yukarı akan su çizgileri
   g.strokeStyle=fd("4,42,96",.34);g.lineWidth=30;ln(1);g.strokeStyle=fd("4,42,96",.4);g.lineWidth=13;ln(1);
   g.strokeStyle=fd("190,250,255",.34);g.lineWidth=16;ln(0);
   const L=low?5:9;for(let k=1;k<=L;k++){const u=k/(L+1);g.setLineDash([26+k*5,15+(k*7)%13]);g.lineDashOffset=-(t*(330-u*90)+k*37);g.strokeStyle=fd(k%2?"214,250,255":"120,222,246",.66-.3*u);g.lineWidth=2.5-1.3*u;ln(u)}g.setLineDash([]);g.restore();
   // tepe köpüğü: kıvrılma başladıkça çoğalır, uca doğru büyür
   const ff=SS(Math.max(0,Math.min(1,(t-.3)/.34)));if(ff>0){g.strokeStyle="rgba(255,255,255,.92)";g.lineWidth=2.6;g.beginPath();for(let i=Math.round(N*.55);i<=N;i++)i==Math.round(N*.55)?g.moveTo(o[i][0],o[i][1]):g.lineTo(o[i][0],o[i][1]);g.globalAlpha=a*ff;g.stroke();
    for(const f of FB){const s=.5+.5*Math.pow(f.s,.62),v=s*N,i=Math.min(N-1,v|0),w=v-i,x=o[i][0]+(o[i+1][0]-o[i][0])*w,y=o[i][1]+(o[i+1][1]-o[i][1])*w,z=f.r*(.4+.72*Math.pow((s-.5)*2,1.2))*ff*(t>IM?1+E(Math.min(1,(t-IM)/.4))*.9:1),q2=Math.sin(t*9*f.v+f.w)*2;g.globalAlpha=a*ff*(.55+.45*s);g.drawImage(fo,x-z*1.4+q2-3*(1-s),y-z*1.4-f.n*.5,z*2.8,z*2.8)}}
   g.restore()};
  lay.push(()=>{const f=E(cl(0,.6))*(1-SS(cl(1.7,2.4))),w=E(cl(IM,IM+.75)),bk=SS(cl(1.6,2.4));g.globalCompositeOperation="source-over";
   // yerdeki su: vuruşla genişler, sonra çekilir
   g.save();g.translate(AX+(T<IM?tr(T,-232,-84)+34:-50)*(1-w),AY+10+6*w);g.scale(.94+.2*w-.12*bk,.17+.24*w-.04*bk);const gr=g.createRadialGradient(0,0,0,0,0,165);gr.addColorStop(0,"rgba(96,210,238,"+.82*f+")");gr.addColorStop(.62,"rgba(26,128,196,"+.66*f+")");gr.addColorStop(.9,"rgba(12,86,156,"+.3*f+")");gr.addColorStop(1,"rgba(10,70,140,0)");g.fillStyle=gr;g.beginPath();g.arc(0,0,165,0,TAU);g.fill();g.restore();
   wave(.66,.02,-150,-62,-6,.72);
   if(w>0){const z=52+112*w-16*bk;g.save();g.translate(AX+6,AY+18);g.scale(1,.38);g.rotate(.25+.18*w);g.globalAlpha=.9*Math.min(1,w*3)*(1-SS(cl(1.45,2.3)));g.drawImage(la,-z,-z,z*2,z*2);g.restore()}
   wave(.98,0,-232,-84,8,1);
   // tuvalin kenarında kesik görünmesin
   g.globalAlpha=1;g.globalCompositeOperation="destination-in";const m=g.createLinearGradient(0,0,W,0);m.addColorStop(0,"rgba(0,0,0,0)");m.addColorStop(.17,"#000");m.addColorStop(.88,"#000");m.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=m;g.fillRect(0,0,W,H);g.globalCompositeOperation="source-over"});
  // tepeden savrulan serpinti dalganın ucunu izler
  for(let i=0,n=low?16:46;i<n;i++){const d=.4+R()*.5,o=shp(KO,d),j=N-(R()*N*.4|0),p=o[j];add({k:"dr",x:tr(d,-232,-84)+p[0]*.98,y:8+p[1]*.98,vx:-20+R()*120,vy:-(20+R()*120),gv:420,life:.35+R()*.4,s:.6+R()*R()*1.6,d})}
  // vuruş: su sütunu, köpük kümeleri, buğu
  ev.push({t:IM,fn:()=>{flashC="190,240,255";flashT=.1;flashS=T;const X=34;
   for(let i=0,n=low?5:12;i<n;i++)add({k:"du",x:X+(R()-.5)*120,y:-R()*20,vx:(R()-.5)*110,vy:-24-R()*46,life:.9+R()*.5,s:34+R()*30,al:.46,col:"222,246,255",d:T+R()*.12});
   for(let i=0,n=low?10:26;i<n;i++){const u=(R()-.5)*2,v=150+R()*210;const vy=-v*(1-.45*Math.abs(u));add({k:"fo",sprite:fo,x:X+u*26,y:2,vx:u*140+12,vy,gv:640,life:-vy/320*(.92+R()*.14),s:9+R()*15,rot:R()*TAU,vr:(R()-.5)*4,d:T+R()*.07})}
   for(let i=0,n=low?30:96;i<n;i++){const u=(R()+R()-1)*1.25,v=190+R()*330;add({k:"dr",x:X+u*34,y:2-R()*10,vx:Math.sin(u)*v+24,vy:-Math.cos(u)*v,gv:760,life:Math.max(.22,Math.cos(u)*v/380*(.85+R()*.25)),s:.7+R()*R()*2.6,d:T+R()*.13})}}});
  // köpük yerde sönerken son serpinti
  ev.push({t:1.22,fn:()=>{for(let i=0,n=low?6:18;i<n;i++){const a=R()*TAU,r=60+R()*80;add({k:"dr",x:Math.cos(a)*r,y:16+Math.sin(a)*r*.36,vx:Math.cos(a)*60,vy:-(50+R()*90),gv:520,life:.3+R()*.3,s:.8+R()*1.3,d:T+R()*.25})}}})}
 else if(id=="fx_pence"){dur=2.1;flashT=0;const cl=(a,b)=>Math.max(0,Math.min(1,(T-a)/(b-a))),E=u=>1-Math.pow(1-u,3);
  // bir pençe izi: uçları sivri, ortası geniş kavis
  const claw=(x0,y0,x1,y1,bn,w,h,tl,al)=>{if(h<=tl||al<=0)return;const N=16,A=[],B=[],mx=(x0+x1)/2-(y1-y0)*bn,my=(y0+y1)/2+(x1-x0)*bn;for(let i=0;i<=N;i++){const u=tl+(h-tl)*i/N,v=1-u,x=v*v*x0+2*v*u*mx+u*u*x1,y=v*v*y0+2*v*u*my+u*u*y1,dx=2*v*(mx-x0)+2*u*(x1-mx),dy=2*v*(my-y0)+2*u*(y1-my),l=Math.hypot(dx,dy)||1,ww=w*Math.pow(Math.sin(Math.PI*Math.min(1,i/N*.93+.03)),.8);A.push([x-dy/l*ww,y+dx/l*ww]);B.unshift([x+dy/l*ww*.35,y-dx/l*ww*.35])}
   const pt=k=>{g.beginPath();A.concat(B).forEach(p=>g.lineTo(p[0],p[1]));g.closePath();if(k)g.stroke();g.fill()};g.lineJoin="round";g.globalCompositeOperation="lighter";g.globalAlpha=al*.5;g.strokeStyle="#7a2cff";g.fillStyle="#7a2cff";g.lineWidth=16;pt(1);g.globalAlpha=al;g.globalCompositeOperation="source-over";g.strokeStyle="#b98aff";g.lineWidth=4;g.fillStyle="#f6edff";pt(1)};
  const swp=(t0,m)=>{for(let i=0;i<4;i++){const t=t0+i*.025,h=E(cl(t,t+.17)),tl=E(cl(t+.34,t+.72)),al=1-cl(t+.42,t+.78),o=(i-1.5)*34,L=[1,1.16,1.1,.86][i];claw(AX+m*(92*L+o*.62),AY-30-118*L+Math.abs(o)*.2,AX+m*(-86*L+o*.62),AY-30+98*L-Math.abs(o)*.2,-.16*m,[7,9,9,7][i],h,tl,al)}};
  lay.push(()=>{const f=E(cl(0,.3))*(1-cl(1.25,1.95));g.globalCompositeOperation="source-over";g.save();g.translate(AX,AY-34);for(let i=0;i<9;i++){const a=i/9*TAU+T*.7,r=i?46:0,gr=g.createRadialGradient(0,0,0,0,0,92);gr.addColorStop(0,"rgba(22,8,48,"+.62*f+")");gr.addColorStop(.55,"rgba(58,22,120,"+.26*f+")");gr.addColorStop(1,"rgba(60,20,130,0)");g.save();g.translate(Math.cos(a)*r*(.5+f*.7),Math.sin(a)*r*.75);g.fillStyle=gr;g.beginPath();g.arc(0,0,92,0,TAU);g.fill();g.restore()}
   // karanlıkta açılan gözler
   const op=E(cl(.1,.26))*(1-cl(.5,.6));if(op>.02)for(const s of[-1,1]){g.save();g.translate(s*27,-16);g.scale(s,1);g.rotate(.2);g.scale(1,op);const e=()=>{g.beginPath();g.moveTo(-17,5);g.quadraticCurveTo(-4,-13,19,-9);g.quadraticCurveTo(8,10,-17,5);g.closePath()};g.globalCompositeOperation="lighter";g.lineJoin="round";g.strokeStyle="rgba(150,255,60,.32)";g.lineWidth=15;e();g.stroke();g.globalCompositeOperation="source-over";g.fillStyle="#c8ff4a";e();g.fill();g.fillStyle="#14081f";g.beginPath();g.ellipse(1,-2.5,2.6,8,0,0,TAU);g.fill();g.restore()}g.restore();swp(.56,1);swp(.82,-1)});
  for(const[t0,m]of[[.66,1],[.92,-1]])ev.push({t:t0,fn:()=>{flashC="170,110,255";flashT=.1;flashS=T;ring(m>0?95:150,.7,"170,110,255",3,T);for(let i=0,n=low?10:28;i<n;i++){const a=R()*TAU,v=90+R()*260;add({k:"rk",x:(R()-.5)*60,y:-30,vx:Math.cos(a)*v,vy:Math.sin(a)*v,gv:180,life:.5+R()*.5,s:2.5+R()*5,rot:R()*TAU,vr:(R()-.5)*16,d:T,col:["#c9a4ff","#7a35d8","#2f1760"][R()*3|0],sh:[1.5,.35,1,.35]})}}});
  for(let i=0,n=20*q|0;i<n;i++)add({k:"tw",x:(R()-.5)*180,y:-30+(R()-.5)*130,vx:0,vy:-14,life:.7+R()*.6,s:3+R()*4,d:.7+R()*.6,ph:R()*TAU})}
 else if(id=="fx_kum"){dur=2.5;flashT=0;const E=u=>1-Math.pow(1-Math.max(0,Math.min(1,u)),3),TH=250,rad=h=>15+Math.pow(h,1.35)*92,sway=h=>Math.sin(T*3.4+h*3.2)*15*h,up=()=>E(T/.65),en=()=>1-E((T-1.65)/.75);
  const gr=(n,f)=>{const a=[];for(let i=0;i<n;i++)a.push(f(i));return a},D=gr(low?90:230,()=>({h:Math.pow(R(),.8),a:R()*TAU,w:5.5+R()*4.5,s:.8+R()*1.9,o:.8+R()*.42,c:["#fff0c2","#e8b352","#b9782a"][R()*3|0]}));
  const half=fr=>{const u=up(),o=en(),sp=1+(1-o)*.8,N=30;for(let i=0;i<N;i++){const h=i/(N-1);if(h>u)break;const r=rad(h)*sp,x=AX+sway(h),y=AY+14-h*TH;g.globalAlpha=o*(.42-.14*h)*Math.min(1,(u-h)*8+.15);g.lineWidth=11;g.strokeStyle=["#c98a34","#e6b45c","#a8681f"][i%3];g.beginPath();const a0=T*(8.5-h*3)+i*1.9;g.ellipse(x,y,r,r*.24,0,fr?0:Math.PI,fr?Math.PI:TAU);g.stroke();g.globalAlpha*=1.3;g.lineWidth=2.2;g.strokeStyle="#fff1c9";for(let k=0;k<2;k++){const b=((a0+k*2.6)%TAU+TAU)%TAU;if(b<Math.PI==!!fr){g.beginPath();g.ellipse(x,y,r*.98,r*.235,0,b,Math.min(b+.9,fr?Math.PI:TAU));g.stroke()}}}
   for(const p of D){if(p.h>u)continue;const a=(p.a+T*p.w)%TAU;if(a<Math.PI!=!!fr)continue;const r=rad(p.h)*p.o*sp;g.globalAlpha=o*(fr?.95:.5);g.fillStyle=p.c;g.beginPath();g.arc(AX+sway(p.h)+Math.cos(a)*r,AY+14-p.h*TH+Math.sin(a)*r*.24,p.s,0,TAU);g.fill()}};
  lay.push(()=>{g.globalCompositeOperation="source-over";const f=up()*en(),k=g.createRadialGradient(0,0,0,0,0,140);k.addColorStop(0,"rgba(214,152,64,"+.6*f+")");k.addColorStop(1,"rgba(214,152,64,0)");g.save();g.translate(AX,AY+18);g.scale(1,.32);g.fillStyle=k;g.beginPath();g.arc(0,0,140,0,TAU);g.fill();g.restore();half(0);half(1)});
  for(let i=0,n=low?8:22;i<n;i++){const s=R()<.5?-1:1;add({k:"du",x:s*R()*40,y:12+R()*12,vx:s*(40+R()*90),vy:-8-R()*22,life:.8+R()*.6,s:26+R()*24,al:.5,col:"222,172,92",d:R()*1.3})}
  ev.push({t:1.75,fn:()=>{ring(150,.8,"255,214,130",3,T);for(let i=0,n=low?16:46;i<n;i++){const h=R(),a=R()*TAU,v=60+R()*170;add({k:"sn",x:Math.cos(a)*rad(h)*.8,y:14-h*TH,vx:Math.cos(a)*v,vy:Math.sin(a)*40-20,gv:210,life:.5+R()*.5,s:1+R()*2.2,d:T+R()*.2,col:["#fff0c2","#e8b352","#b9782a"][R()*3|0]})}}})}
 else if(id=="fx_sarsinti"){dur=2.3;flashT=0;const E=u=>1-Math.pow(1-Math.max(0,Math.min(1,u)),3),HT=.3;
  const hm=document.createElement("canvas");hm.width=260;hm.height=440;{const x=hm.getContext("2d");x.scale(2,2);let gr=x.createLinearGradient(58,0,72,0);gr.addColorStop(0,"#3a1f0e");gr.addColorStop(.5,"#8a552c");gr.addColorStop(1,"#3a1f0e");x.fillStyle=gr;x.strokeStyle="#20100a";x.lineWidth=1.4;x.fillRect(58,10,14,140);x.strokeRect(58,10,14,140);x.strokeStyle="#d9a520";x.lineWidth=2;for(let y=22;y<92;y+=11){x.beginPath();x.moveTo(58,y);x.lineTo(72,y+7);x.stroke()}
   gr=x.createLinearGradient(54,2,76,18);gr.addColorStop(0,"#fff1a8");gr.addColorStop(1,"#a86a00");x.fillStyle=gr;x.strokeStyle="#4a2a04";x.lineWidth=1.2;x.beginPath();x.arc(65,11,9,0,TAU);x.fill();x.stroke();
   gr=x.createLinearGradient(0,140,0,214);gr.addColorStop(0,"#e6edf5");gr.addColorStop(.35,"#8f9db0");gr.addColorStop(1,"#38424f");x.fillStyle=gr;x.strokeStyle="#151b22";x.lineWidth=2;x.beginPath();x.moveTo(20,142);x.lineTo(110,142);x.lineTo(122,156);x.lineTo(122,200);x.lineTo(110,214);x.lineTo(20,214);x.lineTo(8,200);x.lineTo(8,156);x.closePath();x.fill();x.stroke();
   x.strokeStyle="rgba(255,255,255,.55)";x.lineWidth=2;x.beginPath();x.moveTo(20,146);x.lineTo(109,146);x.stroke();x.fillStyle="#5a1410";x.strokeStyle="#ffc95a";x.lineWidth=2.2;x.beginPath();x.moveTo(65,154);x.lineTo(86,178);x.lineTo(65,202);x.lineTo(44,178);x.closePath();x.fill();x.stroke();x.fillStyle="#ff5a2a";x.beginPath();x.moveTo(65,164);x.lineTo(77,178);x.lineTo(65,192);x.lineTo(53,178);x.fill();x.fillStyle="#1b222b";for(const[a,b]of[[20,152],[110,152],[20,204],[110,204]]){x.beginPath();x.arc(a,b,3,0,TAU);x.fill()}}
  const CR=[];for(let i=0;i<9;i++){let a=i/9*TAU+(R()-.5)*.4,x=0,y=0;const L=[[0,0]],n=5+(R()*3|0);for(let k=0;k<n;k++){a+=(R()-.5)*.95;const d=15+R()*17;x+=Math.cos(a)*d;y+=Math.sin(a)*d*.46;L.push([x,y])}CR.push(L);if(i%2){const m=L[2],b=a+.9;CR.push([m,[m[0]+Math.cos(b)*20,m[1]+Math.sin(b)*10],[m[0]+Math.cos(b+.4)*38,m[1]+Math.sin(b+.4)*18]])}}
  const crk=(u,w,c)=>{g.strokeStyle=c;for(const L of CR){const n=(L.length-1)*u;for(let i=0;i<n;i++){const k=Math.min(1,n-i),a=L[i],b=L[i+1];g.lineWidth=w*(1-i/L.length*.75);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k);g.stroke()}}};
  lay.push(()=>{const t=T-HT;if(t>0){const u=E(t/.35),al=1-E((T-1.55)/.7),pu=.75+.25*Math.sin(T*22);g.save();g.translate(AX,AY+16);g.lineCap="round";g.lineJoin="round";g.globalCompositeOperation="source-over";g.globalAlpha=al;crk(u,13,"rgba(16,8,6,.85)");g.globalCompositeOperation="lighter";g.globalAlpha=al*pu;crk(u,9,"rgba(255,80,20,.55)");crk(u,4,"rgba(255,170,60,.95)");crk(u,1.6,"rgba(255,245,200,1)");g.restore()}
   const k=Math.min(1,T/HT),y=-330*(1-k*k*k),sh=t>0&&t<.35?Math.sin(t*90)*5*(1-t/.35):0,a=1-E((T-1.05)/.45);if(a>0){g.globalCompositeOperation="source-over";if(t<0)for(let i=1;i<4;i++){g.globalAlpha=.16;g.drawImage(hm,AX-65,AY-196+y-i*26,130,220)}g.globalAlpha=a;g.drawImage(hm,AX-65+sh,AY-196+y-(1-a)*26,130,220)}});
  ev.push({t:HT,fn:()=>{flashC="255,190,120";flashT=.16;flashS=T;ring(110,.55,"255,200,140",6,T);ring(180,.85,"255,120,50",3,T+.06);for(let i=0,n=low?12:34;i<n;i++){const a=-Math.PI/2+(R()-.5)*2,v=170+R()*330;add({k:"rk",sim:1,x:(R()-.5)*80,y:8,vx:Math.cos(a)*v,vy:Math.sin(a)*v,gv:900,fl:20+R()*26,life:1+R()*.7,s:3+R()*8,rot:R()*TAU,vr:(R()-.5)*12,d:T+R()*.04,col:["#6b5a50","#8d7a6c","#463a34"][R()*3|0],sh:gr6()})}for(let i=0,n=low?8:20;i<n;i++){const s=i%2?-1:1;add({k:"du",x:s*R()*60,y:10+R()*12,vx:s*(60+R()*130),vy:-12-R()*46,life:.8+R()*.6,s:30+R()*26,al:.6,col:"150,128,112",d:T+R()*.12})}for(let i=0,n=low?10:30;i<n;i++)add({k:"e",x:(R()-.5)*170,y:10+(R()-.5)*50,vx:(R()-.5)*30,vy:-50-R()*110,life:.7+R()*.8,s:1+R()*1.7,d:T+R()*.6,sw:R()*TAU})}});
  const gr6=()=>[.7+R()*.4,.7+R()*.4,.6+R()*.4,.8+R()*.3,.6+R()*.4,.8+R()*.3]}
 else{flashC="255,255,255";flashT=.1;ring(60,.55,"255,255,255",3);
  for(let w=0;w<2;w++)for(let i=0,n=44*q|0;i<n;i++){const a=-Math.PI/2+(R()-.5)*2.1,v=170+R()*330;add({k:R()<.28?"r":"c",x:(R()-.5)*14,y:0,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:1.2+R()*.7,s:5+R()*5,col:pal[R()*pal.length|0],rot:R()*TAU,vr:(R()-.5)*14,ph:R()*TAU,d:w*.16+R()*.04})}}
 const fire=(p,f)=>{const a=Math.pow(1-f,1.3)*.85,r=p.s*(1-f*.72);if(r<.3)return;const h=52-50*f,l=72-26*f,gr=g.createRadialGradient(0,0,0,0,0,r);gr.addColorStop(0,`hsla(${h},100%,${l+14}%,${a})`);gr.addColorStop(.5,`hsla(${h-8},100%,${l}%,${a*.6})`);gr.addColorStop(1,`hsla(${h-14},100%,${l-14}%,0)`);g.fillStyle=gr;g.beginPath();g.arc(0,0,r,0,TAU);g.fill()};
 const frame=now=>{const dt=Math.min(.05,(now-last)/1e3);last=now;T+=dt;g.clearRect(0,0,W,H);g.globalCompositeOperation="lighter";
  if(flashT>0&&T-flashS<flashT*2){const f=Math.max(0,1-(T-flashS)/(flashT*2)),gr=g.createRadialGradient(AX,AY,0,AX,AY,150);gr.addColorStop(0,`rgba(${flashC},${.9*f})`);gr.addColorStop(1,`rgba(${flashC},0)`);g.fillStyle=gr;g.fillRect(0,0,W,H)}
  for(const r of rings){const t=(T-r.d)/r.life;if(t<0||t>1)continue;const e=1-Math.pow(1-t,3);g.strokeStyle=`rgba(${r.col},${(1-t)*.9})`;g.lineWidth=r.w*(1-t*.6);g.beginPath();g.ellipse(AX,AY,r.r1*e,r.r1*e*.42,0,0,TAU);g.stroke()}
  for(const b of bolts){const t=T-b.t0;if(t<0||t>b.life)continue;const fl=(Math.sin(t*90)>-.35?1:.35)*(1-t/b.life);const dr=pts=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.stroke()};g.lineJoin="round";g.lineCap="round";
   const all=[b.p].concat(b.br);[[16,"rgba(70,150,255,"+.16*fl+")"],[7,"rgba(130,200,255,"+.5*fl+")"],[2.6,"rgba(255,255,255,"+fl+")"]].forEach(([w,c])=>{g.lineWidth=w;g.strokeStyle=c;all.forEach((pts,i)=>{if(i)g.lineWidth=w*.55;dr(pts)})})}
  for(const e of ev)if(!e.done&&T>=e.t){e.done=1;e.fn()}
  g.save();for(const f of lay){g.save();f();g.restore()}g.restore();g.globalCompositeOperation="lighter";
  for(const s of slashes){const t=(T-s.t0)/.28;if(t<0||t>1.6)continue;const hd=Math.min(1,1-Math.pow(1-Math.min(1,t),3)),tl=Math.max(0,(t-.35)/.65),X=(u,i)=>AX+s.a[0]+(s.b[0]-s.a[0])*u,Y=u=>AY+s.a[1]+(s.b[1]-s.a[1])*u,al=t>1?Math.max(0,1-(t-1)/.6):1;if(tl>=1)continue;g.lineCap="round";
   [[16,"rgba(255,170,80,"+.22*al+")"],[7,"rgba(255,230,180,"+.6*al+")"],[3,"rgba(255,255,255,"+al+")"]].forEach(([w,c])=>{g.lineWidth=w;g.strokeStyle=c;g.beginPath();g.moveTo(X(tl),Y(tl));g.lineTo(X(hd),Y(hd));g.stroke()})}
  g.save();g.translate(AX,AY);let alive=T<dur;
  for(const p of P){const t=T-p.d;if(t<0){alive=true;continue}if(t>p.life)continue;alive=true;const f=t/p.life,px=p.sim?(p.vy+=p.gv*dt,p.x+=p.vx*dt,p.y+=p.vy*dt,p.y>p.fl&&p.vy>0&&(p.y=p.fl,p.vy*=-.4,p.vx*=.7),p.x):p.x+(p.vx||0)*t+(p.k=="f"||p.k=="e"?Math.sin(t*9+p.sw)*(p.k=="f"?6:10)*f:0),py=p.sim?p.y:p.y+(p.vy||0)*t+(p.gv?p.gv*t*t/2:0);
   g.save();g.translate(px,py);
   if(p.k=="f")fire(p,f);
   else if(p.k=="e"){g.globalAlpha=(1-f)*(.6+.4*Math.sin(t*40+p.sw));g.fillStyle="#ffcf70";g.beginPath();g.arc(0,0,p.s,0,TAU);g.fill()}
   else if(p.k=="s"){g.rotate(p.rot+p.vr*t);const sc=(1-f*.5)*(1+.18*Math.sin(t*20)),a=1-Math.pow(f,2.2);g.globalAlpha=a;const gr=g.createRadialGradient(0,0,0,0,0,p.s*sc*1.9);gr.addColorStop(0,"rgba(255,240,170,.55)");gr.addColorStop(1,"rgba(255,200,60,0)");g.fillStyle=gr;g.beginPath();g.arc(0,0,p.s*sc*1.9,0,TAU);g.fill();star([0,0],p.s*sc,0,5);g.fillStyle="#ffd54a";g.fill();star([0,0],p.s*sc*.55,0,5);g.fillStyle="#fff7c7";g.fill()}
   else if(p.k=="t"){g.globalAlpha=1-f;g.fillStyle="#fff1a6";g.beginPath();g.arc(0,0,p.s*(1-f*.5),0,TAU);g.fill()}
   else if(p.k=="fl"){const a=1-f;g.globalAlpha=a;const gr=g.createRadialGradient(0,0,0,0,0,p.s);gr.addColorStop(0,"rgba(255,255,230,1)");gr.addColorStop(1,"rgba(255,220,100,0)");g.fillStyle=gr;g.beginPath();g.arc(0,0,p.s,0,TAU);g.fill();g.rotate(f);g.strokeStyle="rgba(255,250,210,.9)";g.lineWidth=2;for(let i=0;i<4;i++){g.rotate(Math.PI/2);g.beginPath();g.moveTo(0,0);g.lineTo(0,-p.s*1.7*(1-f*.4));g.stroke()}}
   else if(p.k=="sp"){const vx=p.vx,vy=p.vy+p.gv*t,l=Math.hypot(vx,vy)||1;g.globalAlpha=1-f;g.strokeStyle=p.fire?"#ffd9a0":"#bfe5ff";g.lineWidth=p.s;g.beginPath();g.moveTo(0,0);g.lineTo(-vx/l*9,-vy/l*9);g.stroke()}
   else if(p.k=="g"){g.globalCompositeOperation="source-over";g.globalAlpha=f>.85?(1-f)*6.6:1;g.rotate(Math.sin(t*3+p.rot)*.5);const cs=Math.cos(t*p.sp+p.ph),w=p.s*Math.max(.12,Math.abs(cs)),gr=g.createLinearGradient(-w,-p.s,w,p.s);gr.addColorStop(0,"#fff2a8");gr.addColorStop(.5,"#ffc933");gr.addColorStop(1,"#b8780a");g.fillStyle=gr;g.strokeStyle="#8a5a05";g.lineWidth=1;g.beginPath();g.ellipse(0,0,w,p.s,0,0,TAU);g.fill();g.stroke();g.strokeStyle="rgba(255,250,200,.8)";g.beginPath();g.ellipse(0,0,w*.62,p.s*.62,0,0,TAU);g.stroke();if(Math.abs(cs)>.55){g.fillStyle="rgba(138,90,5,.8)";g.fillRect(-w*.1,-p.s*.35,Math.max(1,w*.2),p.s*.7)}}
   else if(p.k=="gc"){g.globalCompositeOperation="source-over";g.globalAlpha=f>.8?(1-f)*5:1;g.rotate(p.tl);const ac=Math.abs(Math.cos(t*p.sp+p.ph)),S=p.s*2;if(ac<.2){g.fillStyle="#a86a00";g.fillRect(-S/2,-S*.08,S,S*.16);g.fillStyle="#ffd84a";g.fillRect(-S/2,-S*.08,S,S*.06)}else{g.scale(1,ac);g.drawImage(p.sprite,-S/2,-S/2,S,S)}}
   else if(p.k=="tw"){const a=Math.abs(Math.sin(t*10+p.ph))*(1-f);g.globalAlpha=a;g.rotate(.4);g.fillStyle="#fff3b0";g.beginPath();for(let i=0;i<8;i++){const rr=i%2?p.s*.25:p.s;g.lineTo(Math.cos(i*Math.PI/4)*rr,Math.sin(i*Math.PI/4)*rr)}g.closePath();g.fill()}
   else if(p.k=="ic"){g.globalCompositeOperation="source-over";g.globalAlpha=f>.75?(1-f)*4:1;g.rotate(p.rot+p.vr*t);const s=p.s,gr=g.createLinearGradient(-s*.4,-s,s*.4,s*.6);gr.addColorStop(0,"rgba(235,250,255,.95)");gr.addColorStop(.5,"rgba(150,215,255,.9)");gr.addColorStop(1,"rgba(90,170,235,.85)");g.fillStyle=gr;g.strokeStyle="rgba(255,255,255,.95)";g.lineWidth=1.2;g.beginPath();g.moveTo(0,-s);g.lineTo(s*.38,0);g.lineTo(0,s*.62);g.lineTo(-s*.38,0);g.closePath();g.fill();g.stroke();g.strokeStyle="rgba(255,255,255,.7)";g.beginPath();g.moveTo(0,-s);g.lineTo(0,s*.62);g.stroke()}
   else if(p.k=="du"){g.globalCompositeOperation="source-over";g.globalAlpha=Math.sin(Math.min(1,f*1.15+.12)*Math.PI)*(p.al||.5);const r=p.s*(.5+f*.9),gr=g.createRadialGradient(0,0,0,0,0,r);gr.addColorStop(0,"rgba("+p.col+",.9)");gr.addColorStop(1,"rgba("+p.col+",0)");g.fillStyle=gr;g.beginPath();g.arc(0,0,r,0,TAU);g.fill()}
   else if(p.k=="rk"){g.globalCompositeOperation="source-over";g.globalAlpha=f>.8?(1-f)*5:1;g.rotate(p.rot+p.vr*t);g.fillStyle=p.col;g.strokeStyle="rgba(20,12,10,.8)";g.lineWidth=1;g.beginPath();p.sh.forEach((v,i)=>g.lineTo(Math.cos(i/p.sh.length*TAU)*p.s*v,Math.sin(i/p.sh.length*TAU)*p.s*v));g.closePath();g.fill();g.stroke();g.fillStyle="rgba(255,255,255,.22)";g.beginPath();g.moveTo(-p.s*.6,-p.s*.1);g.lineTo(0,-p.s*.7);g.lineTo(p.s*.25,-p.s*.1);g.fill()}
   else if(p.k=="dr"){const vx=p.vx||0,vy=(p.vy||0)+(p.gv||0)*t,l=Math.hypot(vx,vy)||1,m=Math.min(3.2,1+l/190);g.globalCompositeOperation="source-over";g.globalAlpha=f>.6?(1-f)*2.5:1;g.rotate(Math.atan2(vy,vx));g.fillStyle="#8fdcf4";g.beginPath();g.ellipse(-p.s*(m-1)*.5,0,p.s*m,p.s,0,0,TAU);g.fill();g.fillStyle="#fff";g.beginPath();g.ellipse(p.s*.15,-p.s*.12,p.s*m*.55,p.s*.62,0,0,TAU);g.fill()}
   else if(p.k=="fo"){const z=p.s*(.7+f*1.1);g.globalCompositeOperation="source-over";g.globalAlpha=Math.min(1,t*14)*(1-f*f);g.rotate(p.rot+p.vr*t);g.drawImage(p.sprite,-z,-z,z*2,z*2)}
   else if(p.k=="sn"){g.globalCompositeOperation="source-over";g.globalAlpha=(1-f)*.9;g.fillStyle=p.col||"#eaf8ff";g.beginPath();g.arc(0,0,p.s,0,TAU);g.fill()}
   else if(p.k=="c"||p.k=="r"){g.globalCompositeOperation="source-over";g.globalAlpha=f>.8?(1-f)*5:1;g.rotate(p.rot+p.vr*t);g.scale(1,Math.cos(t*9+p.ph));g.fillStyle=p.col;if(p.k=="c")g.fillRect(-p.s/2,-p.s*.3,p.s,p.s*.6);else{g.fillRect(-1.6,-p.s*1.6,3.2,p.s*3.2)}}
   g.restore()}
  g.restore();g.globalCompositeOperation="source-over";
  if(alive&&T<dur+.3)requestAnimationFrame(frame);else cv.remove()};
 /* confetti ve kıvılcım için hız sönümü ve yerçekimi: pozisyon analitik hesaplanır */
 P.forEach(p=>{if(p.k=="c"||p.k=="r"){p.gv=420;p.vx*=.55;p.vy*=.55}});
 if(id=="fx_simsek"){const f=document.createElement("div");f.className="cfxs";document.body.appendChild(f);window.setTimeout(()=>f.remove(),400)}
 requestAnimationFrame(t=>{last=t;frame(t)});window.setTimeout(()=>{try{cv.remove()}catch(e){__ce(e)}},3200)}
window.fxPlay=fxPlay;
function fxTake(k,po,pw){if(pw!="war"||po==null||po<0||typeof RG=="undefined"||!RG[k])return;const o=RG[k].o;if(o<0||o===po)return;fetihAn(k);if(o===0)macFet();else if(po===0)MAC.y++;window.setTimeout(()=>{try{rkFetih(o,po)}catch(e){__ce(e)}},700);const kl=o,g=GID,t0=Date.now(),oyna=id=>{if(!id||!FXS[id]||g!==GID||!RG[k]||RG[k].o!==o)return;const p=scr(k);fxPlay(id,p[0],p[1])};
 if(kl===0)oyna(WAL&&WAL.eq&&WAL.eq.fx);else if(kl>0&&!BOT[kl]){const u=typeof seatUid=="function"?seatUid(kl):null,l=u&&LOOK[u];/* efekt herkeste görünür: bilgi henüz yoksa istenir, 2,5 sn içinde gelirse yine oynar */if(l&&!l.e)oyna(l.x);else if(u)looksLoad([u]).then(()=>{const y=LOOK[u];if(y&&Date.now()-t0<2500)oyna(y.x)}).catch(e=>__ce(e))}}
{const _t=take;take=function(k){const po=RG[k]?RG[k].o:-1,pw=ph;const r=_t.apply(this,arguments);try{fxTake(k,po,pw)}catch(e){__ce(e)}return r}}
async function walEquip(slot,id){const sb=SBX();const v=/_(klasik|yok)$/.test(id)?"":id;if(sb&&sb.setEquipped)await sb.setEquipped(slot,v);WAL.eq=Object.assign({},WAL.eq);if(v)WAL.eq[slot]=v;else delete WAL.eq[slot];walSave()}

window.shopAsk=shopAsk;window.shopScreen=shopScreen;window.shopSess=async()=>{try{const B=SBX();return !!(B&&await B.session())}catch(e){return false}};window.toast=toast;window.SHOP=SHOP;
// profil ekranında sunucudan gelen bilgiler cihazda tutulur; ekran yüklenirken kaymasın
const pfGet=u=>{try{return JSON.parse(localStorage.getItem("fa_pf_"+u)||"null")||{}}catch(e){return{}}},pfSet=(u,o)=>{try{localStorage.setItem("fa_pf_"+u,JSON.stringify(Object.assign(pfGet(u),o)))}catch(e){__ce(e)}};
// set kartlı profil panelinde lig satırı ikiye bölünür: üstte lig, altta kupa ve sıra
const pcT=(l,u)=>l&&ktOf(u)?l.replace(" · ","\n"):l;
const pfLine=c=>tierName(c.tier)+" Lig · "+c.cups+" kupa"+(c.rank?" · Sıra #"+c.rank:"");
// Kariyer'de alınmayı bekleyen ödül sayısı (kullanıcı isteği): Profil'deki Kariyerim düğmesi ile ana menüdeki profil aynı sayıyı gösterir.
// Sayı fa_pf_<hesap>.k'de durur; ana menüde en çok 5 dakikada bir ve her maçtan sonra yenilenir. ROS: bu arada ödül alındıysa eski yanıt yazılmaz.
let ROZ=0,ROS=0;
const rozSay=(c,rw)=>(c.badges||[]).filter(x=>rw.prizes[x.code]&&!(rw.claimed||[]).includes(x.code+":"+(x.season||0))).length;
window.rozCiz=()=>{const p=document.querySelector("#menu.mm #ab3");if(!p)return;const k=WAL.u?+pfGet(WAL.u).k||0:0;let i=p.querySelector(".bdg");if(!k){if(i)i.remove();return}if(!i){i=document.createElement("i");i.className="bdg";p.appendChild(i)}i.textContent=k};
async function rozBak(uid){if(Date.now()-ROZ<3e5)return;const sb=SBX();if(!sb||!sb.badgeRewards)return;ROZ=Date.now();const n=ROS;try{const[c,rw]=await Promise.all([sb.myStats(),sb.badgeRewards()]);if(!c||!rw||!rw.prizes||n!==ROS)return;pfSet(uid,{k:rozSay(c,rw)});window.rozCiz()}catch(e){ROZ=0;__ce(e)}}
// Envanterim (Profil): alınan ve kazanılan her şey burada durur, mağazaya girmeden takılır
const KIC='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M4 9.500A4.500 4.500 0 0 1 8.500 5h7A4.500 4.500 0 0 1 20 9.500V18a1.500 1.500 0 0 1-1.500 1.500h-13A1.500 1.500 0 0 1 4 18z"/><path d="M4 12h5.500m5 0H20"/><rect x="9.500" y="10" width="5" height="4.500" rx="1" fill="#f5c542" stroke="#f5c542"/></svg>';
// profil arka planları (set ödülü, kt_*): önce kazanılanlar, sonra seti tamamlanınca gelecekler. Envanter ve profil resmi ekranı ortak kullanır
const ktGrid=(lk,nk)=>{const eq=okKt(WAL.eq&&WAL.eq.kt),has=x=>WAL.own.includes(x.rw),L=SETS.filter(x=>isKt(x)&&(has(x)||x!==SZS||szSt()!="bitti")),A=L.filter(has),B=L.filter(x=>!has(x)),
  pv=k=>`${ktH(k)}${avH(lk,40,nk)}<b>${esc(nk||"Oyuncu")}</b>`,ub=(k,on)=>on?'<button class="sbn use" disabled>Kullanılıyor</button>':`<button class="sbn ok" data-q="${k}" data-s="kt">Kullan</button>`,
  kc=(x,o)=>`<div class="ksk${o?eq==x.rw?" on":"":" lk"}"><button type="button" class="ktv hk" data-gm="${x.id}" title="Gösteriyi izle">${pv(x.rw)}<svg viewBox="0 0 24 24"><path d="M8 5.500v13l11-6.500z"/></svg></button><div><b>${x.n}</b>${o?ub(x.rw,eq==x.rw):`<button class="sbn" data-ks="${x.id}">${stN(x)} / ${x.it.length} parça</button>`}</div></div>`;
 return`<p class="enn">Profilinde ve maçta adının arkasında görünür, maça giriş gösterisi onunla gelir.</p><div class="ksg">${A.length?`<div class="ksk${eq?"":" on"}"><span class="ktv ksb">${pv("")}</span><div><b>Standart</b>${ub("kt_yok",!eq)}</div></div>`:""}${A.map(x=>kc(x,1)).join("")}${B.length?`<div class="shcat">Seti tamamlayınca kazanılır</div>`+B.map(x=>kc(x,0)).join(""):""}</div>`};
// kilitli arka plan, tamamlanacağı sete götürür; mağazadan Geri ile çağrılan ekrana dönülür
const ktGo=async(i,ret)=>{window.jsRet=ret;await shopScreen(i==SZS.id?"sz":"st");const c=menu().querySelector(`.stw[data-sid="${i}"]`);if(c){c.scrollIntoView({block:"center"});c.classList.add("sel")}};
const ENT=[["av","Avatarlar"],["fr","Çerçeveler"],["kt","Arka Planlar"],["un","Unvanlar"],["fx","Fetih Efekti"],["mu","Zafer Müziği"],["rc","Takım Rengi"],["jk","Jokerler"],["pk","Konuşma ve Emoji"]];
const enL=t=>t=="kt"?SETS.filter(x=>isKt(x)&&WAL.own.includes(x.rw)):SHOP.filter(x=>(t=="pk"?x[1]=="sp"||x[1]=="em":x[1]==t)&&!/_(klasik|yok)$/.test(x[0])&&WAL.own.includes(x[0])).sort((a,b)=>(RAR[b[0]]||0)-(RAR[a[0]]||0));
async function envScreen(tab){tab=tab||"av";
 const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);let nk="",b=null;try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const me=()=>LOOK[s.user.id]||lkSelf(),shop=t=>{window.jsRet=()=>envScreen(tab);shopScreen(t)},
  none=(n,d,on,at)=>`<div class="sit own"><span class="spv"><svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#9fb3c8" stroke-width="1.600" stroke-linecap="round"><circle cx="12" cy="12" r="8.500"/><path d="m6 18 12-12"/></svg></span><div class="sin"><b>${n}</b><small>${d}</small></div><span class="sbs">${on?'<button class="sbn use" disabled>Kullanılıyor</button>':`<button class="sbn ok" ${at}>Kullan</button>`}</span></div>`,
  more=t=>{const n=SHOP.filter(x=>(t=="pk"?x[1]=="sp"||x[1]=="em":x[1]==t)&&!/_(klasik|yok)$/.test(x[0])&&shVis(x[0])&&!WAL.own.includes(x[0])).length;return n&&!(t=="rc"&&RC_SOON)?`<button type="button" class="enm" data-sh="${t=="pk"?"sp":t}"><span>${enL(t).length?`Mağazada ${n} ürün daha var`:"Bu bölümde henüz ürünün yok"}</span><b>Mağazaya Git</b></button>`:""},
  ic=()=>{if(tab=="kt")return ktGrid(me(),nk);const eq=lkCur()||{},L=enL(tab),nn=L.length&&{fr:()=>none("Çerçevesiz","Profil resmi çerçevesiz görünür",!eq.f,'data-e=""'),un:()=>shCard(SHOP.find(x=>x[0]=="un_yok"),eq),fx:()=>shCard(SHOP.find(x=>x[0]=="fx_yok"),eq),mu:()=>shCard(SHOP.find(x=>x[0]=="mu_klasik"),eq)}[tab];
   return`<div class="sgr">${tab=="av"?`<div class="sit own"><span class="spv">${avH(me(),46,nk)}</span><div class="sin"><b>Profil Resmi</b><small>Fotoğraf, baş harf ve ücretsiz avatarlar</small></div><span class="sbs"><button class="sbn" data-pr="1">Değiştir</button></span></div>`:""}${nn?nn():""}${L.map(x=>tab=="pk"?pkCard(x,eq):shCard(x,eq)).join("")}${more(tab)}</div>`},
  tb=()=>ENT.filter(([t])=>t!="rc"||enL("rc").length).map(([t,n])=>{const k=enL(t).length;return`<button class="stb${t==tab?" on":""}" data-t="${t}">${n}${k?`<i class="enc">${k}</i>`:""}</button>`}).join("");
 const draw=()=>{const old=b&&b.isConnected&&b.querySelector(".env");let sc=0,sx=0;if(old){sc=old.dataset.t==tab?b.parentNode.scrollTop:0;sx=b.querySelector(".sht2").scrollLeft}
  b=shell("Envanterim","",`<div class="wt"><b>Envanterim</b><small>Aldığın ve kazandığın her şey</small></div><div class="sht2">${tb()}</div><div class="env" data-t="${tab}">${ic()}</div>${btn("‹","Geri")}`);if(old)b.style.animation="none";b.parentNode.classList.add("wd");b.parentNode.scrollTop=sc;b.querySelector(".sht2").scrollLeft=sx;
  [...b.querySelectorAll("button.mi")].pop().onclick=()=>{sfx("tikla");profileScreen()};shWire(b,draw,draw);ktSee(b);
  const o=b.querySelector(".stb.on");if(o)o.scrollIntoView({block:"nearest",inline:"nearest"});
  b.querySelectorAll(".stb").forEach(x=>x.onclick=()=>{sfx("tikla");tab=x.dataset.t;draw()});
  b.querySelectorAll("[data-pr]").forEach(x=>x.onclick=()=>{sfx("tikla");avatarScreen(()=>envScreen("av"))});
  // mağazaya giden düğmeler: oradan Geri ile buraya dönülür
  b.querySelectorAll("[data-sh]").forEach(x=>x.onclick=()=>{sfx("tikla");shop(x.dataset.sh)});
  b.querySelectorAll("[data-ks]").forEach(x=>x.onclick=()=>{sfx("tikla");ktGo(x.dataset.ks,()=>envScreen("kt"))})};
 const im=()=>JSON.stringify([WAL.own,WAL.eq,SETS.map(isKt),szSt(),me()]);draw();const k0=im();await Promise.allSettled([walLoad(),catLoad(),looksLoad([s.user.id])]);if(b.isConnected&&im()!=k0)draw()}
async function profileScreen(){
 const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);
 let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const uid=s.user.id,pc=pfGet(uid);
 const b=shell("Profil","",`<div class="wt"><b>Profil</b><small>${esc(SB.gHas&&SB.gHas(s.user)?(SB.gEmail(s.user)||s.user.email||""):SB.isGuestEmail&&SB.isGuestEmail(s.user.email)?"Misafir hesabı":(s.user.email||""))}</small></div><div class="pcard${ktOf(uid)?" hk ktt":""}">${ktOf(uid)?`<span class="kt ktb kt-${ktOf(uid).slice(3)}"></span>`:""}${ktH(ktOf(uid))}<button class="pfe" id="pfe" title="Profil resmini değiştir">${avH(LOOK[s.user.id]||lkSelf(),84,nk)}<i>✎</i></button><div class="pin"><b>${esc(nk)}</b>${unL(uid)}<small class="ppid${pc.p?"":" bos"}" id="ppid">ID: <b>#${esc(pc.p||"0000000")}</b></small>${window.xpHTML?xpHTML():""}${unL(uid)?"":(()=>{const o=stLoad();let b=null;for(const c in CTI){const l=mLv((o.c[c]||[0,0])[1]).l;if(l>=5&&(!b||l>b[1]))b=[c,l]}return b?`<small class="pun">${mUn(b[0],b[1])}</small>`:""})()}<small id="pcs">${esc(pcT(pc.l,uid)||"Kupa bilgisi yükleniyor…")}</small></div><span id="pem">${pc.t?badgeSvg(pc.t,40):""}</span><button class="pfg" id="pfg" title="Hesap Ayarları"><svg width="22" height="22" style="width:20px!important;height:20px!important" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58a.49.49 0 0 0 .12-.61l-1.92-3.32a.49.49 0 0 0-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54a.48.48 0 0 0-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.09.63-.09.94s.02.64.07.94l-2.03 1.58a.49.49 0 0 0-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z"/></svg></button></div><div class="pgd">${btn("🏆","Kariyerim","Lig, rozet ve sezon")}${btn(KIC,"Envanterim","Ürünlerini tak ve değiştir")}${btn("📊","Sıralama","Arkadaşların ve genel")}${btn("📈","İstatistiklerim","Maç ve soru sayıların")}${btn('<svg width="22" height="22" viewBox="0 0 24 24"><path fill="#f5c542" d="m12 2 3 6.5 7 .9-5.2 4.8 1.4 7-6.2-3.5L5.8 21.2l1.4-7L2 9.4l7-.9z"/></svg>',"Ustalık","Kategori seviyelerin")}</div>${btn("‹","Geri")}`);
 b.parentNode.classList.add("wd");
 const pidSet=p=>{const e=$("ppid");if(!e||!p)return;e.classList.remove("bos");e.innerHTML="ID: <b>#"+esc(p)+"</b>";e.onclick=()=>{sfx("tikla");try{navigator.clipboard.writeText("#"+p).then(()=>toast("ID kopyalandı"),()=>toast("ID: #"+p))}catch(x){toast("ID: #"+p)}}};
 const bdg=k=>{const v=document.querySelector("#menu .pgd .mi");if(!v)return;let i=v.querySelector(".bdg");if(!k){if(i)i.remove();return}if(!i){i=document.createElement("i");i.className="bdg";v.appendChild(i)}i.textContent=k};
 pidSet(pc.p);
 SB.myPid().then(p=>{if(!p)return;pfSet(uid,{p});pidSet(p)});
 wire(b,[()=>vitrinScreen(null,"pf"),()=>envScreen(),()=>rankScreen("f","pf"),()=>statsScreen(),()=>mastScreen(),()=>back()]);
 bdg(pc.k);
 {const e=$("pfg");if(e)e.onclick=()=>{sfx("tikla");api.account()}}
 ktSee(b);{const pe=$("pfe");if(pe)pe.onclick=()=>{sfx("tikla");avatarScreen()};looksLoad([s.user.id]).then(()=>{const e=$("pfe");if(!e)return;const l=LOOK[s.user.id];const c=l&&(l.a!=null||l.p)?l:lkSelf();const n=e.querySelector(".pfa");if(n)n.outerHTML=avH(c,64,nk)})}
 try{const c=await SB.myStats();kCache(c);const l=pfLine(c);pfSet(uid,{l,t:c.tier});const e=$("pcs"),m=$("pem");if(!e||!e.isConnected)return;setTxt(e,pcT(l,uid));if(m)m.innerHTML=badgeSvg(c.tier,40);const rw=SB.badgeRewards?await SB.badgeRewards():null;if(!rw||!rw.prizes)return;const k=rozSay(c,rw);pfSet(uid,{k});if(e.isConnected)bdg(k)}catch(e2){const e=$("pcs");if(e&&!pc.l)e.textContent="Kupa bilgisi alınamadı"}}
async function kupaOvertake(){const sb=SBX();if(!sb||!sb.friendBoard)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;let D;try{D=await sb.friendBoard()}catch(e){return}
 const rows=D.rows||[],i=rows.findIndex(x=>x.id===s.user.id);if(i<0)return;const above=rows.slice(0,i).map(x=>x.id),key="fa_kb_"+s.user.id;let old=null;try{old=JSON.parse(localStorage.getItem(key)||"null")}catch(e){__ce(e)}
 try{localStorage.setItem(key,JSON.stringify({a:above,s:D.season}))}catch(e){__ce(e)}if(!old||old.s!==D.season)return;
 const ps=rows.slice(0,i).filter(x=>!old.a.includes(x.id)&&x.games>0);if(ps.length)toast(ps[0].nick+(ps.length>1?" ve "+(ps.length-1)+" kişi daha":"")+" seni sıralamada geçti")}
const api={
 open,join:joinRoom,tesOlur,tesSor,snap,bn,ev,closeKb,sqx:[],profile:profileScreen,stats:statsScreen,kFx,season:kupaSeason,vitrin(){vitrinScreen(null,null)},rankOpen(){rankScreen("f",null)},
 friends(){friendsScreen(null)},async addFriend(){if(!(await frAuth()))return;addFriendScreen("",false,0)},frBadge,
 needGame(){return needLogin(3)},
 login(){needLogin0()},/* oturum anahtarı duruyor ama okunamadıysa (ağ yok) giriş ekranı değil uyarı */
 async feedback(bk,lb){
  shell("Geri Bildirim","Bağlanıyor…","");
  try{API.db=API.db||await FA_SRV.use("db");API.user=API.user||await FA_SRV.use("user")}catch(e){__ce(e)}
  if(!API.db||!API.user)return unavailable("Geri bildirim bu görünümde kullanılamıyor.",bk);
  if(window.FA_SRV.__supa){const t=++LTK;const okl=await((await window.FA_SRV.__supa.session().catch(()=>null))?true:needLogin(1,bk));if(!okl||t!==LTK)return}
  try{ME.id=await API.user.id()}catch(e){__ce(e)}
  if(!ME.id)return unavailable("Geri bildirim için giriş yapmış olman gerekir.",bk);
  if(!ME.nick){try{ME.nick=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}}
  fbScreen("",bk,lb)},
 async account(){const SB=window.FA_SRV.__supa;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);const em=s.user.email||"",G=!!(SB.gHas&&SB.gHas(s.user)),gu=!!(SB.isGuestEmail&&SB.isGuestEmail(em))&&!G;let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
  const B=[],F=[],add=(h,f)=>{B.push(h);F.push(f)};
  add(btn("✎","Kullanıcı Adını Değiştir",esc(nk)+(gu||WAL.adm?"":" · "+nkPr()+" altın")),()=>{if(gu){$("er").textContent="Misafir hesabında kullanıcı adı değiştirilemez. Google'a bağlarsan değiştirebilirsin.";return}api.changeNick(s.user.id,nk)});
  if(!G&&!gu)add(btn("🔑","Şifre Değiştir","Mevcut şifrenle yenisini belirle"),()=>api.changePw(em));
  if(!G&&gOn())add(btn(GLOGO,"Google Hesabına Bağla","100 altın kazan"),async()=>{await gLinkVol();api.account()});
  add(btn("🗑","Hesabı Sil","Kalıcı olarak silinir"),()=>api.delAcc(em,"",G,gu));
  add(btn("‹","Geri"),()=>profileScreen());
  const b=shell("Hesabım",nk,`<div class="sr" style="text-align:center">${G?"Google hesabı · "+esc(SB.gEmail(s.user)||em):gu?"Misafir hesabı · bu cihaza bağlı":esc(em)}</div><div class="err" id="er"></div>${B.join("")}`);
  wire(b,F)},
 delAcc(em,msg,G,gst){const SB=window.FA_SRV.__supa;
  if(G||gst){const nat=!gst&&!!(SB.gNat&&SB.gNat());let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
   const b=shell("Hesabı Sil",nk,`<div class="sr" style="text-align:center">Hesabın ve kullanıcı adın kalıcı olarak silinir. Bu işlem geri alınamaz. ${nat?"Onaylamak için hesabına bağlı Google hesabını seç.":"Onaylamak için kullanıcı adını yaz."}</div>${nat?"":'<input class="in" id="dp" data-na="1" maxlength="14" placeholder="Kullanıcı adı">'}<div class="err" id="er">${esc(msg||"")}</div>${btn("🗑",nat?"Google ile Onayla ve Sil":"Hesabımı Kalıcı Olarak Sil","","main")}${btn("‹","Vazgeç")}`);
   wire(b,[async()=>{const er=$("er");
    if(nat){er.textContent="Google açılıyor…";try{if(!(await SB.googleCheck())){er.textContent="";return}}catch(e){return er.textContent=String(e&&e.message||e)}}
    else if($("dp").value.trim().toLocaleLowerCase("tr")!==nk.toLocaleLowerCase("tr")||!nk)return er.textContent="Kullanıcı adı aynı değil.";
    if(!(await sonOnay())){er.textContent="";return}er.textContent="Siliniyor…";try{await SB.deleteAccount();ME.id=null;ME.admin=false;showMenu()}catch(e){er.textContent=String(e&&e.message||e)}},()=>api.account()]);return}
  const b=shell("Hesabı Sil",em,`<div class="sr" style="text-align:center">Hesabın ve kullanıcı adın kalıcı olarak silinir. Bu işlem geri alınamaz. Onaylamak için şifreni yaz.</div><input class="in" id="dp" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Şifre"><div class="err" id="er">${esc(msg||"")}</div>${btn("🗑","Hesabımı Kalıcı Olarak Sil","","main")}${btn("‹","Vazgeç")}`);
  wire(b,[async()=>{const o=$("dp").value,er=$("er");if(!o)return er.textContent="Şifreni yaz.";er.textContent="Kontrol ediliyor…";
   try{await SB.signIn(em,o)}catch(e){return er.textContent="Şifre yanlış."}
   if(!(await sonOnay())){er.textContent="";return}
   try{await SB.deleteAccount();ME.id=null;ME.admin=false;showMenu()}catch(e){er.textContent=String(e&&e.message||e)}},()=>api.account()])},
 changeNick(uid,nk){
  const b=shell("Kullanıcı Adını Değiştir","Diğer oyuncular seni bu adla görür",`<input class="in" id="nk" data-na="1" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)" value="${esc(nk||"")}"><div class="err" id="er"></div>${btn("✔","Devam",nkPr()?nkPr()+" altın":"","main")}${btn("‹","Geri")}`);
  wire(b,[async()=>{const v=$("nk").value.trim(),er=$("er");if(nkMsg(v))return er.textContent=nkMsg(v);if(v===nk)return er.textContent="Bu zaten senin kullanıcı adın.";if(window.nkBad(v))return er.textContent="Bu kullanıcı adı alınamaz.";er.textContent="Kontrol ediliyor…";
   const SB=SBX();await walLoad();if(v.toLowerCase()!==String(nk||"").toLowerCase()&&!(await SB.nickFree(v))){if(er.isConnected)er.textContent="Bu kullanıcı adı alınmış. Başka bir ad dene.";return}
   if(!er.isConnected)return;er.textContent="";nickAsk(nk,v)},()=>api.account()])},
 changePw(em,msg,ok){const SB=window.FA_SRV.__supa;
  const b=shell("Şifre Değiştir",em,`<input class="in" id="op" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Mevcut şifre"><input class="in" id="np1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Yeni şifre (en az 6 karakter)"><input class="in" id="np2" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Yeni şifre (tekrar)"><div class="err" id="er" ${ok?'style="color:#7be495"':""}>${esc(msg||"")}</div>${btn("✔","Şifreyi Değiştir","","main")}${btn("✉","Şifremi Unuttum","E-postana kod gönderilir")}${btn("‹","Geri")}`);
  wire(b,[async()=>{const o=$("op").value,a=$("np1").value,c=$("np2").value,er=$("er");er.style.color="";if(!o)return er.textContent="Mevcut şifreni yaz.";if(a.length<6)return er.textContent="Yeni şifre en az 6 karakter olmalı.";if(a!==c)return er.textContent="Yeni şifreler aynı değil.";if(a===o)return er.textContent="Yeni şifre eskisinden farklı olmalı.";er.textContent="Kontrol ediliyor…";
   try{await SB.signIn(em,o)}catch(e){return er.textContent="Mevcut şifre yanlış."}
   try{await SB.setPassword(a);api.account()}catch(e){er.textContent=String(e&&e.message||e)}},()=>forgot(em),()=>api.account()])},
 // Ayarlar > Hesaptan Çıkış Yap (v6.45): misafire hesabına dönemeyeceği söylenir
 async cikis(){const SB=window.FA_SRV&&window.FA_SRV.__supa;if(!SB||!SB.session)return fbToast("Bağlantı kurulamadı. Biraz sonra yeniden dene.");let s=null;try{s=await SB.session()}catch(e){__ce(e);return fbToast("Bağlantı kurulamadı. Biraz sonra yeniden dene.")}if(!s)return api.login(0);if(document.querySelector(".cfm"))return;const gu=!!(SB.isGuestEmail&&SB.isGuestEmail(s.user.email||""))&&!(SB.gHas&&SB.gHas(s.user));gu&&!SB.guestOwn(s.user)?gOutWarn():cikSor(gu?SB.guestSaved():"")},
 async logout(){qStop();LKU=null;invStop();FR={list:[],t:0};WAL={g:null,own:[],eq:{},u:null,t:0};try{localStorage.removeItem("fa_wal")}catch(e){__ce(e)}try{await window.FA_SRV.__supa.signOut()}catch(e){__ce(e)}ME.id=null;ME.admin=false;try{localStorage.setItem("fa_adm","");localStorage.removeItem("fa_sess");localStorage.removeItem("fa_nick")}catch(e){__ce(e)}showMenu();girSec()},
 /* iki oyuncu aynı soruyu yanıtlarken ikinci çağrı izleyene yeniden gönderilmez */
 sqb(p,t,q,vs){if(!OL.on||OL.g||!H||!H.started||api.sqQ===q&&performance.now()-api.sqT<6000)return null;api.sqQ=q;api.sqT=performance.now();const ex=[p].concat(api.sqx||[]);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&rseen(s,q[0]));
  api.sqE=ex;api.sqL={t,p,vs};if(!ex.includes(0))specQ(t,q,p,vs);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&send(s,{t:"sq",a:[t,qSade(q),pq(p,s),vsMap(vs,s)]}));
  return (ok,c,pp,op)=>{const pk=c!=null?[[pp,c]]:[];if(op&&op.pk!=null)pk.push([op.c,op.pk]);if(!ex.includes(0))specE(q[1],pk);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&send(s,{t:"sqe",a:[q[1],pk.map(x=>[pq(x[0],s),x[1]])]}))}},
 sets(){return RS().map(s=>OL.rem[s]&&OL.rem[s].sn).filter(Boolean)},
 report(i,t,n){report(i,t,n)},
 admin(){GOADM=true;open()},bindKb(r){bindKb(r)},sess:sessGet,resume(){const r=sessGet();if(!r)return;RES=r;open()},
 // s numaralı koltukta, çıkan bir oyuncunun yerine geçen bot mu var (ev sahibinde)
 yb:s=>!!H&&BOT[s]&&Object.values(H.gone||{}).some(g=>g.s===s),
 names(pm_){RS().forEach(k=>{const r=OL.rem[k];if(r){NM[k]=r.nick;BOT[k]=false}})},
 init(pm_){RV=null;rvClr();H&&(H.pm=pm_);window.setTimeout(hostSess,0);if(!OL.g){OL.mid=newMid();mjoin(OL.mid,seatU(0))}RS().forEach(k=>OL.rem[k]&&send(k,initM(k)));dirty=true;flush()},
 // sonuç ekranındaki Rövanş düğmesi (yalnız online)
 rvi(){if(!RV)return;if(rvNo())return rvOut();if(RV.go||RV.ok.includes(0))return;if(!OL.g)return rvAdd(0);RV.ok.push(0);rvAsk();rvDraw()},
 sel(p,list,mode){const sd=p,T=15000,br=mode=="atk"&&JK[sd]&&JK[sd][17]?brList(p):[],id=AID+1,gs=()=>{selTimer(T,NM[p],p);specHl(list,p,mode);OLH.selw(p,T,list,mode)};gs();
  ask(sd,{k:"sel",list,mode,T,br},T+2500,v=>{if(typeof v=="number"&&(list.includes(v)||br.includes(v)||mode=="atk"&&v===onK(p))){if(br.includes(v)&&!list.includes(v))BRG[sd]=1;act(p,v)}else{clr();busy=true;sfx("sure_doldu");timeUp();OLH.tup(sd);gt(selSkip,1600)}});
  const e=PEND[id];if(e){e.k="sel";e.gs=gs}if(e&&mode=="atk"&&JK[sd]&&JK[sd][11])e.s2=()=>{e.s2=null;e.T=performance.now()-e.t0+T+2500+(e.ek|0);srKur(e,id);gs()}},
 // seçim süresi doldu: süresi dolan koltuk (s) kartı kendi gösterir, diğerlerine buradan gider. Soruda süresi dolanın kartı yalnız kendisinde çıkar
 tup(s){RS().forEach(x=>{if(x!==s&&OL.rem[x])send(x,{t:"timeUp",a:[]})})},
 s2(){if(room)room.emit("m",{t:"s2",id:SELID,s:++seq}).catch(()=>{})},
 mc(p,t,q,cb,opp,onpk,dfr,vs){rseen(p,q[0]);const own=!BNON&&!(vs&&vs.r=="g"&&vs.l.length>1);if(own)bn([p],"\u0002"+p+"\u0002 soruyu yanıtlıyor");
  const id=AID+1,op=opp?(opp.m||[opp]).map(o=>({c:o.c,pk:String(o.pk)})):[];let E=null;ask(p,{k:"mc",tt:t,q:qSade(q),dfr:dfr?1:0,on:op.length,jk:jkAv(p),vs:vsMap(vs,p)},26000,()=>{if(own)bn(null);if(E&&!E.bit){E.bit=1;clearTimeout(E.sn)}cb(!!(E&&E.ok))});
  E=PEND[id]||null;if(E){Object.assign(E,{k:"mc",q,opp:op,dfr:!!dfr,onpk,el:[],dbl:0,bit:0,ok:false});mcSn(E,id,22500)}},
 sab(s){Object.values(PEND).forEach(E=>{if(E.k=="num"&&E.slot===s)E.son=Math.max(numMs(E)+3000,E.son-10000)});send(s,{t:"sab"})},mjSend(k,v,x){if(room)room.emit("m",{t:"mj",k,v:v?1:0,x:x==null?null:x,s:++seq}).catch(()=>{})},arma(){RS().forEach(x=>OL.rem[x]&&send(x,{t:"arma",a:[don(ARMA,x)]}))},armSec(i){if(room)room.emit("m",{t:"arm",i,s:++seq}).catch(()=>{})},hdSec(k){if(room)room.emit("m",{t:"hd",k,s:++seq}).catch(()=>{})},hdYol(s,k){const e=(s+2)%4;if(!M4ON||elim[s]||turn!=e||ph!="war"||!targets(e).includes(k))return;if(e==0)hdGos(k);else if(OL.rem[e])send(e,{t:"hd",a:[k]})},jlSend(jl){if(room)room.emit("m",{t:"jl",jl,s:++seq}).catch(()=>{})},jsOpen(T,s){RS().forEach(x=>(s==null||x===s)&&OL.rem[x]&&send(x,{t:"jsel",a:[T]}))},jsRd(rd){RS().forEach(x=>{if(!OL.rem[x])return;const a=rd.map(()=>0);rd.forEach((v,p)=>a[pq(p,x)]=v);send(x,{t:"jrd",a:[a]})})},jsGo(){RS().forEach(x=>OL.rem[x]&&send(x,{t:"jgo"}))},cjSend(v){if(room)room.emit("m",{t:"cj",v:v?1:0,s:++seq}).catch(()=>{})},chatSend(k,i){if(!room||!/^[peqf]$/.test(k))return;if(H&&!OL.g){RS().forEach(x=>{if(OL.rem[x])send(x,{t:"chat",a:[pq(0,x),k,i|0]})})}else room.emit("m",{t:"chat",k,i:i|0,s:++seq}).catch(()=>{})},
 catAsk(p,cb){ask(p,{k:"cat"},13000,v=>cb(typeof v=="string"&&CE[v]?v:null))},
 // harita bilgisi önce gider (flush): sonra gelirse konuğun seçim göstergesini siliyordu (v6.51)
 selw(p,T,l,m){OLH.selwEnd();flush();const sl=RS().filter(x=>x!=p&&OL.rem[x]);sl.forEach(x=>send(x,{t:"selw",a:[pm(p,x),T,l||null,m||""]}));SWS=sl},
 spl(p,l,m){flush();RS().forEach(x=>{if(x!=p&&OL.rem[x])send(x,{t:"spl",a:[pm(p,x),l,m]})})},
 selwEnd(){const sl=SWS;SWS=[];sl.forEach(x=>OL.rem[x]&&send(x,{t:"selw",a:[null]}))},
 sqn(L,t,vs){[0].concat(RS()).forEach(x=>{if(L.includes(x))return;if(x==0)specN(t,L,vs);else if(OL.rem[x])send(x,{t:"sqn",a:[t,L.map(y=>pq(y,x)),vsMap(vs,x)]})})},
 exq(o,sr){RS().forEach(G=>{if(OL.rem[G]){const m={};Object.keys(o).forEach(p=>m[pm(+p,G)]=o[p]);send(G,{t:"exq",a:[m,(sr||[]).map(p=>pm(+p,G))]})}})},
 rank(a,rows,al){RS().forEach(G=>{if(OL.rem[G])send(G,{t:"rank",a:[a,rows.map(r=>[pq(r[0],G),r[1],r[2],r[3]]),al|0]})})},
 psBegin(l){PSS=l.map(w=>[w,false]);psSend()},
 ps(w){if(!PSS)return;const e=PSS.find(x=>x[0]==w);if(e&&!e[1]){e[1]=true;psSend()}OLH.spyChk()},qswap(p){const D=DFR;if(!D||!D.ps.includes(p))return;const q=D.q,nq=d1(Q,asked,CATM.get(q[0]))||d1(Q,asked),hu=x=>x==0||isRem(x),pk={};D.q=nq;D.ps.forEach(x=>{if(!hu(x)){const o=D.pk[x];pk[x]=o===q[1]?nq[1]:rnd(nq.slice(2))[0]}});D.pk=pk;clearTimeout(D.tm);D.t0=performance.now();D.T=22000+D.ek;D.tm=window.setTimeout(dreveal,D.T);SPYW=null;PSS=D.ps.map(w=>[w,false]);psSend();Object.keys(PEND).forEach(id=>{const pe=PEND[id];if(pe&&pe.to&&D.ps.includes(pe.slot)){clearTimeout(pe.tm);pe.T=performance.now()-pe.t0+26000+2*(pe.ek|0);srKur(pe,id)}});D.ps.forEach(x=>{if(!hu(x))gt(()=>OLH.ps(x),botTime(x)+600)});Object.values(PEND).forEach(E=>{if(E.k=="mc"&&D.ps.includes(E.slot)){E.q=nq;E.bit=0;E.ok=false;E.el=[];E.dbl=0}});D.ps.forEach(x=>{if(x==0)window.QSWAP&&QSWAP(nq);else if(OL.rem[x])send(x,{t:"qsw",a:[qSade(nq)]})});sqYeni(nq,D.ps)},spyArm(p){if(!DFR||!DFR.ps.includes(p))return;SPYW={p,sn:new Set()};OLH.spyChk()},spyChk(){const W=SPYW;if(!W||!DFR||!PSS){return}PSS.filter(x=>x[1]&&x[0]!==W.p&&DFR.pk[x[0]]!=null&&!W.sn.has(x[0])).forEach(e=>{W.sn.add(e[0]);const w=e[0],pk=DFR.pk[w];if(W.p===0)window.SPYF&&SPYF(w,pk);else if(OL.rem[W.p])send(W.p,{t:"spy",a:[pq(w,W.p),pk]})});if(W.sn.size>=DFR.ps.filter(x=>x!==W.p).length)SPYW=null},
 psEnd(){if(PSS){PSS=null;psSend()}},
 dfrBegin(L,q,pre){SPYW=null;if(DFR)clearTimeout(DFR.tm);DFR={ps:L,q,pk:Object.assign({},pre||{}),t0:performance.now(),T:22000,ek:0,tm:window.setTimeout(dreveal,22000)};OLH.psBegin(L)},
 dpick(p,c){if(!DFR)return;DFR.pk[p]=c===undefined?null:c;OLH.ps(p);if(DFR.ps.every(x=>DFR.pk[x]!==undefined))dreveal()},
 bek,
 elim(d){send(d,{t:"elim",a:[STS[d]||null]})},
 // 50/50: elenen şıkları yalnızca izleyen takım arkadaşı görür
 sjk(p,k,x){const ex=api.sqE;if(ex)[0].concat(RS()).forEach(s=>{if(ex.includes(s)||!jkYol(s,p))return;if(s)send(s,{t:"sj",a:[k,x||null]});else specJ(k,x)})},
 jkb(s,p,k,g){send(s,{t:"jkBadge",a:[pq(p,s),k,g?1:0]})},
 jkx(p,id){const pe=PEND[id];if(pe&&pe.to){pe.T+=10000;if(pe.k=="num")pe.son+=10000;srKur(pe,id)}
  if(DFR){const el=performance.now()-DFR.t0;DFR.T+=10000;clearTimeout(DFR.tm);DFR.tm=window.setTimeout(dreveal,Math.max(100,DFR.T-el))}
  const ex=[p].concat(api.sqx||[]);[0].concat(RS()).forEach(s=>{if(ex.includes(s))return;if(s==0)specExt();else if(OL.rem[s])send(s,{t:"sx"})})},
 duel(vw){RS().forEach(G=>{if(!OL.rem[G])return;const[v,ms,a,g,tb,bot,hw,L]=vw(G);send(G,{t:"duel",a:[v,ms,a,g,tb,pm(bot,G),hw,pm(L,G)]})})},
 cursel(){return CURSEL||[]},
 pick(k){const br=JMODE=="bridge"&&GBR.includes(k)&&!(CURSEL&&CURSEL.includes(k));if(!CURSEL||(!CURSEL.includes(k)&&!br&&!(SELM=="atk"&&k===onK(0))))return;if(br)GMJ[17]=0;CURSEL=null;busy=true;stopSel();clr();ans(SELID,k)},
 leave,qStop
};
api.num=(p,t,cb,a,vs)=>{rseen(p,t);const gid=GID;const id=++AID,r=OL.rem[p];if(!r)return window.setTimeout(()=>gid===GID&&cb(null,20000),0);flush();const pe=PEND[id]={slot:p,gid,k:"num",a,son:20000,cb:(v,ms)=>cb(v==null||!isFinite(+v)?null:+v,ms==null?20000:ms)};pe.t0=performance.now();pe.T=24000;pe.to=()=>{if(PEND[id]){delete PEND[id];if(gid===GID)cb(null,20000)}};pe.tm=window.setTimeout(pe.to,24000);send(p,{t:"ask",id,k:"num",tt:t,jk:jkAv(p),vs:vsMap(vs,p)})};
// ---------- guest ----------
// konuğun elindeki harita jokerleri (a: 19'luk joker dizisi). Yeni harita jokeri buraya eklenmezse konukta düğmesi çıkmaz
const gmjYaz=a=>{GCJ=a[7]?1:0;GMJ={};[10,11,12,16,17].forEach(k=>GMJ[k]=+!!a[k])};
function joinScreen(...a){gstChk("Odaya katılmak için Google hesabı gerekir.").then(b=>{if(!b)joinScreen0(...a)})}
function joinScreen0(msg){
 const b=rshell("Odaya Katıl","Arkadaşının kodunu gir",`<div class="onl"><div class="oc rkp">${mdS(0)}<label class="rcd"><b>Oda Kodu</b><input class="in" id="cd" data-nc="1" maxlength="5" autocapitalize="characters" autocomplete="off" aria-label="Oda kodu">${"<i></i>".repeat(5)}</label></div></div><div class="rpl"><div class="rl2">Oda Şifresi<em>Varsa</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifresiz oda"></label>${btn("➜","Katıl","","main")}</div></div><div class="err" id="er">${esc(msg||"")}</div>${btn("‹","Geri")}`);
 {const cd=$("cd"),cs=[...b.querySelectorAll(".rcd i")],up=()=>{const v=cd.value.replace(/[^a-z0-9]/gi,"").slice(0,5);if(v!==cd.value)cd.value=v;const f=document.activeElement===cd;cs.forEach((c,i)=>{c.textContent=(v[i]||"").toUpperCase();c.classList.toggle("f",!!v[i]);c.classList.toggle("rc",f&&i==Math.min(v.length,4))})};["input","focus","blur"].forEach(e=>cd.addEventListener(e,up));up()}
 wire(b,[()=>{const c=$("cd").value.trim().toLowerCase();if(!/^[a-z0-9]{5}$/.test(c))return $("er").textContent="5 karakterlik kodu yaz.";joinRoom(c,$("pw").value.trim())},home])}
// oturuma dönülemedi ya da eşleşme odası açılmadı (oda kodu ekranı açılmaz: misafirden Google hesabı isterdi)
function odaYok(msg,f){const b=shell("Oturuma Devam Et","",bosD(BOI.ag,"Oyuna Bağlanılamadı",esc(msg))+(f?btn("↻","Tekrar Dene","","main"):"")+btn("‹","Menüye Dön"));wire(b,f?[f,back]:[back])}
// sunucunun kabul etmediği giriş
const ODH={yok:"Oda bulunamadı. Kodu kontrol edip yeniden dene.",cikti:"Oda bulunamadı. Kodu kontrol edip yeniden dene.",atildi:"Bu odadan çıkarıldın.",dolu:"Oda dolu.",basladi:"Oyun çoktan başladı.",sifre_gerek:"Bu oda şifreli. Oda şifresini de yaz.",sifre:"Oda şifresi yanlış.",cok_fazla:"Çok fazla deneme yaptın. Birkaç dakika sonra yeniden dene.",teslim:"Bu maçta teslim oldun, geri dönemezsin."},
 surMsg=v=>"Sürümler eşleşmiyor (oda: v"+(v||"?")+", sen: v"+VER+"). Odaya katılan tüm oyuncuların oyunu güncel sürümde olduğundan emin olun.";
// rs: oturuma dönüş ya da davet, r0: eşleşmenin kurduğu oda
async function joinRoom(code,pw,rs,r0){GV=r0?{df:QDF,bj:QBJ}:{df:1,bj:0};RSM=!!rs;if(!rs)sessSet(null);SESS=r0?{c:r0.kod,pw:"",t:Date.now()}:{c:code,pw:pw||"",t:Date.now()};sessTut();
 const j=++JG;wire(rshell("Bağlanıyor",rs?"Oyununa dönülüyor":r0?"Eşleşen oyuncularla":"Oda "+code.toUpperCase(),`<div class="rwt"><i class="rsp"></i><span>Odaya bağlanılıyor…</span></div>${btn("‹","Vazgeç")}`),[()=>{back()}]);
 let r1=r0;if(!r0){if(CKB)await Promise.race([CKB,new Promise(r=>window.setTimeout(r,3000))]);if(j!==JG)return;try{r1=await API.room.gir(code,pw)}catch(e){__ce(e);if(j!==JG)return;return rs?odaYok("İnternet bağlantını kontrol edip yeniden dene.",()=>joinRoom(code,pw,1)):joinScreen("Odaya bağlanılamadı.")}
  if(j!==JG){if(r1&&r1.kod)r1.cik();return}
  if(!r1||!r1.kod){const h=r1&&r1.hata;sessSet(null);if(rs)return odaYok(h=="surum"?surMsg(r1.surum):h&&!["yok","cikti","basladi"].includes(h)?ODH[h]||"Katılamadın.":"Oyun sona ermiş ya da odada oyuncu kalmamış.");return joinScreen(h=="surum"?surMsg(r1.surum):ODH[h]||"Katılamadın.")}}
 room=r1;if(r1.ev()&&r1.hal.durum=="lobi")return hostRoom(r1.hal.mod,pw||"",r1.hal.oto,r1);
 OL.on=true;OL.g=true;OL.G=0;hostPeer=null;let tries=0;konukDinle();
 const hi=()=>{if(hostPeer||room!==r1)return;if(++tries>(rs?14:7)){clearInterval(hello);if(r0){dropRoom();return quickMatch(QM4)}if(rs)sessSet(null);dropRoom();return rs?odaYok("Oyun sona ermiş ya da odada oyuncu kalmamış."):joinScreen("Oda sahibi yanıt vermedi. Biraz sonra yeniden dene.")}selam()};
 clearInterval(hello);hello=setInterval(hi,1500);hi()}
const selam=()=>{if(room&&OL.g&&!hostPeer)room.emit("m",{t:"hello",ot:room.ot,oy:GV,sn:seenEnc(),s:++seq}).catch(()=>{})};
// konuk: yalnızca oda sahibinin iletileri işlenir; oda sahibi sunucuda değişirse oyun devredilir
function konukDinle(){const r=room;subs.forEach(u=>{try{u()}catch(e){__ce(e)}});subs=[r.on("m",guestMsg),r.onPeers(ch=>{if(hostPeer&&ch.left.some(p=>p.peer===hostPeer))hostGone()}),r.onHal(x=>{if(room!==r||!OL.g)return;
  if(x.hata){if(RV&&rvE())return rvOff();if(x.hata=="atildi"){sessSet(null);dropRoom(1);abortGame();return joinScreen(ODH.atildi)}return OL.st&&x.hata=="cikti"?rejoin(SESS?SESS.c:"",""):hostGone()}
  if(x.hal.durum=="bitti"&&!OL.st)return hostGone();if(hostPeer&&r.sahip()!==hostPeer)hostGone();else if(MIG)DVR&&DVR()})]}
// kal: üyelik sürer (aynı odaya hemen yeniden bağlanılacak)
function dropRoom(kal){const r0=room;OL.auto=false;OL.st=false;clearInterval(hello);clearInterval(resync);subs.forEach(u=>{try{u()}catch(e){__ce(e)}});subs=[];if(r0){try{if(kal)r0.leave();else CKB=r0.cik()}catch(e){__ce(e)}}room=null;MIG=false;DVR=null;M4ON=false;OL.on=false;OL.g=false;OL.G=0;OL.rem=[null,null,null];H=null;hostPeer=null;CURSEL=null;lastJ="";showBn(null)}
function leave(){RV=null;if(room){try{room.emit("m",{t:OL.g?"bye":"hbye",tes:TESL,s:++seq}).catch(()=>{})}catch(e){__ce(e)}}Object.keys(PEND).forEach(id=>{clearTimeout(PEND[id].tm);clearTimeout(PEND[id].sn);delete PEND[id]});/* çıkan kişi artık ileti işlemez; oda, çıkış iletisi gittikten sonra kapanır */subs.forEach(u=>{try{u()}catch(e){__ce(e)}});subs=[];const r0=room;CKB=new Promise(ok=>window.setTimeout(()=>{CKB=null;if(room===r0)dropRoom();else if(r0)try{CKB=r0.cik()}catch(e){__ce(e)}ok(CKB)},150));OL.on=false;OL.g=false;if(window.__DF0!=null){DF=window.__DF0;window.__DF0=null}if(window.__BJ0!=null){BJ=window.__BJ0;window.__BJ0=null}}
function seatU(G){const U=[ME.id,null,null,null];if(H){RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by&&!BOT[s])U[s]=sl.by});Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&RS().includes(g.s))U[g.s]=u})}return don(U,G)}
function seatUid(k){if(k==0)return ME.id||(WAL&&WAL.u)||null;if(BOT[k])return null;if(H&&H.slots&&H.slots[k]&&H.slots[k].by)return H.slots[k].by;return GU[k]||null}
async function blkSet(uid,nick,on){const i=BLK.findIndex(x=>x.id===uid),sb=SBX();
 if(on){if(i<0)BLK.push({id:uid,n:String(nick||"").slice(0,16)});blkSave();if(LOOK[uid])LOOK[uid].p=null;
  try{sb&&sb.blkAdd&&await sb.blkAdd(uid,nick)}catch(e){__ce(e)}
  try{await frLoad(true);const f=FR.list.find(x=>x.id===uid);if(f&&sb){if(f.rel=="in")await sb.friendRespond(uid,false);else await sb.friendRemove(uid)}FR.t=0}catch(e){__ce(e)}return true}
 try{sb&&sb.blkDel&&await sb.blkDel(uid)}catch(e){__ce(e);return false}
 if(i>=0)BLK.splice(i,1);blkSave();if(LOOK[uid])LOOK[uid].t=0;return true}
async function blkListCard(){if(document.querySelector(".cfm.bll"))return;const e=document.createElement("div");e.className="cfm bll";
 e.innerHTML='<div class="cfb"><b>Engellenenler</b><div class="bll_l"></div><div class="err" id="ble"></div><div class="tbn"><button class="sk">Kapat</button></div></div>';
 const L=e.querySelector(".bll_l");let last="";
 const fill=()=>{const k=JSON.stringify(BLK);if(k===last)return;last=k;
  L.innerHTML=BLK.length?'<div class="bll_w">'+BLK.map(x=>'<div class="blr" data-i="'+xe(x.id)+'"><span>'+xe(x.n||"Oyuncu")+'</span><button class="bl_u">Engeli kaldır</button></div>').join("")+'</div>':'<p class="bll_y">Engellediğin oyuncu yok.</p>';
  L.querySelectorAll(".bl_u").forEach(b=>b.onclick=async()=>{sfx("tikla");const id=b.parentNode.dataset.i,x=BLK.find(y=>y.id===id);b.disabled=true;
   const ok=await blkSet(id,x&&x.n,false);if(ok){fill();toast("Engel kaldırıldı.")}else{b.disabled=false;const r=e.querySelector("#ble");if(r)r.textContent="İşlem yapılamadı, tekrar dene."}})};
 e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};
 fill();document.body.appendChild(e);BLKU="";try{await blkSync();if(e.isConnected)fill()}catch(x){__ce(x)}}
window.blkListCard=blkListCard;
const PREP=new Set();
function pMod(uid,nick){if(!uid||document.querySelector(".cfm.pmd"))return;const R=["Uygunsuz kullanıcı adı","Uygunsuz profil fotoğrafı","Hile veya oyunu bozma","Diğer"];let sel=-1;
 const e=document.createElement("div");e.className="cfm pmd";const bl=blkHas(uid);
 e.innerHTML=`<div class="cfb"><b>${esc(nick)}</b><p class="pmt">Bildirim nedeni</p><div class="pmr">${R.map((t,i)=>`<button data-i="${i}">${t}</button>`).join("")}</div><input class="in" id="pmn" data-nc="1" maxlength="200" placeholder="Açıklama (isteğe bağlı)"><div class="err" id="pme"></div><div class="tbn"><button class="sk">Vazgeç</button><button class="nx">Bildir</button></div><button class="pmb">${bl?"Engeli kaldır":"Engelle"}</button><small class="pms">${bl?"Bu oyuncu engelli. Profil fotoğrafı sana gösterilmez.":"Engellenen oyuncunun profil fotoğrafı sana gösterilmez, arkadaşlığınız ve istekleri kaldırılır."}</small></div>`;
 document.body.appendChild(e);const close=()=>{try{e.remove()}catch(x){__ce(x)}};e.onclick=ev=>{if(ev.target===e)close()};
 e.querySelectorAll(".pmr button").forEach(b=>b.onclick=()=>{sfx("tikla");sel=+b.dataset.i;e.querySelectorAll(".pmr button").forEach(x=>x.classList.toggle("on",x===b))});
 e.querySelector(".sk").onclick=()=>{sfx("tikla");close()};
 e.querySelector(".nx").onclick=()=>{sfx("tikla");const er=e.querySelector("#pme");if(sel<0){er.textContent="Bir neden seç.";return}
  if(PREP.has(uid)){close();NTF({ic:"ok",t:"Bu oyuncuyu zaten bildirdin",snd:"ok"});return}
  const n=String(e.querySelector("#pmn").value||"").trim();PREP.add(uid);
  fbW({k:"oyuncu",t:("Oyuncu bildirimi: "+nick+" ("+uid+") · "+R[sel]+(n?" · "+n:"")).slice(0,590)});close();NTF({ic:"ok",t:"Bildirim gönderildi",s:"Yönetici inceleyecek",snd:"ok"})};
 const bb=e.querySelector(".pmb");bb.onclick=async()=>{sfx("tikla");if(!bl&&bb.dataset.s!="1"){bb.dataset.s="1";bb.textContent="Emin misin? Engelle";return}bb.disabled=true;const ok=await blkSet(uid,nick,!bl);close();if(!ok){toast("İşlem yapılamadı, tekrar dene.");return}NTF({ic:"ok",t:bl?nick+" için engel kaldırıldı":nick+" engellendi",snd:"ok"})}}
window.pMod=pMod;
// profil kartındaki kariyer özeti: istatistikler ve kazanılmış rozetler (en değerlisi başta)
const mpKar=c=>{const n=v=>v==null?"–":Number(v).toLocaleString("tr-TR"),wr=c.games?Math.round(c.wins/c.games*100):0,G=(c.badges||[]).filter(x=>BD[x.code]),h=new Set(G.filter(x=>!x.season).map(x=>x.code)),
  L=[...G.filter(x=>x.season>0).sort((a,b)=>b.season-a.season||VSZ.indexOf(a.code)-VSZ.indexOf(b.code)).map(x=>[x.code,szN(x.season)]),...[...SBD.map(x=>"set_"+x[0]).reverse(),...VTG.flatMap(g=>g[1]).reverse()].filter(k=>h.has(k)).map(k=>[k,""])];
 return`<h4>Kariyer</h4><div class="mps">${[["Kupa",n(c.cups)],["Maç",n(c.games)],["Galibiyet",n(c.wins)],["Kazanma","%"+wr],["En iyi seri",n(c.best_streak)],["Rekor kupa",n(c.best_cups)]].map(x=>`<span><b>${x[1]}</b><small>${x[0]}</small></span>`).join("")}</div><h4>Rozetler${L.length?`<em>${L.length}</em>`:""}</h4>${L.length?`<div class="mpr">${L.map(([k,s])=>`<span><i>${medSvg(k)}</i><small>${s?s+" ":""}${BD[k][0]}</small></span>`).join("")}</div>`:'<p class="mpy">Henüz rozeti yok</p>'}`};
async function miniProf(uid,nick){if(document.querySelector(".cfm.mpf"))return;const e=document.createElement("div");e.className="cfm mpf";e.innerHTML=`<div class="cfb mpb${ktOf(uid)?" hk ktt":""}">${ktH(ktOf(uid))}<div class="mpx"><div class="mpz"><div class="mpa">${avL(uid,LOOK[uid]||null,76,nick)}</div><b>${esc(nick)}</b><div class="mpu"></div><div class="mpt"></div></div><div class="mpk"><p class="mpy">Yükleniyor…</p></div></div><div class="tbn"><button class="sk mpc">Kapat</button></div></div>`;document.body.appendChild(e);
 // kart açıkken soru gelirse kapanır, sorunun üstünü örtmez
 const qv=()=>{const q=$("q");return!!q&&getComputedStyle(q).display!="none"};let q0=qv();const tm=setInterval(()=>{const v=qv();if(!e.isConnected)return clearInterval(tm);if(v&&!q0)close();q0=v},200);
 const close=()=>{clearInterval(tm);try{e.remove()}catch(x){__ce(x)}};e.querySelector(".mpc").onclick=()=>{sfx("tikla");close()};e.onclick=ev=>{if(ev.target===e)close()};
 try{await looksLoad([uid]);const c=await SBX().playerCard(uid);if(!e.isConnected)return;{const m=e.querySelector(".mpb"),k=ktOf(uid);if(k&&!m.querySelector(".kt")){m.classList.add("hk","ktt");m.insertAdjacentHTML("afterbegin",ktH(k))}ktSee(m)}const nk=c.nick||nick;e.querySelector(".mpa").innerHTML=avL(uid,LOOK[uid]||null,76,nk);e.querySelector(".mpu").innerHTML=unL(uid);e.querySelector(".mpt").innerHTML=`${badgeSvg(c.tier,24)}<span>${esc(tierName(c.tier))} Lig</span>`;e.querySelector(".mpk").innerHTML=mpKar(c);
  const me=uid===ME.id||uid===(WAL&&WAL.u);frLoad();const known=FR.list.some(f=>f.id===uid);
  if(!me&&!/\(Bot\)$/.test(nk)){const t=e.querySelector(".tbn"),rb=document.createElement("button");rb.className="sk";rb.textContent="Bildir / Engelle";rb.onclick=()=>{sfx("tikla");close();pMod(uid,nk)};t.insertBefore(rb,t.firstChild)}
  if(!me&&!known&&!blkHas(uid)&&!/\(Bot\)$/.test(nk)){const t=e.querySelector(".tbn"),ad=document.createElement("button");ad.className="sk mpa2";ad.textContent="Arkadaş ekle";ad.onclick=async()=>{ad.disabled=true;try{const r=await SBX().friendAdd(nk);FR.t=0;await frLoad(true);NTF({ic:"ok",t:r=="accepted"?nk+" ile arkadaş oldunuz":"Arkadaşlık isteği gönderildi",s:r=="accepted"?"":nk+" kabul edince listene eklenecek",snd:"ok"});if(r!="accepted")frNotifyPeer(nk);ad.textContent=r=="accepted"?"Arkadaşsınız":"İstek gönderildi"}catch(er){toast(String(er&&er.message||er));ad.disabled=false}};t.insertBefore(ad,t.firstChild)}
 }catch(er){const l=e.querySelector(".mpk");if(l)l.innerHTML='<p class="mpy">Profil bilgisi alınamadı.</p>'}}
const scKt=(c,k)=>{const v=okKt(k)||"";if((c.dataset.kt||"")===v)return;c.dataset.kt=v;const o=c.querySelector(".kt");if(o)o.remove();c.classList.toggle("hk",!!v);if(v){c.insertAdjacentHTML("afterbegin",ktH(v));ktSee(c)}};
const scUn=(c,id)=>{const v=UNV[id]?id:"";if((c.dataset.un||"")===v)return;c.dataset.un=v;let e=c.querySelector(".scu");if(!v){if(e)e.remove();return}if(!e){e=document.createElement("em");e.className="scu";c.querySelector("small").after(e)}e.innerHTML=unT(v);adSig()};
// Sağ alttaki sıra: gerçek profil resmi sonradan gelince ya da değişince yenilenir
const ordAv=()=>{if(typeof ord=="undefined"||!Array.isArray(ord))return;const oc=document.querySelectorAll("#ord .oc");ord.forEach((k,i)=>{const o=oc[i];if(!o||BOT[k])return;const u=seatUid(k),lk=k==0?lkCur():(u?LOOK[u]:null),y=(u||"")+"|"+(lk?[lk.a,lk.f,lk.p?lk.p.length:0].join(","):"")+"|"+NM[k];const oa=o.querySelector(".oa");if(!oa||o.dataset.av===y)return;o.dataset.av=y;oa.innerHTML=avP(k)})};
function barAv(){try{const bar=$("bar");if(!bar)return;ordAv();[...bar.children].forEach(c=>{const k=+c.dataset.k;if(isNaN(k))return;const i=c.querySelector("i");if(!i)return;
  if(BOT[k]){scKt(c,"");scUn(c,"");const rk=rkS(k);if(rk){const y="rk|"+rk.ad;if(i.dataset.av!==y||!i.querySelector(".pfa")){i.dataset.av=y;i.classList.add("avi");i.innerHTML=rkAv(rk,30);i.onclick=e=>{e.stopPropagation();sfx("tikla");rkKart(rk)}}return}if(i.dataset.av){delete i.dataset.av;i.classList.remove("avi");i.textContent="🤖";i.onclick=null}return}
  const uid=seatUid(k);let lk=k==0?lkCur():(uid?LOOK[uid]:null);if(uid&&!LOOK[uid])looksLoad([uid]).catch(()=>{});
  const lu=uid||(k==0&&WAL&&WAL.u)||null;scUn(c,k==0&&WAL.u?WAL.eq&&WAL.eq.un:unOf(uid));scKt(c,k==0&&WAL.u?WAL.eq&&WAL.eq.kt:ktOf(uid));const key=(uid||"")+"|"+(lk?[lk.a,lk.f,lk.p?lk.p.length:0].join(","):"")+"|"+NM[k]+"|"+(lu&&window.LVL[lu]||"");
  if(i.dataset.av===key&&i.querySelector(".pfa"))return;
  i.dataset.av=key;i.classList.add("avi");i.innerHTML=avH(lk,30,NM[k])+(window.lvT?lvT(lu):"");i.onclick=uid?e=>{e.stopPropagation();sfx("tikla");miniProf(uid,NM[k])}:(k==0?async e=>{e.stopPropagation();sfx("tikla");let u=seatUid(0);if(!u){try{const ss=await SBX().session();u=ss&&ss.user.id}catch(x){__ce(x)}}if(u)miniProf(u,NM[0])}:null)})}catch(x){__ce(x)}}
LOOP(barAv,1000);
window.avPill=(n,sz)=>{const u=seatUid(n),lk=n==0?lkCur():(u?LOOK[u]:null);if(u&&!LOOK[u])looksLoad([u]).catch(()=>{});return avH(lk,sz,n==0&&M4?ME.nick||NM[0]:NM[n])};
(()=>{
const PH=["Merhaba","İyi oyunlar","Güzel hamle","Hadi bakalım","Tebrikler","Şanslıydın","Bu sefer bende","Teşekkürler"];
// tepki yüzleri data/yuz.js içindedir (tools/yuz.py), ilk gerektiğinde iner; numaralar maç iletisinde gittiği için sırası değişmez
const YA="e0 e1 e2 e3 e4 e5 f0 f1 f2 f3 f4 f10 f11 f12 f13 f14".split(" "),YU={};
const yuzU=y=>{const D=FA_D.yuz;return D&&D[y]?YU[y]||(YU[y]=anB(D[y])):""};
const yuzYuk=f=>{if(FA_D.yuz){if(f)f();return}window.FA_get("yuz",()=>{document.querySelectorAll("img.yz:not([src])").forEach(e=>{e.src=yuzU(e.dataset.y)});if(f)f()})};
const FVG=(k,i,z)=>{const y=k+(i|0);if(!YA.includes(y))return"";const u=yuzU(y);if(!u)yuzYuk();return`<img class="yz" data-y="${y}" width="${z}" height="${z}" alt="" draggable="false"${u?` src="${u}"`:""}>`};
window.CHFACE=(pk,ix,z)=>FVG("f",pk*10+ix,z);
const PKT=(k,i)=>{i=i|0;if(k==="p")return PH[i]||"";if(k==="q"){const pk=window.CHPK&&CHPK.sp[Math.floor(i/10)];return pk&&pk.t[i%10]||""}return""};
const own=id=>{try{return !!(window.WOWN&&window.WOWN(id))}catch(e){return false}};
const css=`#chb{position:fixed;left:0;top:0;z-index:62;width:max(31px,calc(34*var(--tu)));height:max(31px,calc(34*var(--tu)));border-radius:50%;border:0;background:linear-gradient(180deg,#24507f,#0b1f3b);color:#ffe6a6;display:none;align-items:center;justify-content:center;box-shadow:0 0 0 1.4px #e3b75c,0 0 0 2.6px #38210a,0 3px 8px #0008;padding:0;margin:0}#chb.on{display:flex}#chb svg{width:58%;height:58%;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
#chp{position:fixed;left:10px;top:60px;z-index:61;width:min(318px,calc(100vw - 20px));box-sizing:border-box;padding:10px;border-radius:16px;background:linear-gradient(180deg,#16314ef7,#0a1a2cf7);border:1px solid #ffd54a77;box-shadow:0 14px 34px #000b,inset 0 0 0 1px #ffffff12;color:#fff;display:none}#chp.on{display:block;animation:faPop .18s ease backwards}
#chp small{display:block;font-size:10px;font-weight:900;letter-spacing:1.4px;color:#ffd54a;margin:0 2px 6px}.chg{display:grid;grid-template-columns:1fr 1fr;gap:6px}.chg button{padding:7px 8px;border-radius:10px;border:1px solid #ffffff2e;background:#ffffff14;color:#fff;font-weight:800;font-size:12.5px;text-align:center}.chg button:active,.chf button:active{transform:scale(.95);background:#ffffff2a}.chf{display:flex;justify-content:space-between;gap:4px;margin-top:9px;padding-top:9px;border-top:1px solid #ffffff22}.chf button{flex:1;padding:3px 0;border:0;background:transparent;line-height:0;border-radius:10px}.chf img{display:block;width:38px;height:38px}.chf{overflow-x:auto;justify-content:flex-start;scrollbar-width:none}.chf button{flex:none;padding:3px 3px}.chf i{flex:none;width:1px;background:#ffffff33;margin:2px 4px}.cht{display:flex;gap:5px;overflow-x:auto;margin:0 0 7px;scrollbar-width:none}.cht button{flex:none;padding:4px 10px;border-radius:9px;border:1px solid #ffffff30;background:#ffffff10;color:#fff;font-size:11px;font-weight:800}.cht button.on{background:#ffd54a;color:#3a2a00;border-color:#ffd54a}
.chm{position:fixed;z-index:70;pointer-events:none;min-width:84px;max-width:210px;box-sizing:border-box;text-align:center;padding:5px 16px 6px;border-radius:12px;background:linear-gradient(180deg,#1d3a58f7,#0a1c30f7);border:1.5px solid var(--c);box-shadow:0 8px 22px #000a,0 0 16px color-mix(in srgb,var(--c) 55%,transparent),inset 0 0 0 1px #ffffff18;animation:chIn .32s cubic-bezier(.2,1.5,.4,1) backwards;overflow:hidden}.chm small{display:block;font-size:9.5px;font-weight:900;letter-spacing:1.3px;text-transform:uppercase;color:#fff;opacity:.75}.chm b{display:block;font-size:15px;font-weight:800;color:#fff;margin-top:1px;line-height:1.2}.chm::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 35%,#ffffff40 50%,transparent 65%);transform:translateX(-130%);animation:nts .9s .25s ease-out both}.chm.out{opacity:0;transform:translateY(-6px);transition:opacity .3s,transform .3s}@keyframes chIn{from{opacity:0;transform:translateY(-10px) scale(.7)}}
.che{--ez:calc(70*var(--tu));position:absolute;z-index:5;right:calc(6*var(--tu));top:50%;width:var(--ez);height:var(--ez);margin-top:calc(var(--ez)/-2 + 5*var(--tu));pointer-events:none}.sc[data-k="0"]>.che{right:calc(45*var(--tu))}.sc>.che.iki{translate:calc(-62*var(--tu)) 0}.sc:has(>.che~.che)>.che>b{display:none}
.che.pv{--ez:104px;position:fixed;right:auto;z-index:75;margin:-52px 0 0 -52px}
.che>b{position:absolute;right:calc(100% + 5*var(--tu));top:50%;translate:0 -50%;padding:calc(2*var(--tu)) calc(9*var(--tu)) calc(3*var(--tu));border-radius:99px;background:#07182eee;box-shadow:0 0 0 1px #e3b75c;color:#ffe9b8;font-size:max(10.5px,calc(12*var(--tu)));font-weight:800;line-height:1.25;white-space:nowrap}
.che>s{position:absolute;inset:0;border-radius:50%;border:calc(3*var(--tu,1px)) solid #ffe39a;opacity:0}.che>u{position:absolute;left:50%;top:50%;width:calc(7*var(--tu,1px));height:calc(7*var(--tu,1px));margin:calc(-3.5*var(--tu,1px));border-radius:50%;background:#ffe39a;opacity:0}
.chE{position:absolute;inset:0;will-change:transform,opacity}.chE img{display:block;width:100%;height:100%}img.yz{pointer-events:none;-webkit-user-select:none;user-select:none}img.yz:not([src]){visibility:hidden}
.chE[data-a=bounce] img{animation:fB .7s ease-in-out infinite}@keyframes fB{50%{transform:translateY(-5px) scale(1.05)}}
.chE[data-a=sway] img{animation:fS 1.2s ease-in-out infinite}@keyframes fS{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
.chE[data-a=nod] img{animation:fN 1.8s ease-in-out infinite}@keyframes fN{0%,100%{transform:rotate(-5deg) translateY(0)}50%{transform:rotate(5deg) translateY(4px)}}
.chE[data-a=pulse] img{animation:fP .55s ease-in-out infinite alternate}@keyframes fP{to{transform:scale(1.1)}}
.chE[data-a=wiggle] img{animation:fW .45s ease-in-out infinite}@keyframes fW{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg) scale(1.04)}}
.chE[data-a=tilt] img{animation:fT 2s ease-in-out infinite}@keyframes fT{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}
.chE[data-a=shiver] img{animation:fV .09s linear infinite}@keyframes fV{0%{transform:translate(-1.6px,0)}50%{transform:translate(1.6px,.6px)}100%{transform:translate(-1.6px,0)}}
.chE[data-a=shake] img{animation:fK .14s linear infinite}@keyframes fK{0%,100%{transform:translateX(-2.4px)}50%{transform:translateX(2.4px)}}
body.low .chE img{animation:none!important}`;
const st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
const b=document.createElement("button");b.id="chb";b.setAttribute("aria-label","Mesaj");b.innerHTML='<svg viewBox="0 0 24 24"><path d="M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-7l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M7.5 10.5h.01M12 10.5h.01M16.5 10.5h.01" stroke-width="2.6"/></svg>';
const p=document.createElement("div");p.id="chp";
document.body.appendChild(p);
let last=0,tab=0;const close=()=>p.classList.remove("on");
const build=()=>{const o1=p.querySelector(".cht"),o2=p.querySelector(".chf"),x1=o1?o1.scrollLeft:0,x2=o2?o2.scrollLeft:0;const sps=(window.CHPK?CHPK.sp:[]).map((x,i)=>[x,i]).filter(([x])=>own(x.id)),ems=(window.CHPK?CHPK.em:[]).map((x,i)=>[x,i]).filter(([x])=>own(x.id));
 if(tab>sps.length)tab=0;
 const tabs=sps.length?'<div class="cht">'+['Hazır'].concat(sps.map(([x])=>x.n)).map((n,i)=>`<button data-t="${i}" class="${i==tab?"on":""}">${esc(n)}</button>`).join("")+'</div>':"";
 const list=tab==0?PH.map((t,i)=>[t,"p",i]):sps[tab-1][0].t.map((t,i)=>[t,"q",sps[tab-1][1]*10+i]);
 const fs=[0,1,2,3,4,5].map(i=>`<button data-k="e" data-i="${i}" aria-label="Tepki">${FVG("e",i,34)}</button>`).join("")+ems.map(([x,pi])=>'<i></i>'+x.f.map((f,j)=>`<button data-k="f" data-i="${pi*10+j}" aria-label="Tepki">${FVG("f",pi*10+j,34)}</button>`).join("")).join("");
 p.innerHTML='<small>HIZLI MESAJ</small>'+tabs+'<div class="chg">'+list.map(([t,k,i])=>`<button data-k="${k}" data-i="${i}">${esc(t)}</button>`).join("")+'</div><div class="chf">'+fs+'</div>';
 const n1=p.querySelector(".cht"),n2=p.querySelector(".chf");if(n1){n1.scrollLeft=x1;const a=n1.querySelector(".on");if(a){const l=a.offsetLeft,r=l+a.offsetWidth;if(l<n1.scrollLeft)n1.scrollLeft=l-6;else if(r>n1.scrollLeft+n1.clientWidth)n1.scrollLeft=r-n1.clientWidth+6}}if(n2)n2.scrollLeft=x2;
 p.querySelectorAll(".cht [data-t]").forEach(x=>x.onclick=e=>{e.stopPropagation();sfx("tikla");tab=+x.dataset.t;build()});
 p.querySelectorAll(".chg [data-k],.chf [data-k]").forEach(x=>x.onclick=()=>post(x.dataset.k,+x.dataset.i))};
const place=()=>{const r=b.getBoundingClientRect(),w=p.offsetWidth,h=p.offsetHeight;p.style.left=Math.max(6,Math.min(innerWidth-w-6,r.right-w))+"px";p.style.top=Math.max(4,Math.min(innerHeight-h-4,r.bottom+8))+"px"};
b.onclick=e=>{e.stopPropagation();sfx("tikla");if(p.classList.contains("on")){close();return}build();p.classList.add("on");place()};
document.addEventListener("pointerdown",e=>{if(p.classList.contains("on")&&!p.contains(e.target)&&!b.contains(e.target))close()},true);
const post=(k,i)=>{const n=Date.now();if(n-last<1500)return;last=n;close();CHATSHOW(0,k,i);try{if(OL.on&&typeof OLH!=="undefined"&&OLH.chatSend)OLH.chatSend(k,i)}catch(e){__ce(e)}};
const seen={};
window.CHATSHOW=(s,k,i,pv)=>{try{
 const n=Date.now();if(s!==0&&seen[s]&&n-seen[s]<700)return;seen[s]=n;
 const bar=$("bar"),sc=pv?pv.el:bar&&bar.querySelector('.sc[data-k="'+s+'"]');if(!sc||!(i>=0))return;
 const col=pv?pv.c:getComputedStyle(sc).getPropertyValue("--c"),nm=String((pv?pv.n:m4n(s))||"");
 const r=sc.getBoundingClientRect();
 if(k==="p"||k==="q"){const tx=PKT(k,i);if(!tx)return;document.querySelectorAll('.chm[data-s="'+s+'"]').forEach(x=>x.remove());
  const e=document.createElement("div");e.className="chm";e.dataset.s=s;e.style.setProperty("--c",col||"#fff");e.innerHTML=`<small>${esc(nm)}</small><b>${esc(tx)}</b>`;document.body.appendChild(e);
  const w=e.offsetWidth,x0=Math.max(6,Math.min(innerWidth-w-6,r.left+r.width/2-w/2)),o=M4&&[...document.querySelectorAll(".chm:not(.out)")].find(y=>y!==e&&parseFloat(y.style.left)<x0+w+4&&parseFloat(y.style.left)+y.offsetWidth>x0-4),ot=o?parseFloat(o.style.top):0;/* yan kutudaki oyuncunun mesajıyla çakışıyorsa altına */e.style.left=x0+"px";e.style.top=(o&&ot<r.bottom+20?ot+o.offsetHeight+6:r.bottom+8)+"px";sfx("tikla");
  setTimeout(()=>{e.classList.add("out");setTimeout(()=>e.remove(),350)},2800);return}
 if(!YA.includes(k+i))return;if(!FA_D.yuz){yuzYuk(()=>{if(Date.now()-n<2500){seen[s]=0;CHATSHOW(s,k,i,pv)}});return}
 // emoji gönderenin portresinden çıkar, kendi plakasının sağına oturur (haritaya girmez); mağazada dokunulan yerde oynar
 const FA={f0:"sway",f1:"bounce",f2:"nod",f3:"bounce",f4:"wiggle",f10:"pulse",f11:"tilt",f12:"shiver",f13:"shake",f14:"pulse",e0:"bounce",e1:"nod",e2:"pulse",e3:"bounce",e4:"shake",e5:"shiver"};
 const ic=pv?sc.querySelector("img")||sc:sc.querySelector("i")||sc,ri=ic.getBoundingClientRect(),ho=pv?document.body:sc,low=document.body.classList.contains("low");
 ho.querySelectorAll(':scope>.che[data-s="'+s+'"]').forEach(x=>x.remove());
 const e=document.createElement("div");e.className="che"+(pv?" pv":ho.querySelector(":scope>.che:not(.iki)")?" iki":"");e.dataset.s=s;
 e.innerHTML="<s></s>"+(low?"":"<u></u>".repeat(8))+`<div class="chE" data-a="${FA[k+i]||"bounce"}">${FVG(k,i,64)}</div>`;
 if(pv){const[x,y]=LC(ri.left+ri.width/2,ri.top+ri.height/2);e.style.left=Math.max(50,x)+"px";e.style.top=Math.max(50,y)+"px"}
 ho.appendChild(e);
 const f=e.querySelector(".chE"),re=e.getBoundingClientRect(),[dx,dy]=pv?[0,0]:LD(ri.left+ri.width/2-re.left-re.width/2,ri.top+ri.height/2-re.top-re.height/2),B="cubic-bezier(.3,0,.4,1)",SO=2000;
 f.animate([{transform:`translate(${dx}px,${dy}px) scale(.3) rotate(-25deg)`,opacity:0,easing:"cubic-bezier(.2,.7,.4,1)"},{transform:`translate(${dx*.7}px,${dy}px) scale(.75) rotate(-12deg)`,opacity:1,offset:.22,easing:"cubic-bezier(.2,.7,.4,1)"},{transform:"translate(0,14%) scale(1.25) rotate(7deg)",opacity:1,offset:.52,easing:B},{transform:"scale(.9) rotate(-3deg)",opacity:1,offset:.76,easing:B},{transform:"none",opacity:1}],{duration:560});
 if(!pv)ic.animate([{scale:"1"},{scale:"1.2",offset:.35},{scale:"1"}],{duration:420,easing:"ease-out"});
 e.querySelector("s").animate([{transform:"scale(.7)",opacity:.95},{transform:"scale(1.75)",opacity:0}],{duration:480,delay:270,easing:"ease-out"});
 e.querySelectorAll("u").forEach((u,j)=>{const a=(j+.5)*Math.PI/4,d=re.width*(j%2?.98:.78);u.animate([{transform:`translate(${Math.cos(a)*re.width*.45}px,${Math.sin(a)*re.width*.45}px) scale(1)`,opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d}px) scale(.2)`,opacity:0}],{duration:520,delay:280,easing:"cubic-bezier(.1,.7,.3,1)"})});
 const b=e.querySelector("b");if(b)b.animate([{opacity:0,transform:"translateX(12px)"},{opacity:1,transform:"none"}],{duration:220,delay:320,fill:"backwards",easing:"ease-out"});
 e.animate([{transform:"scale(1)",opacity:1},{transform:"scale(1.14)",opacity:1,offset:.35},{transform:"scale(.2)",opacity:0}],{duration:240,delay:SO,easing:"ease-in-out",fill:"forwards"}).onfinish=()=>e.remove();
 sfx("isaret")}catch(e){__ce(e)}};
let CHS=null;const posB=()=>{try{if(!CHS||!CHS.isConnected)return;const r=CHS.getBoundingClientRect(),z=b.offsetWidth||34,x=Math.round(Math.max(4,r.right-z-r.height*.16)),y=Math.round(r.top+(r.height-z)/2);b.style.left=x+"px";b.style.top=y+"px";if(p.classList.contains("on"))place()}catch(e){__ce(e)}};
const vis=()=>{if(!b.classList.contains("on")&&!p.classList.contains("on")&&$("menu").style.display==="flex")return;let vok=false;try{
 const bar=$("bar"),mn=$("menu");let sc0=null,ol=false,tut=false;
 try{sc0=bar&&(bar.querySelector('[data-k="0"]')||bar.firstElementChild)}catch(e){__ce(e)}
 try{ol=!!OL.on}catch(e){__ce(e)}
 try{tut=!!(typeof TUT!=="undefined"&&TUT.on)}catch(e){__ce(e)}
 const mh=!mn||getComputedStyle(mn).display==="none";
 vok=mh&&!!sc0&&!(tut&&!ol);
 if(!b.isConnected)document.body.appendChild(b);
 const qq=$("q"),qv=!!qq&&getComputedStyle(qq).display!=="none";
 if(qv||document.querySelector(".jsel"))vok=false;if(vok){if(qv){}else{const r=sc0.getBoundingClientRect();if(r.width<40||r.height<20||r.bottom<0||r.top>innerHeight)vok=false;else{CHS=sc0;posB()}}}
}catch(e){vok=false}
 b.classList.toggle("on",vok);if(!vok)close();else if(!YU.i){YU.i=1;yuzYuk()}};
vis();LOOP(vis,250);{let until=0,run=false;const f=()=>{if(b.classList.contains("on"))posB();if(performance.now()<until)window.requestAnimationFrame(f);else run=false};window.__chTrack=ms=>{until=Math.max(until,performance.now()+ms);if(!run){run=true;window.requestAnimationFrame(f)}}}
})();
/* Oda sahibi gitti. Yeni sahibi sunucu belirler: çıkan sahibin yerine hemen, sesi kesilenin yerine 9 sn sonra isteyen üyeye verir.
   DVR: sunucudaki bilgi her değiştiğinde ve 1,5 sn'de bir sorulur. Üyeler aynı anda istemesin diye numara sırasıyla dener. */
let DVR=null;
function migrate(){
 if(MIG)return;MIG=true;clearInterval(hello);const R=room,eski=hostPeer||R.sahip(),G=OL.G,K=M4ON?4:3,o0=(K-G)%K,ad=String(NM[o0]||"Oyuncu");hostPeer=null;R.ot=Math.random().toString(36).slice(2,10);/* yeni sahip bizi yeniden bağlanan sayar, oyunun hâlini baştan yollar */
 RNK[o0]=ad;if(!M4ON||!elim[o0]){NM[o0]=bnm(o0);BOT[o0]=true}renderOrd();barNm();const tes=HTS||(R.uye(eski)||{}).t;HTS=0;note("📡",ad.toLocaleUpperCase("tr")+(tes?" TESLİM OLDU":" AYRILDI"),"Oyun devrediliyor","#8a8f98",2400);
 const t0=performance.now(),sira=R.hal.uye.filter(u=>u.d=="var"&&String(u.n)!==eski).findIndex(u=>String(u.n)===R.peer);let son=0,ol=0;
 DVR=()=>{if(room!==R||!OL.g||hostPeer){clearInterval(hello);DVR=null;return}
  if(R.ev()){clearInterval(hello);DVR=null;const g=performance.now()-t0;window.setTimeout(()=>{if(room===R&&OL.g&&!hostPeer)becomeHost()},Math.max(0,900-g));return}
  const g=performance.now()-t0;if(g>45000){clearInterval(hello);sessSet(null);dropRoom();abortGame();return odaYok("Oda sahibiyle bağlantı kurulamadı.")}
  if(R.sahip()!==eski||g-ol>4500){ol=g;selam()}
  if(R.sahip()===eski&&g>=Math.max(0,sira)*2500&&g-son>=1400){son=g;R.devral().then(()=>DVR&&DVR())}};
 hello=setInterval(()=>DVR&&DVR(),1500);DVR()}
// devralan kişi maç sayılarını son durum bilgisinden alır
function stGeri(){stR();try{const g=window.STG;if(Array.isArray(g)&&g.length==STS.length)STS=STS.map((x,i)=>Object.assign(x,g[i]))}catch(e){__ce(e)}}
// devralan: daha önce çıkmış oyuncunun adı odanın üye listesinden okunur (o koltukta artık botun adı yazar)
const uyAd=(u,y)=>{const x=room.hal.uye.find(x=>x.u===u);return String(x&&x.ad||y)};
function becomeHost(){
 if(!room||!OL.g||hostPeer)return;clearInterval(hello);JSD=document.querySelector(".jsel")?1:0;jsClose();
 if(window.__DF0==null)window.__DF0=DF;if(window.__BJ0==null)window.__BJ0=BJ;[DF,BJ]=GZB;
 if(M4ON){const G=OL.G,o0=(4-G)%4;subs.forEach(u=>{try{u()}catch(e){__ce(e)}});
  OL.g=false;OL.G=0;OL.on=true;OL.st=false;OL.rem=[null,null,null,null];MIG=false;
  H={code:room.kod,mode:4,pw:SESS?SESS.pw:"",need:3,slots:{1:null,2:null,3:null},started:true,auto:OL.auto,gone:{},pm:GPM?GPM.slice():[0,1,2]};
  [1,2,3].forEach(i=>{if(GU[i]){H.gone[GU[i]]={s:i,nick:i==o0?(RNK[o0]||"Oyuncu"):BOT[i]?uyAd(GU[i],NM[i]):String(NM[i]),el:elim[i]?1:0,at:Date.now()+(i==o0?0:5000)};if(i!=o0&&!BOT[i]&&!elim[i]){RNK[i]=NM[i];NM[i]=bnm(i);BOT[i]=true}}});barNm();
  hostDinle();
  stGeri();GID++;if(!jkRest())JK=JK0();TRP=trpRest();DBL2=[null,null,null,null];KUMA=[0,0,0,0];BRG=[0,0,0,0];DBX=null;KUM=null;CJ=0;ARM=[0,0,0,0];GCJ=1;BT=[0,0,0,0];SHD=[0,0,0,0];NOJ=0;EXPP=null;asked=[];nasked=[];busy=false;stopSel();clearInterval(window.QI);stopTick();
  document.querySelectorAll(".ovl,.atm,.atr,#pst,.fly").forEach(e=>e.remove());$("q").style.display="none";clr();showBn(null);
  puanYaz();renderOrd();draw();startResync();note("📡","OYUN SENDE","Oyuna devam ediyorsun","#3fb950",2600);gt(devral,2200);return}
 const G=OL.G,o0=(3-G)%3,ot=3-o0,mode=GMODE||2;
 subs.forEach(u=>{try{u()}catch(e){__ce(e)}});
 OL.g=false;OL.G=0;OL.on=true;OL.st=false;OL.rem=[null,null,null];MIG=false;
 H={code:room.kod,mode,pw:SESS?SESS.pw:"",need:mode==2?1:2,slots:{1:null,2:null},started:true,auto:OL.auto,gone:{},pm:GPM?[0,1,2].map(i=>GPM[(i+G)%3]):[0,1,2]};
 if(GU[o0])H.gone[GU[o0]]={s:o0,nick:RNK[o0]||String(NM[o0]).replace(/ \(Bot\)$/,""),at:Date.now()};
 if(GU[ot]&&!BOT[ot]){const nk=String(NM[ot]).replace(/ \(Bot\)$/,"");H.gone[GU[ot]]={s:ot,nick:nk,at:Date.now()+5000};BOT[ot]=true;RNK[ot]=nk;NM[ot]=bnm(ot);barNm()}
 else if(GU[ot])H.gone[GU[ot]]={s:ot,nick:uyAd(GU[ot],NM[ot]),at:Date.now()};/* önceden çıkmıştı, yerinde bot var: kupa bildiriminde yer alır */
 hostDinle();
 stGeri();GID++;if(!jkRest()){JK=JK0();JK[0]=jkArr(JLD());RS().forEach(p=>{if((BJ||M4)&&!(OL.on&&OL.rem&&OL.rem[p]))JK[p]=jkArr({mc:rnd([0,2,4]).slice(0,3),num:rnd(JNM.filter(k=>k!=18)).slice(0,2),map:[11]})})}TRP=trpRest();DBL2=[null,null,null,null];KUMA=[0,0,0,0];BRG=[0,0,0,0];DBX=null;KUM=null;CJ=0;ARM=[0,0,0,0];GCJ=1;BT=[0,0,0,0];SHD=[0,0,0,0];NOJ=0;EXPP=null;asked=[];nasked=[];busy=false;stopSel();clearInterval(window.QI);stopTick();
 document.querySelectorAll(".ovl,.atm,.atr,#pst,.fly").forEach(e=>e.remove());$("q").style.display="none";clr();showBn(null);
 puanYaz();renderOrd();draw();startResync();
 note("📡","OYUN SENDE","Oda sahibi olarak devam ediyorsun","#3fb950",2600);
 gt(devral,2200)}
function hostGone(){if(RV&&rvE())return rvOff((M4ON?4:3)-OL.G);if(OL.g&&OL.st&&ME.id&&GU&&GU.some(Boolean)&&room)return migrate();const rq=OL.auto&&!OL.st;sessSet(null);dropRoom();abortGame();OL.auto=false;OL.st=false;if(rq&&ME.id)return quickMatch(QM4);const b=shell("Online","",bosD(BOI.ag,"Oda Kapandı","Oda sahibi odadan ayrıldı.")+btn("‹","Menüye Dön"));wire(b,[back])}
const ans=(id,v,ms)=>{if(room)room.emit("m",{t:"a",id,v,ms,s:++seq}).catch(()=>{})};
let GV={df:1,bj:0};
// konuk: odanın bot seviyesi ve bot jokeri; oyun devralınınca kendi ayarının yerine bunlar kullanılır
let GZB=[1,0];
let GTM=null;
function waitScreen(names,mode){if(mode==4)tkAnlat();if(mode==4&&GTM&&!OL.auto)return waitTeams(names);const vt=mode==2&&!OL.auto,L=(names||[]).slice(0,mode==3?3:mode==4?4:2),nf=L.filter(Boolean).length,SL=L.map((x,i)=>x?{n:i==OL.G?"Sen":x,n0:x,me:i==OL.G,u:LBU[i],t:i==0&&!OL.auto?"Oda sahibi":""}:null).concat(mode==2?[{n:"Bot",bot:1}]:[]),pl=snR(SL,OL.auto?"Bağlanıyor":"Bekleniyor"),b=rshell(OL.auto?"Oyuncular Bağlanıyor":"Odadaki Oyuncular","",(OL.auto||!SESS?`${pl}`:`<div class="rg"><div>${rCode(SESS.c,SESS.pw,"Arkadaşlarını bu kodla çağırabilirsin")}</div><div>${pl}`)+`${vt?`<div class="sr"><span>Bot zorluğu</span><div class="seg" id="gdf">${["Kolay","Orta","Zor"].map((n,i)=>`<button data-i="${i}" class="${i==GV.df?"on":""}">${n}</button>`).join("")}</div></div><div class="sr"><span>Bot joker kullansın</span><div class="seg" id="gbj">${["Hayır","Evet"].map((n,i)=>`<button data-j="${i}" class="${i==GV.bj?"on":""}">${n}</button>`).join("")}</div></div>`:""}<div class="rwt"><i class="rsp"></i><span>${OL.auto?"Oyun kendiliğinden başlayacak":"Oda sahibinin oyunu başlatması bekleniyor"}</span></div>${OL.auto||!SESS?"":"</div></div>"}${btn("‹",OL.auto?"Ayrıl":"Odadan Ayrıl")}`);
 snLk(SL);const sv=()=>{try{room&&room.emit("m",{t:"vote",df:GV.df,bj:GV.bj,s:++seq}).catch(()=>{})}catch(e){__ce(e)}};
 b.querySelectorAll("#gdf button,#gbj button").forEach(x=>x.onclick=()=>{sfx("tikla");if(x.dataset.j!=null)GV.bj=+x.dataset.j;else GV.df=+x.dataset.i;b.querySelectorAll("#gdf button").forEach(y=>y.classList.toggle("on",+y.dataset.i===GV.df));b.querySelectorAll("#gbj button").forEach(y=>y.classList.toggle("on",+y.dataset.j===GV.bj));sv()});
 wire(b,[back])}
function waitTeams(names){const P=[],G=OL.G;[0,1,2,3].forEach(i=>{if(names[i]&&GTM[i]!=null)P.push([names[i],GTM[i],i==G,LBU[i]])});const mine=GTM[G],tm=`${tmHtml(P,mine,false)}<div class="rwt"><i class="rsp"></i><span>Oda sahibinin oyunu başlatması bekleniyor</span></div>`,b=rshell("Odadaki Oyuncular","Takım Savaşı",(SESS?`<div class="rg"><div>${rCode(SESS.c,SESS.pw,"Arkadaşlarını bu kodla çağırabilirsin")}</div><div>${tm}</div></div>`:tm)+btn("‹","Odadan Ayrıl"));
 b.querySelectorAll(".tmc").forEach(c=>c.onclick=()=>{const t=+c.dataset.t;if(mine===t||P.filter(x=>x[1]===t).length>=2){sfx("no");return}sfx("tikla");try{room&&room.emit("m",{t:"team",x:t,s:++seq}).catch(()=>{})}catch(e){__ce(e)}});
 wire(b,[back])}
const voteRes=(a,b,n)=>{const c=Array(n).fill(0);c[a]++;c[b]++;const m=Math.max(...c),t=c.map((x,i)=>x==m?i:-1).filter(i=>i>=0);return{v:t[Math.random()*t.length|0],a,b,t:t.length>1?t:null}};
function voteFx(vr,me){let tot=3000;try{const LB={d:["Kolay","Orta","Zor"],b:["Hayır","Evet"]},TT={d:"Bot zorluğu",b:"Bot joker kullansın"},nm=i=>i==me?"Sen":String(vr.n&&vr.n[i]||"Oyuncu").replace(/[&<>"']/g,"").slice(0,12),e=document.createElement("div");e.className="ovl vfx";
 const row=k=>`<div class="vfr" data-k="${k}"><small>${TT[k]}</small><div class="vfv"><span data-i="0">${nm(0)}<b>${LB[k][vr[k].a]}</b></span><span data-i="1">${nm(1)}<b>${LB[k][vr[k].b]}</b></span></div><div class="vfo"><i class="wt">· · ·</i></div><em>&nbsp;</em></div>`;
 e.innerHTML=`<div class="vfc"><h4>OYLAMA</h4>${row("d")}${row("b")}</div>`;document.body.appendChild(e);sfx("isaret");
 const dur=r=>r.t?4300:2800;let t0=400;
 ["d","b"].forEach(k=>{const r=vr[k],q=x=>e.querySelector('.vfr[data-k="'+k+'"] '+x),rw=q("")||e.querySelector('.vfr[data-k="'+k+'"]'),el=q(".vfo i"),em=q("em"),a=t0;
  gt(()=>{if(!e.isConnected)return;rw.classList.add("on");sfx("tikla")},a);
  gt(()=>{if(!e.isConnected)return;q('.vfv span[data-i="0"]').classList.add("on");sfx("tikla")},a+400);
  gt(()=>{if(!e.isConnected)return;q('.vfv span[data-i="1"]').classList.add("on");sfx("tikla")},a+800);
  gt(()=>{if(!e.isConnected)return;em.textContent="Oylar sayılıyor…";sfx("tik_tak")},a+1300);
  if(!r.t)gt(()=>{if(!e.isConnected)return;el.className="fin";el.textContent=LB[k][r.v];em.textContent="Çoğunluk kararı";sfx("ok")},a+1900);
  else{gt(()=>{if(!e.isConnected)return;em.textContent="Eşitlik! Kura çekiliyor…";sfx("tik_tak")},a+1700);
   gt(()=>{let i=0,d=100;const tk=()=>{if(!el.isConnected)return;if(d<330){el.textContent=LB[k][r.t[i++%r.t.length]];sfx("tik_tak");d*=1.17;gt(tk,d)}else{el.className="fin";el.textContent=LB[k][r.v];em.textContent="Kura sonucu";sfx("ok")}};tk()},a+2100)}
  t0+=dur(r)});
 tot=t0+1500;gt(()=>{e.classList.add("out");gt(()=>e.remove(),400)},tot-400)}catch(x){__ce(x)}return tot}
let RSM=false,MKU=0,GU=[null,null,null],GPM=null,GMODE=2,MIG=false,RJT=0;
function jkRest(){const g=window.GJK;if(!Array.isArray(g))return false;JK=JK0();g.forEach((a,i)=>{if(Array.isArray(a)&&JK[i])JK[i]=a.slice(0,19)});return true}
function trpRest(){const t={};(window.GTP||[]).forEach(x=>{if(Array.isArray(x))t[x[0]]=x[1]});return t}
function rejoin(c,pw){if(!c||Date.now()-RJT<15000)return;RJT=Date.now();Object.keys(PEND).forEach(id=>{clearTimeout(PEND[id].tm);delete PEND[id]});dropRoom(1);abortGame();joinRoom(c,pw||"",1)}
/* Bölge el değiştiren kopya, konuğun soru ya da sonuç ekranı hâlâ açıkken gelirse ekran kapanana dek (en çok 1,8 sn) bekler;
   arkasından gelenler de sırayla bekler ki harita ekran kapanmadan boyanmasın */
let HLD=[],HLT=0;
/* sonuç ekranı açıkken bekleyen iletiler: haritayı ya da puanı değiştiren kopya ve haritada oynayan sahneler */
const HLS=["savunAn","castleFall","atkMark","sonAn","siraEkr","kaleGel","elim","showEnd","note"],
 hldMi=d=>{const k=!qAc()&&QKP==2,n=k||qSon();if(!k&&!qAc())return false;const a=d.a||[],s=a[0];if(d.t!="snap")return HLS.includes(d.t)&&n;if(!s||!Array.isArray(s.R))return false;
  return s.R.some((x,k)=>RG[k]&&x[0]!==RG[k].o)||n&&(s.R.some((x,k)=>RG[k]&&(x[3]!==(RG[k].v||0)||x[2]!==(RG[k].hp||0)))||Array.isArray(s.bonus)&&s.bonus.some((x,k)=>x!==bonus[k]))};
function hldGo(){if(HLT)return;HLT=1;const r=room;harAc(z=>{HLT=0;const l=HLD;HLD=[];if(OL.g&&room&&r===room)l.forEach(m=>{m.data.__h=z?1:0;guestMsg(m)})},1)}
// ev sahibinden gelen maç sayıları: yalnızca sayı ve evet/hayır
const sySay=o=>{if(!o||typeof o!="object")return null;const r={};Object.keys(o).forEach(k=>{r[k]=typeof o[k]=="boolean"?o[k]:Math.max(0,Math.min(1e6,+o[k]||0))});return r};
function guestMsg(m){
 const d=m.data;if(!d)return;
 if(!room||m.peer!==room.sahip())return;/* yalnızca sunucunun bildirdiği oda sahibi */
 if(d.t=="hi"){selam();return}
 if(d.t=="hbye"){if(hostPeer){HTS=d.tes?1:0;hostGone();HTS=0}return}/* oda sahibi çıktı: oyun beklemeden devredilir */
 if(!hostPeer){if(d.t=="deny"){const w=String(d.why||"Katılamadın.").slice(0,160),o=OL.auto||RSM;clearInterval(hello);sessSet(null);dropRoom();return o?odaYok(w):joinScreen(w)}
  if(d.t!="welcome")return;if(d.v!==VER){clearInterval(hello);sessSet(null);dropRoom();return joinScreen(surMsg(d.v))}MIG=false;DVR=null;GMODE=d.mode||2;M4ON=GMODE==4;hostPeer=m.peer;clearInterval(hello);OL.G=d.slot;OL.g=true;OL.on=true;if(SESS)sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()});if(OL.auto)odaDinle(hostPeer);waitScreen([]);return}
 LAN=0;if(d.t=="la"||d.t=="welcome"||d.t=="deny")return;
 // oda sahibi bu telefonu maçta saymıyorsa (bağlantı kopmuş, yerine bot geçmiş) yeniden katılınır
 if(d.t=="hb"){if(d.yok){if(RV&&rvE())rvOff();else if(OL.st&&SESS)rejoin(SESS.c,SESS.pw)}return}
 const a=d.a||[];
 if(d.t=="mbit"){HLD=[];macKes();showBn(null);rakKart(a);return}/* maç erken bitti: açık soru ve bekleyen sahneler beklenmez */
 {const w=MKU-performance.now();if(w>0&&!d.__d&&["ask","sq","watch","duel","sqn","sj","bk"].includes(d.t)){d.__d=1;window.setTimeout(()=>guestMsg(m),w+30);return}}
 if(!d.__h&&(HLD.length||hldMi(d))){HLD.push(m);hldGo();return}
 switch(d.t){
  case"lobby":OL.auto=!!d.auto;LBU=(Array.isArray(d.u)?d.u:[]).slice(0,4).map(x=>/^[\w-]{6,60}$/.test(String(x||""))?String(x):null);if(d.pc)TMP=d.pc;GTM=d.tm||null;if(menu().style.display!="none")waitScreen(d.names,d.mode);break;case"vfx":voteFx(a[0],1);break;
  case"chat":if(window.CHATSHOW&&/^[peqf]$/.test(a[1]))CHATSHOW(+a[0],a[1],+a[2]);break;
  case"rvs":rvMsg(a);break;
  // oda sahibi sonraki adım için bekliyor: harita bu ekranda görünür olunca haber verilir
  case"bk":{const f=()=>{if(room&&OL.g)room.emit("m",{t:"hz",n:d.n,s:++seq}).catch(()=>{})};d.h?harAc(f,1):f();break}
  case"mres":MRS=a;break;
  case"msum":SUMD=Array.isArray(a[0])?a[0].map(sySay):null;try{const m=GMS=SUMD?SUMD[0]:a[1]?sySay(a[1]):null;if(m)dlRecord(m,SUMD?m.sc>=Math.max(SUMD[0].sc,SUMD[1].sc,SUMD[2].sc):!!m.w),dlToast()}catch(e){__ce(e)}break;
  case"init":mirrorInit(a[0]);break;
  case"snap":applySnap(a[0]);break;
  case"nm":NM=a[0];BOT=a[1];if(M4&&Array.isArray(a[2])&&a[2].length==4)GU=a[2].slice();renderOrd();barNm();lastJ="";break;
  case"note":note(a[0],a[1],a[2],a[3],a[4]);break;
  case"atkAnim":MKU=performance.now()+1550;atkAnim(a[0],a[1],()=>{});break;case"savunAn":savunAn(a[0]);break;case"sonAn":sonAn();break;
  case"atkMark":MKU=performance.now()+1450;atkMark(a[0],a[1],()=>{},a[2]);break;
  case"selw":if(a[0]==null){if(SPECSEL)stopSel()}else{selTimer(a[1],m4n(a[0]),a[0]);specHl(a[2],a[0],a[3])}break;
  case"spl":specBot(a[1],a[0],a[2]);break;
  case"sqn":specN(a[0],a[1],a[2]);break;
  case"sx":specExt();break;
  case"castleFall":castleFall(a[0],a[1],a[2],a[3],()=>{});break;
  case"timeUp":sfx("sure_doldu");timeUp();break;
  case"warStart":warStart();break;case"siraGir":siraGir();break;case"siraEkr":siraEkr(a[0],a[1]);break;case"kaleGel":kaleGel(a[0]);break;
  case"showEnd":try{if(MRS&&mresOk(MRS,a))kupaReport(MRS[0],MRS[1],MRS[2])}catch(e){__ce(e)}MRS=null;sessSet(null);sfx(a[0]==0&&!a[2]?"win":"lose");showEnd(a[0],a[1],a[2],a[3]);break;
  case"elim":GEL=a&&a[0]?sySay(a[0]):null;elimScreen(()=>{});break;
  case"sfx":sfx(a[0]);break;
  case"watch":watchMC(a[0],a[1],a[2],a[3],a[4],a[5],()=>{});break;
  case"exq":exqDraw(a[0],a[1]);break;
  case"rank":showRank(a[0],a[1],()=>{},a[2]);break;
  case"duel":showDuel(a[0],a[1],a[2],a[3],a[4],a[5],a[6],()=>{},a[7]);break;
  case"bn":showBn(a[0]);break;
  case"ps":psShow(a[0]);break;
  case"sq":specQ(a[0],a[1],a[2],a[3]);break;
  case"jkBadge":jkBadge(a[0],a[1],a[2]);break;
  case"goldAnim":goldAnim(a[0]);break;
  case"duelCue":duelCue(a[0],Array.isArray(a[1])?a[1].slice(0,4).map(x=>x|0):null);break;
  case"sj":specJ(a[0],a[1]);break;case"jr":if(d.id===SORU)window.JRF&&JRF(d.k|0,d.x);break;case"qsw":window.QSWAP&&QSWAP(a[0]);break;case"spy":window.SPYF&&SPYF(a[0],a[1]);break;case"sab":window.NUMSAB&&NUMSAB();break;case"jsel":jsOpen({T:a[0]||60000,t0:Date.now(),onReady:jl=>{OLH.jlSend(jl);gmjYaz(jkArr(jl))}});break;case"jrd":jsPaintRd(a[0]);break;case"arma":armOku(a[0]);jsArma();armPan();break;case"hd":if(turn==0&&!busy)hdGos(a[0]|0);break;case"jgo":jsClose();girShow();break;
  case"sqe":specE(a[0],a[1]);break;
  case"rv":if(a[0]&&Array.isArray(a[0].picks))window.RVL?window.RVL(a[0]):window.RVG&&window.RVG(a[0]);break;
  case"ask":onAsk(d);break}}
// ev sahibinden gelen arma listesi: dört tam sayı, -1 henüz seçilmedi
const armOku=a=>{if(Array.isArray(a)&&a.length==4)ARMA=a.map(x=>Number.isInteger(x)&&x>=0&&x<ARS.length?x:-1)};
function onAsk(d){
 if(d.k=="sel"){turn=0;busy=false;SELID=d.id;SELM=d.mode||"";CJQ=d.mode!="exp"?1:0;CURSEL=d.list;GBR=d.br||[];if(d.mode=="atk")GMJ[17]=GBR.length?1:0;hl(d.list);selTimer();if(room)room.emit("m",{t:"gr",id:d.id,s:++seq}).catch(()=>{})}
 else if(d.k=="cat"){busy=true;CURSEL=null;GCJ=0;CJ=0;cjHide();catPick(c=>ans(d.id,c),10000)}
 else if(d.k=="mc"||d.k=="num"){busy=true;CURSEL=null;SORU=d.id;const yol=o=>{if(room)room.emit("m",Object.assign({id:d.id,s:++seq},o)).catch(()=>{})},J={av:d.jk||[0,0,0,0,0,0,0],uz:1,on:d.on|0,send:k=>yol({t:"jk",k})};
  if(d.k=="mc")askMC(d.tt,d.q,ok=>{mstAdd(!!ok)/* kategori ustalığı: oda sahibi yalnızca kendi cevabını sayar, konuk kendininkini burada sayar */;yol({t:"a"})},null,(ok,c)=>yol({t:"pk",c}),!!d.dfr,J,d.vs||null);
  else askNum(d.tt,(v,ms,v2)=>yol({t:"a",v,v2}),J,d.vs||null);yol({t:"gr"})}}
let SORU=0;
// konuk: menü ya da maç sonu ekranı bulutların altında kapanır (d.jk: süren maça dönüş)
function bulMenu(d){const m=$("menu");if(m.style.display=="none"&&"jk" in d)return;bulKap(()=>{m.style.display="none"})}
function mirrorInit(d){GZB=[[0,1,2].includes(d.df)?d.df:1,d.bj===1?1:0];M4=M4ON=!!d.m4;if(d.G!=null)OL.G=d.G;setMap(M4?20:18);document.body.classList.toggle("t4",M4);RV=null;rvClr();if(SESS)sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()});macSil();yikYuk();document.body.classList.add("ing");macVakit();gmjYaz(d.jk||jkArr(JLD()));JK=JK0();window.GJK=null;window.GTP=null;GTRP=new Set(d.trp||[]);JMODE=null;KARM=0;DSEL=null;jsClose();CJ=0;OL.st=true;SUMD=null;GMS=null;MRS=null;GU=d.u||[null,null,null];if(d.mid){OL.mid=d.mid;mjoin(d.mid,GU)}GPM=d.pm;RPQ.length=0;GID++;showBn(null);$("bar").innerHTML="";document.body.classList.remove("endd");document.querySelectorAll(".ovl,.atm,.atr,#pst").forEach(e=>e.remove());
 const LP_=(window.PMN&&window.PMN.length>=3)?window.PMN.slice():(window.__LPM||[0,1,2]);window.__LPM=LP_;window.PMN=null;if(M4)TON=Array.isArray(d.ton)&&d.ton.length==4?d.ton.map(x=>x?1:0):[0,0,1,1];ARMA=[-1,-1,-1,-1];armOku(d.arma);renkKur(LP_);NM=d.nm.map((n,i)=>i?String(n==null?"Oyuncu":n):"Sen");BOT=d.bot.map(x=>!!x);
 stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll(".fly").forEach(e=>e.remove());macMus();bulMenu(d);
 prevSc=NM.map(()=>0);lr=-1;SH=NM.map(()=>0);TK=[];RG.forEach(r=>{r.o=-1;r.cap=false;r.v=0;r.hp=0;r.ruin=-1;r.km=0;r.sh=0;r.hz=0});elim=NM.map(()=>false);bonus=NM.map(()=>0);GOLD=0;sg="";
 ord=d.ord;renderOrd();oi=0;ph="setup";round=1;busy=true;asked=[];nasked=[];$("q").style.display="none";CURSEL=null;lastJ="";draw0()}
function applySnap(d){const j=JSON.stringify(d);if(j===lastJ)return;lastJ=j;const swk=(SPECSEL?d.oi===oi:CURSEL&&!busy/* kendi seçimi sürerken gelen harita bilgisi sayacı ve seçilebilir bölgeleri kapatmaz */)&&d.ph===ph&&d.turn===turn?1:0;try{if(d.st&&d.st.length==(M4?4:3))window.STG=d.st}catch(e){__ce(e)}const old=RG.map(r=>r.o);
 if(d.turn!=0)cjHide();const phO=ph;ph=d.ph;round=d.round;oi=d.oi;turn=d.turn;ord=d.ord;elim=d.elim;bonus=d.bonus;if(d.ar)armOku(d.ar);armPan();lr=d.lr;if(d.jk)window.GJK=d.jk;if(d.trp)window.GTP=d.trp;{const x=Array.isArray(d.dn)?d.dn:[0,-1,0];TDN=x[0]|0;TDK=x[1]==null?-1:x[1]|0;RB0=x[2]|0}
 RG.forEach((r,k)=>{const x=d.R[k];r.o=x[0];r.cap=!!x[1];r.hp=x[2];r.v=x[3];r.ruin=x[4];r.km=x[5]?1:0;r.sh=x[6]?1:0;r.hz=x[7]?1:0});
 SWK=swk;try{draw()}finally{SWK=0}
 // başkenti düşenin öteki bölgeleri: fetih işareti yalnızca kalenin kendi toprağında çıkar, diğerleri sırayla renk değiştirir (kayipAn)
 const kyp={};RG.forEach((r,k)=>{const p=old[k];if(r.o==p||r.o<0)return;if(p>=0&&phO=="war"&&elim[p]&&r.ruin!==p)(kyp[p]=kyp[p]||[]).push(k);else fxTake(k,p,phO)});
 Object.keys(kyp).forEach(p=>{const m=RG.findIndex(r=>r.ruin===+p);kayipAn(m<0?kyp[p][0]:m,kyp[p],+p)});
 if(CURSEL&&!busy)hl(mjSel())}
// ---------- admin ----------
function showRq(o,x){const e=document.createElement("div");e.className="cfm";const opts=x&&x.w?[x.a].concat(x.w):null,notes=(o.notes||[]).filter(z=>z.t);
 e.innerHTML=`<div class="cfb rq"><div class="rqt">${esc(o.q)}</div>${opts?`<div class="rqa">${opts.map((t,n)=>`<div class="${n==0?"ok":""}"><em>${"ABCD"[n]}</em><span>${esc(t)}</span>${n==0?"<i>✔ doğru</i>":""}</div>`).join("")}</div>`:`<div class="rqn"><small>DOĞRU CEVAP</small><b>${x?esc(Number(x.a).toLocaleString("tr-TR",{useGrouping:false})):"?"}</b></div>`}<div class="rqs"><b>${o.n.length} bildirim</b>${notes.length?notes.map(z=>`<p><u>${esc(z.n)}:</u> ${esc(z.t)}</p>`).join(""):"<p>Açıklama yazılmamış</p>"}</div><div class="tbn"><button class="sk">Kapat</button></div></div>`;document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()}}
function resolveDlg(o,del){const e=document.createElement("div");e.className="cfm";const q=String(o.q||"").slice(0,110),T1=`Bildirdiğin soru incelendi ve sorun giderildi: “${q}” Katkın için teşekkürler!`,T2=`Bildirdiğin soru incelendi; soruda bir hata bulunamadı: “${q}” Yine de bildirdiğin için teşekkürler!`,can=!!(SBX()&&SBX().msgSend&&o.uids.length);
 e.innerHTML=`<div class="cfb" style="text-align:left"><b>Çözüldü olarak işaretle</b>${can?`<p style="margin:6px 0;font-size:13px;opacity:.85">${new Set(o.uids).size} oyuncuya geliştirici mesajı gidecek. Mesajı değiştirebilirsin.</p><div class="tbn" style="justify-content:flex-start;gap:6px;margin:4px 0"><button class="c1">Düzeltildi</button><button class="c2">Hata yok</button></div><textarea class="in" id="rmsg" maxlength="400" rows="4" style="width:100%;box-sizing:border-box;resize:none;font:inherit;font-size:14px"></textarea>`:`<p style="margin:6px 0;font-size:13px;opacity:.85">Bildirenlere mesaj gönderilemiyor, sadece silinecek.</p>`}<div class="tbn" style="margin-top:8px">${can?'<button class="go">Mesajı gönder ve sil</button>':""}<button class="nm">Mesajsız sil</button><button class="sk">Vazgeç</button></div></div>`;document.body.appendChild(e);const ta=e.querySelector("#rmsg");if(ta)ta.value=T1;
 const c1=e.querySelector(".c1"),c2=e.querySelector(".c2");if(c1)c1.onclick=()=>{sfx("tikla");ta.value=T1};if(c2)c2.onclick=()=>{sfx("tikla");ta.value=T2};
 e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector(".nm").onclick=()=>{sfx("tikla");e.remove();del()};
 const go=e.querySelector(".go");if(go)go.onclick=async()=>{const t=ta.value.trim();if(!t)return;go.disabled=true;try{await SBX().msgSend(o.uids,t)}catch(x){go.disabled=false;toast("Mesaj gönderilemedi (SQL çalıştırıldı mı?)");return}sfx("tikla");e.remove();del()}}
const NTN=[["f","Geri bildirim"],["e","Hata"],["r","Sorular"],["l","Beğeni"],["t","Tekrar"]],ntabs=a=>`<div class="ntb">${NTN.map(([k,n])=>`<button data-t="${k}" class="${a==k?"on":""}">${n}${k=="e"&&ERRN?`<i class="bdg">${ERRN}</i>`:k=="r"&&ADMN?`<i class="bdg">${ADMN}</i>`:""}</button>`).join("")}</div>`,ntw=()=>document.querySelectorAll("#menu .ntb button").forEach(x=>x.onclick=()=>{if(x.classList.contains("on"))return;sfx("tikla");CLS();({f:feedbackPanel,e:errPanel,r:reportsPanel,l:()=>likesPanel(),t:()=>likesPanel(1)})[x.dataset.t]()});
function reportsPanel(){
 const b=shell("Bildirimler","Yükleniyor…",`${ntabs("r")}<div class="pl" id="rl"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);
 wire(b,[()=>{CLS();adminHub()}]);ntw();
 const BM=new Map(BANK.mc.concat(BANK.num).map(x=>[x.i,x]));let docs=[];
 const draw=()=>{const rl=$("rl");if(!rl)return;const g=new Map();docs.forEach(d=>{const i=d.i;let o=g.get(i);if(!o)g.set(i,o={i,q:d.q,n:[],ts:0,ids:[],uids:[]});if(d.u)o.uids.push(d.u);o.n.push(d.n||"?");o.ids.push(d.id);(o.notes=o.notes||[]).push({n:d.n||"?",t:d.note||""});o.ts=Math.max(o.ts,d.ts||0)});
  const L=[...g.values()].sort((a,c)=>c.n.length-a.n.length||c.ts-a.ts);
  if(!L.length){rl.innerHTML='<div class="pr2"><b>Henüz bildirilen soru yok</b></div>';return}
  rl.innerHTML="";L.forEach(o=>{const x=BM.get(o.i),row=document.createElement("div");row.className="pr2";row.style.flexWrap="wrap";
   const ans=x?(x.w?"Doğru: "+x.a+" · Yanlışlar: "+x.w.join(", "):"Doğru: "+x.a):"";
   row.innerHTML=`<b style="flex:1 1 100%;white-space:normal;overflow:visible">${esc(o.q)} <small>#${o.i} · ${o.n.length} bildirim</small></b><small style="flex:1 1 100%;color:#ffd54a;font-weight:700">Bildiren: ${esc([...new Set(o.n)].join(", "))}</small><small style="flex:1 1 100%;opacity:.8">${esc(ans)}</small>`;
   row.style.cursor="pointer";row.onclick=()=>{sfx("tikla");showRq(o,x)};const bt=document.createElement("button");bt.textContent="Çözüldü (sil)";bt.onclick=ev=>{ev.stopPropagation();sfx("tikla");resolveDlg(o,async()=>{bt.disabled=true;try{for(const id of o.ids)await API.db.doc("reports/"+id).delete()}catch(e){bt.disabled=false}})};row.appendChild(bt);rl.appendChild(row)})};
 try{adminSubs.push(API.db.collection("reports").onSnapshot(sn=>{docs=sn.docs.map(d=>Object.assign({id:d.id},d.data()));draw()}))}catch(e){$("rl").innerHTML='<div class="pr2"><b>Okunamadı</b></div>'}}
function fbScreen(msg,bk,lb){
 bk=bk||profileScreen;lb=lb||"Profile Dön";let kind="oneri";
 const b=shell("Geri Bildirim","Öneri veya hata yaz",`<div class="sr"><span>Tür</span><div class="seg" id="fk">${[["oneri","Öneri"],["hata","Hata"]].map(([k,n],i)=>`<button data-k="${k}" class="${i==0?"on":""}">${n}</button>`).join("")}</div></div><input class="in" id="fm" maxlength="300" data-paste="1" data-sym="1" data-nc="1" placeholder="Yazmak istediklerin…"><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Gönder","","main")}${btn("‹","Geri")}`);
 b.querySelectorAll("#fk button").forEach(x=>x.onclick=()=>{sfx("tikla");kind=x.dataset.k;b.querySelectorAll("#fk button").forEach(y=>y.classList.toggle("on",y===x))});
 wire(b,[async()=>{const v=$("fm").value.trim(),er=$("er");if(v.length<5)return er.textContent="Biraz daha ayrıntı yaz (en az 5 karakter).";
  er.textContent="Gönderiliyor…";closeKb();
  try{await API.db.doc("feedback/"+Date.now()).set({k:kind,t:kind=="hata"&&window.__bc&&window.__bc.length?(v.slice(0,400)+" [İzleme] "+window.__bc.slice(-8).join(" > ")).slice(0,590):v,n:ME.nick||""});sfx("ok");const b2=shell("Teşekkür Ederiz","",`<div class="sr" style="text-align:center;line-height:1.5"><div style="font-size:34px">💬</div>Geri bildiriminiz için teşekkür ederiz.</div>${btn("✚","Bir tane daha yaz")}${btn("‹",lb)}`);wire(b2,[()=>fbScreen("",bk,lb),bk])}
  catch(e){const m=String(e&&e.message||e);const t=m.includes("cok_fazla")?"Çok sık gönderdin. Biraz sonra tekrar dene.":m.includes("feedback")&&m.includes("not exist")||m.includes("schema cache")?(console.error("geri bildirim:",m),"Geri bildirim şu an gönderilemiyor. Biraz sonra tekrar dene."):"Gönderilemedi: "+m;const e2=$("er");if(e2)e2.textContent=t}},bk])}
function feedbackPanel(){
 const b=shell("Bildirimler","Yükleniyor…",`${ntabs("f")}<div class="pl" id="fl" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);
 wire(b,[()=>{CLS();adminHub()}]);ntw();
 const KN={oneri:"Öneri",talep:"Talep",hata:"Hata",begeni:"Beğeni",oyuncu:"Oyuncu Bildirimi"};let docs=[];
 const fd=t=>t?new Date(t).toLocaleString("tr-TR",{day:"2-digit",month:"2-digit",hour:"2-digit",minute:"2-digit"}):"";
 const draw=()=>{const fl=$("fl");if(!fl)return;fl.style.maxHeight=Math.max(120,($("menu").clientHeight||360)-170)+"px";const sb=document.querySelector("#menu .msb");if(sb)sb.textContent=docs.length+" geri bildirim";
  if(!docs.length){fl.innerHTML='<div class="pr2"><b>Henüz geri bildirim yok</b></div>';return}
  fl.innerHTML="";docs.slice().sort((x,y)=>(y.ts||0)-(x.ts||0)).forEach(f=>{const c=document.createElement("div");c.className="pc";
   c.innerHTML=`<div class="ph" style="cursor:default"><b>${esc(f.n||"?")}</b><small class="sn">${fd(f.ts)}</small><span class="tag">${KN[f.k]||"Öneri"}</span></div><div class="pd" style="white-space:normal;word-break:break-word">${esc(f.t||"")}</div>`;
   const ac=document.createElement("div");ac.className="ac";const x=document.createElement("button");x.textContent="Sil";x.onclick=async()=>{sfx("tikla");x.disabled=true;try{await API.db.doc("feedback/"+f.id).delete();docs=docs.filter(y=>y.id!=f.id);draw()}catch(e){x.disabled=false}};ac.appendChild(x);c.querySelector(".pd").appendChild(ac);fl.appendChild(c)})};
 try{adminSubs.push(API.db.collection("feedback").onSnapshot(sn=>{docs=sn.docs.map(d=>Object.assign({id:d.id},d.data())).filter(d=>d.k!=="begeni"&&d.k!=="joker"&&!String(d.t||"").startsWith("[Otomatik]"));draw()}))}catch(e){$("fl").innerHTML='<div class="pr2"><b>Okunamadı</b></div>'}}
function errPanel(){
 const b=shell("Bildirimler","Yükleniyor…",`${ntabs("e")}<div class="pl" id="fl" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);
 wire(b,[()=>{CLS();adminHub()}]);ntw();let docs=[];
 const fd=t=>t?new Date(t).toLocaleString("tr-TR",{day:"2-digit",month:"2-digit",hour:"2-digit",minute:"2-digit"}):"";
 const draw=()=>{const fl=$("fl");if(!fl)return;fl.style.maxHeight=Math.max(120,($("menu").clientHeight||360)-170)+"px";const sb=document.querySelector("#menu .msb");if(sb)sb.textContent=docs.length+" hata kaydı";
  if(!docs.length){fl.innerHTML='<div class="pr2"><b>Hata kaydı yok</b></div>';return}
  fl.innerHTML="";docs.slice().sort((x,y)=>(+new Date(y.ts)||0)-(+new Date(x.ts)||0)).forEach(f=>{const c=document.createElement("div");c.className="pc";
   c.innerHTML=`<div class="ph" style="cursor:default"><b>${esc(f.n||"?")}</b><small class="sn">${fd(f.ts)}</small><span class="tag">Hata</span></div><div class="pd" style="white-space:normal;word-break:break-word">${esc(String(f.t||"").replace(/^\[Otomatik\]\s*/,""))}</div>`;
   const ac=document.createElement("div");ac.className="ac";const x=document.createElement("button");x.textContent="Sil";x.onclick=async()=>{sfx("tikla");x.disabled=true;try{await API.db.doc("feedback/"+f.id).delete();docs=docs.filter(y=>y.id!=f.id);draw()}catch(e){x.disabled=false}};ac.appendChild(x);c.querySelector(".pd").appendChild(ac);fl.appendChild(c)})};
 try{adminSubs.push(API.db.collection("feedback").onSnapshot(sn=>{docs=sn.docs.map(d=>Object.assign({id:d.id},d.data())).filter(d=>String(d.t||"").startsWith("[Otomatik]"));try{const mx=Math.max(0,...docs.map(d=>+new Date(d.ts)||0));if(mx)localStorage.setItem("fa_errseen",String(mx));ERRN=0;admPaint()}catch(e){__ce(e)}draw()}))}catch(e){$("fl").innerHTML='<div class="pr2"><b>Okunamadı</b></div>'}}
function likesPanel(T){
 const b=shell("Bildirimler","Yükleniyor…",`${ntabs(T?"t":"l")}<div class="pl" id="ll" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);
 wire(b,[()=>{CLS();adminHub()}]);ntw();
 let docs=[];const fd=t=>t?new Date(t).toLocaleString("tr-TR",{day:"2-digit",month:"2-digit",hour:"2-digit",minute:"2-digit"}):"";
 const draw=()=>{const ll=$("ll");if(!ll)return;ll.style.maxHeight=Math.max(120,($("menu").clientHeight||360)-170)+"px";
  const G=new Map();docs.filter(d=>d.k==="begeni").forEach(d=>{const m=(T?/^\W*Tekrar #(\d+):\s*([\s\S]*)$/:/^\W*Soru #(\d+):\s*([\s\S]*)$/).exec(String(d.t||""));if(!m)return;const id=m[1];let g=G.get(id);if(!g){g={id,tx:m[2],n:0,who:new Map(),ts:0};G.set(id,g)}g.n++;const w=d.n||"Bilinmiyor";g.who.set(w,(g.who.get(w)||0)+1);g.ts=Math.max(g.ts,d.ts||0)});
  const L=[...G.values()].sort((x,y)=>y.n-x.n||y.ts-x.ts),sb=document.querySelector("#menu .msb");if(sb)sb.textContent=L.length+" soru · "+L.reduce((s,g)=>s+g.n,0)+(T?" bildirim":" beğeni");
  if(!L.length){ll.innerHTML='<div class="pr2"><b>Henüz kayıt yok</b></div>';return}
  ll.innerHTML="";L.forEach(g=>{const c=document.createElement("div");c.className="pc";
   c.innerHTML=`<div class="ph" style="cursor:default"><b>${T?"🔁":"👍"} ${g.n}</b><small class="sn">${fd(g.ts)}</small><span class="tag">Soru #${esc(g.id)}</span></div><div class="pd" style="white-space:normal;word-break:break-word">${esc(g.tx)}<div style="margin-top:6px;font-size:12px;opacity:.85">${[...g.who].map(([w,k])=>esc(w)+(k>1?" ×"+k:"")).join(" · ")}</div></div>`;ll.appendChild(c)})};
 try{adminSubs.push(API.db.collection("feedback").onSnapshot(sn=>{docs=sn.docs.map(d=>Object.assign({id:d.id},d.data()));draw()}))}catch(e){$("ll").innerHTML='<div class="pr2"><b>Okunamadı</b></div>'}}
function adminHub(){
 const modeH=()=>{const n=!!WAL.nm,ic=(d)=>'<svg viewBox="0 0 24 24" width="20" height="20"><path fill="currentColor" d="'+d+'"/></svg>';return `<button class="am${n?"":" on"}" data-n="0">${ic("M12 1 3 5v6c0 5.5 3.8 10.7 9 12 5.2-1.3 9-6.5 9-12V5zm0 10.99h7c-.53 4.12-3.28 7.79-7 8.94V12H5V6.3l7-3.11z")}<span>Yönetici</span></button><button class="am${n?" on":""}" data-n="1">${ic("M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8m0 2c-2.7 0-8 1.34-8 4v2h16v-2c0-2.66-5.3-4-8-4")}<span>Normal</span></button>`};
 const b=shell("Yönetim Paneli","Oyuncular ve bildirimler",`<div class="amw" id="amw">${modeH()}</div>${btn("👥","Oyuncu Listesi","Engelle / hesabı sil")}${btn('<svg class="ico" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M12 22a2 2 0 0 0 2-2h-4a2 2 0 0 0 2 2m6-6v-5c0-3.07-1.63-5.64-4.5-6.32V4a1.5 1.5 0 0 0-3 0v.68C7.64 5.36 6 7.92 6 11v5l-2 2v1h16v-1z"/></svg>',"Bildirimler","Geri bildirim, hata, soru raporları, beğeniler")}${btn("‹","Geri")}`);
 wire(b,[()=>{CLS();adminPanel()},()=>{CLS();feedbackPanel()},()=>{CLS();back()}]);try{admBadge()}catch(e){__ce(e)}
 const aw=$("amw");if(aw){const bind=()=>aw.querySelectorAll("button.am").forEach(x=>x.onclick=async()=>{const n=x.dataset.n=="1";if(!!WAL.nm===n)return;sfx("tikla");aw.style.opacity=.6;try{await SBX().adminMode(n);await walLoad(true)}catch(e){toast(String(e&&e.message||e))}aw.style.opacity=1;aw.innerHTML=modeH();bind();toast(WAL.nm?"Normal mod: herkes gibi oynuyorsun":"Yönetici modu: her şey açık")});aw.innerHTML=modeH();bind();walLoad(true).then(()=>{if($("amw")){aw.innerHTML=modeH();bind()}}).catch(()=>{})}}
const CLS=()=>{adminSubs.forEach(u=>{try{u()}catch(e){__ce(e)}});adminSubs=[]};
function adminPanel(){
 const b=shell("Oyuncu Listesi","Ayrıntı için oyuncuya dokun",`<input class="in" id="ps" placeholder="Ara: kullanıcı adı veya e-posta" autocomplete="off"><div class="pl" id="pl" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);
 wire(b,[()=>{CLS();adminHub()}]);
 let pls=[],aps={},opn=null;const psI=$("ps");if(psI)psI.oninput=()=>draw1();
 const rel=t=>{if(!t)return"";const m=Math.floor((Date.now()-t)/60000);return m<3?"çevrimiçi":m<60?m+" dk önce":m<1440?Math.floor(m/60)+" sa önce":Math.floor(m/1440)+" gün önce"};
 const fdur=x=>{x=Math.floor((+x||0)/60);if(x<1)return"Henüz kayıt yok";const h=Math.floor(x/60),m=x%60;return h?h+" sa "+m+" dk":m+" dk"};const fd=t=>t?new Date(t).toLocaleString("tr-TR",{day:"2-digit",month:"2-digit",year:"numeric",hour:"2-digit",minute:"2-digit"}):"—";
 const draw1=()=>{const pl=$("pl");if(!pl)return;if(!pls.length){pl.innerHTML='<div class="pr2"><b>Henüz kayıtlı oyuncu yok</b></div>';return}
  const qs=($("ps")&&$("ps").value||"").trim().toLowerCase(),on0=pls.filter(x=>x.last&&Date.now()-x.last<180000).length,sb=document.querySelector("#menu .msb");if(sb)sb.textContent=pls.length+" oyuncu · "+on0+" çevrimiçi";pl.style.maxHeight=Math.max(120,($("menu").clientHeight||360)-210)+"px";
  pl.innerHTML="";pls.filter(x=>!qs||x.nick.toLowerCase().includes(qs)||String(x.email||"").toLowerCase().includes(qs)||x.id===ME.id).sort((x,y)=>{const o=p=>p.last&&Date.now()-p.last<180000?1:0;return(y.id===ME.id)-(x.id===ME.id)||o(y)-o(x)||(y.last||0)-(x.last||0)||(y.created||0)-(x.created||0)}).forEach(p=>{const me=p.id===ME.id,a=aps[p.id],bl=!me&&((a&&a.ok===false)||p.status==="blocked"),card=document.createElement("div");card.className="pc"+(me?" me":"");
   const hd=document.createElement("div");hd.className="ph";const on=!bl&&p.last&&Date.now()-p.last<180000;const gst=/@misafir\.fetiharenasi\.app$/.test(String(p.email||""));hd.innerHTML=`<b>${esc(p.nick)}</b>${gst?'<span class="tag gst">Misafir</span>':""}${p.last&&!on?`<small class="sn">${rel(p.last)}</small>`:""}${me?'<span class="tag adm">Yönetici · Sen</span>':''}${bl?'<span class="tag bad">Engelli</span>':on&&!me?'<span class="tag ok">Çevrimiçi</span>':""}<i class="chv">${opn==p.id?"▲":"▼"}</i>`;hd.onclick=()=>{sfx("tikla");opn=opn==p.id?null:p.id;draw1()};card.appendChild(hd);
   if(opn==p.id){const d=document.createElement("div");d.className="pd";d.innerHTML=`<div><span>Kullanıcı adı</span><b>${esc(p.nick)}</b></div><div><span>E-posta</span><b>${/@misafir\.fetiharenasi\.app$/.test(String(p.email||""))?"Yok (misafir hesabı)":esc(p.email||"—")}</b></div><div><span>Kayıt oldu</span><b>${fd(p.created)}</b></div><div><span>Son görülme</span><b>${on?"Çevrimiçi":fd(p.last)}</b></div><div><span>Oynama süresi</span><b>${fdur(p.play)}</b></div>`;
    const ac=document.createElement("div");ac.className="ac";
    if(me){d.appendChild(ac);card.appendChild(d);pl.appendChild(card);return}
    const bb=document.createElement("button");bb.textContent=bl?"Engeli kaldır":"Engelle";bb.onclick=async()=>{sfx("tikla");try{await API.db.doc("approved/"+p.id).set({ok:bl,nick:p.nick,ts:Date.now()});p.status=bl?"approved":"blocked";aps[p.id]={ok:bl};draw1()}catch(e){__ce(e)}};ac.appendChild(bb);
    const x=document.createElement("button");x.textContent="Hesabı Sil";let ar=0;x.onclick=async()=>{sfx("tikla");if(!ar){ar=1;x.textContent="Emin misin?";setTimeout(()=>{if(x.isConnected&&ar==1){ar=0;x.textContent="Hesabı Sil"}},3500);return}x.disabled=true;x.textContent="Siliniyor…";try{await API.db.doc("players/"+p.id).delete();pls=pls.filter(y=>y.id!=p.id);opn=null;draw1()}catch(e){x.disabled=false;ar=0;x.textContent="Silinemedi";setTimeout(()=>{if(x.isConnected)x.textContent="Hesabı Sil"},2500)}};ac.appendChild(x);d.appendChild(ac);card.appendChild(d)}
   pl.appendChild(card)})};
 try{adminSubs.push(API.db.collection("players").onSnapshot(sn=>{pls=sn.docs.map(d=>Object.assign({id:d.id},d.data(),{nick:String(d.data().nick||"?")}));draw1()}));
  adminSubs.push(API.db.collection("approved").onSnapshot(sn=>{aps={};sn.docs.forEach(d=>aps[d.id]=d.data());draw1()}))}catch(e){__ce(e)}}
// wrappers: forward visuals to remote players
// SRI: bu işlevler konukta da aynen çalışır, içlerinde çalan sıra sesi ayrıca gönderilirse konukta iki kez duyulur
let SRI=0;const wrap=(n,fn)=>{const o=window[n];window[n]=function(...a){if(OL.on&&!OL.g&&H&&H.started)fn(a);SRI++;try{return o.apply(this,a)}finally{SRI--}}};
{const o=window.showEnd;window.showEnd=function(...a){const r=o.apply(this,a);try{if(!OL.g||!RV)rvOpen();else rvDraw()}catch(e){__ce(e)}return r}}
["note","atkAnim","atkMark","castleFall","warStart","jkBadge","goldAnim","duelCue","savunAn","sonAn","siraGir","siraEkr","kaleGel"].forEach(n=>wrap(n,a=>ev(n,a)));
{const o=window.sfx,SB=new Set(["take","baskent","savunma","elim","sira"]);window.sfx=function(t){if(OL.on&&!OL.g&&H&&H.started&&SB.has(t)&&!(SRI&&t=="sira"))ev("sfx",[t]);return o.apply(this,arguments)}}
return api})();

