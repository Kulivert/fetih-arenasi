
/* Kullanıcı adı kuralı: 3-14 karakter; harf, rakam, boşluk, alt çizgi, nokta, tire. Uygun değilse nedenini söyleyen mesaj döner, uygunsa "". */
function nkMsg(v){v=String(v||"");const bad=[...new Set([...v].filter(c=>!/[\p{L}\p{N} _.\-]/u.test(c)))];
 if(bad.length)return"Kullanıcı adında "+bad.slice(0,4).map(c=>"“"+c+"”").join(", ")+" kullanılamaz. Harf, rakam, boşluk, alt çizgi (_), nokta (.) ve tire (-) kullanabilirsin.";
 const n=[...v].length;if(n<3)return"Kullanıcı adı en az 3 karakter olmalı.";if(n>14)return"Kullanıcı adı en fazla 14 karakter olabilir.";return""}
const OLH=(()=>{
const LOOP=(f,ms)=>{const w=()=>{try{if(!document.hidden)f()}catch(e){__ce(e)}setTimeout(w,ms)};setTimeout(w,0)};
const pm=(x,G)=>x<0?x:M4ON?(x^(G&1)):(x-G+3)%3,pq=(x,G)=>x<0?x:M4ON?(x-G+4)%4:(x-G+3)%3,esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])),TK1=/\u0001(\d)\u0001/g,mapTok=(s,G)=>String(s).replace(TK1,(m,i)=>"\u0001"+pm(+i,G)+"\u0001");
const vsMap=(v,G)=>v?{r:v.r,a:v.a==null?-1:pm(v.a,G),d:v.d==null?-1:pm(v.d,G),l:v.l?v.l.map(x=>pq(x,G)):null,s:v.s||""}:null;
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
let qh="",qt=0;setInterval(()=>{try{if(document.visibilityState!=="visible")return;const q=$("q"),sh=q&&getComputedStyle(q).display!="none"&&q.textContent.length>5;if(sh){const h=q.textContent.slice(0,80);if(h!==qh){qh=h;qt=Date.now()}else if(Date.now()-qt>75000){qt=Date.now()+1e9;rp("TAKILMA","soru ekranı 75 sn'den uzun süre değişmedi","bekçi",null,2)}}else{qh="";qt=0}
 if(typeof RG!=="undefined"&&typeof ph!=="undefined"&&ph&&ph!=="menu"){const bad=[];RG.forEach((r,k)=>{if(r&&![-1,0,1,2].includes(r.o))bad.push("bölge "+k+" sahibi "+r.o)});[0,1,2].forEach(p=>{try{if(SC(p)<0)bad.push("puan eksi "+p);if(JK&&JK[p]&&Object.values(JK[p]).some(v=>v<0))bad.push("joker sayısı eksi "+p)}catch(e){__ce(e)}});if(bad.length)rp("KURAL",bad.join(", "),"kontrol",null,3)}}catch(e){__ce(e)}},5000);
}
let RES=null,SESS=null,GOADM=false,GOCREATE=false,LTK=0;const SK="fa_sess",sessGet=()=>{try{const o=JSON.parse(localStorage.getItem(SK)||"null");return o&&o.c&&Date.now()-o.t<3e5?o:null}catch(e){return null}},sessSet=o=>{try{o?localStorage.setItem(SK,JSON.stringify(o)):localStorage.removeItem(SK)}catch(e){__ce(e)}};
let BNON=false,room=null,seq=0,AID=0,PEND={},dirty=false,dTm=null,lastJ="",hostPeer=null,myPeer=null,H=null,CURSEL=null,SELID=0,hello=null,subs=[],resync=null,bnEl=null,adminSubs=[];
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
function shell(t,sub,body){closeKb();const m=menu();m.style.display="flex";m.classList.remove("mm");m.classList.remove("wd");m.classList.remove("rm");m.innerHTML=`<div class="mh"><img class="mlogo" alt="" src="${cu("o")}"><div class="mtt">${t}</div><div class="msb">${sub||""}</div><div class="mver">${document.title.replace(/^.*[–-]\s*/,"")}</div></div><div class="mb ol">${body||""}</div>`;const r=m.querySelector(".mb");bindKb(r);return r}
(()=>{const m=document.getElementById("menu");if(!m)return;const f=()=>m.querySelectorAll("button.mi:not(.bkb)").forEach(b=>{const i=b.querySelector(".ic");if(i&&(i.textContent.trim()=="‹"||i.querySelector(".i-chevL")))b.classList.add("bkb")});new MutationObserver(f).observe(m,{childList:true,subtree:true})})();
function rKbFit(){const m=menu(),b=m&&m.querySelector(".mb.rmb");if(!b)return;b.style.transform="";const a=document.activeElement,vv=window.visualViewport;if(!vv||!a||!a.matches||!a.matches(".rmb input")||vv.height>innerHeight-60)return;const r=(a.closest(".rcd,.rin")||a).getBoundingClientRect(),lo=vv.offsetTop+vv.height-10,hi=vv.offsetTop+6;let d=0;if(r.bottom>lo)d=r.bottom-lo;if(r.top-d<hi)d=r.top-hi;if(d>0)b.style.transform="translateY("+(-Math.round(d))+"px)"}
function rKbOn(){if(window.__rkb)return;window.__rkb=1;const f=()=>{rKbFit();[120,350,700].forEach(t=>setTimeout(rKbFit,t))};document.addEventListener("focusin",f);document.addEventListener("focusout",()=>setTimeout(rKbFit,60));try{const vv=window.visualViewport;if(vv){vv.addEventListener("resize",rKbFit);vv.addEventListener("scroll",rKbFit)}}catch(e){__ce(e)}}
function rCss(){rKbOn();if(document.getElementById("rmcss"))return;const e=document.createElement("style");e.id="rmcss";e.textContent=".rmb{width:min(94%,720px)!important;gap:9px!important;overflow:visible!important}#menu.rm{padding-top:max(10px,var(--sit))!important;padding-bottom:max(10px,var(--sib))}.rmb .rhid{display:none!important}.rmb .rh{display:flex;align-items:center;gap:12px;margin-bottom:2px}.rmb .rh h1{margin:0;font-size:clamp(20px,calc(5*var(--vh)),26px);font-weight:900;line-height:1.1}.rmb .rh small{display:block;opacity:.7;font-size:12px;margin-top:2px}.rmb .rbk{flex:none;height:42px;min-width:42px;box-sizing:border-box;border-radius:12px;border:1px solid #ffffff30;background:#ffffff14;display:flex;align-items:center;justify-content:center;gap:5px;padding:0 13px 0 8px;color:#fff;font:inherit;font-weight:800;font-size:13.5px;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s}.rmb .rbk.sq{padding:0}.rmb .rbk svg{width:22px;height:22px}.rmb .rbk:active,.rmb .rmd button:active{transform:scale(.97)}.rmb .rl2{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#ffd54a}.rmb .rl2 em{font-style:normal;letter-spacing:0;text-transform:none;font-weight:600;color:#fff;opacity:.6}.rmb .rmd{display:grid;grid-template-columns:1fr 1fr;gap:10px}.rmb .rmd button{position:relative;display:flex;align-items:center;gap:12px;padding:10px 34px 10px 10px;border-radius:16px;border:1.5px solid #ffffff28;background:linear-gradient(180deg,#ffffff1c,#ffffff0a);color:#fff;font:inherit;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s,border-color .2s,background-color .2s}.rmb .rmd button.on{border-color:#ffd54a;background:linear-gradient(180deg,#ffd54a30,#ffd54a0a)}.rmb .rart{flex:none;width:clamp(58px,11vw,76px);height:auto}.rmb .rmd b{display:block;font-size:16px;font-weight:900}.rmb .rmd small{display:block;opacity:.7;font-size:12px;margin-top:1px}.rmb .rck{position:absolute;top:50%;right:10px;width:20px;height:20px;margin-top:-10px;border-radius:50%;border:1.5px solid #ffffff55;box-sizing:border-box;display:grid;place-items:center;transition:background-color .2s,border-color .2s}.rmb .rck svg{width:12px;height:12px;opacity:0;transition:opacity .2s}.rmb .on .rck{background:#ffd54a;border-color:#ffd54a;color:#3a2a00}.rmb .on .rck svg{opacity:1}.rmb .rrow{display:flex;gap:10px;align-items:stretch}.rmb .rin{flex:1;min-width:0;display:flex;align-items:center;gap:9px;padding:0 13px;border-radius:14px;border:1px solid #ffffff28;background:#00000038;transition:border-color .2s}.rmb .rin:focus-within{border-color:#ffd54aa0}.rmb .rin>svg{flex:none;width:18px;height:18px;opacity:.6}.rmb .rin .in{flex:1;min-width:0;width:auto;margin:0;border:0;background:none;padding:0;height:48px;font-size:16px;font-weight:700}.rmb .rin .in::placeholder{color:#ffffff70;font-weight:600}.rmb .mi.main{flex:none;width:auto;min-width:min(200px,40%);margin:0;min-height:50px;border:0;border-radius:14px;background:linear-gradient(180deg,#2ec76a,#1b9a49);box-shadow:0 3px 0 #146b34,0 6px 14px #0007;gap:10px}.rmb .mi.main:active{transform:translateY(3px);box-shadow:0 1px 0 #146b34}.rmb .mi.main .ic{width:32px;height:32px;min-width:32px;border-radius:50%;background:#00000026;display:grid;place-items:center;font-size:18px}.rmb .mi.main b{font-size:15.5px;font-weight:900}.rmb .mi.main small{display:block;font-size:11.5px}.rmb .mi.main:disabled{filter:grayscale(.55);opacity:.55!important;box-shadow:none}.rmb .mi.rsm{flex:none;width:auto;margin:0;min-height:50px;border-radius:14px;padding:0 14px 0 10px;gap:8px;background:#ffffff14}.rmb .mi.rsm .ic{width:30px;height:30px;font-size:18px;display:grid;place-items:center}.rmb .mi.rsm small{display:none}.rmb .mi.rsm b{font-size:14px}.rmb .err{margin:-2px 2px 0}.rmb .err:empty{display:none}.rmb .rcd{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(6px,1.6vw,12px);cursor:text}.rmb .rcd i{position:relative;line-height:1;overflow:hidden;box-sizing:border-box;display:grid;place-items:center;height:clamp(52px,calc(16*var(--vh)),68px);border-radius:14px;border:1.5px solid #ffffff2e;background:#00000038;font-style:normal;font-size:clamp(26px,calc(8.5*var(--vh)),36px);font-weight:900;transition:border-color .15s,background-color .15s,transform .15s}.rmb .rcd i.f{border-color:#ffffff60;background:#ffffff14}.rmb .rcd i.rc{border-color:#ffd54a;box-shadow:0 0 0 3px #ffd54a2a}.rmb .rcd i.rc:empty::after{content:'';position:absolute;left:50%;top:30%;width:2px;height:40%;margin-left:-1px;background:#ffd54a;animation:rcur 1s steps(1) infinite}@keyframes rcur{50%{opacity:0}}.rmb .rcd .in{position:absolute;inset:0;width:100%;height:100%;opacity:0;font-size:16px;padding:0;border:0;color:transparent;caret-color:transparent;z-index:1}.rmb .rg{display:grid;grid-template-columns:minmax(170px,.8fr) 1.2fr;gap:12px;align-items:start}.rmb .rg>div{display:flex;flex-direction:column;gap:8px;min-width:0}.rmb .rcard{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:12px 12px 13px;border-radius:18px;border:1px solid #ffffff28;background:radial-gradient(120% 90% at 50% 0,#ffd54a1f,#0000 60%),linear-gradient(180deg,#ffffff1c,#ffffff08)}.rmb .rcard .rl2{justify-content:center}.rmb .rcard .code{width:100%;box-sizing:border-box;font-size:clamp(30px,calc(10*var(--vh)),44px);letter-spacing:.18em;padding:4px 0 4px .18em;border:0;background:none;color:#fff;text-shadow:0 3px 14px #0008}.rmb .rcard>small{opacity:.7;font-size:12px;line-height:1.3}.rmb .rpw{display:flex;align-items:center;gap:7px;margin-top:2px;padding:6px 12px;border-radius:999px;background:#00000038;font-size:12.5px}.rmb .rpw svg{width:15px;height:15px;opacity:.7}.rmb .rpw span{opacity:.7}.rmb .rps{display:flex;align-items:center;gap:10px;min-height:44px;padding:6px 10px 6px 6px;box-sizing:border-box;border-radius:14px;border:1px solid #ffffff24;background:linear-gradient(180deg,#ffffff1c,#ffffff0a);animation:rpin .35s cubic-bezier(.2,1.3,.4,1) backwards}@keyframes rpin{from{opacity:0;transform:translateY(6px) scale(.98)}}.rmb .rps>b{flex:1;min-width:0;text-align:left;color:#fff;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:14.5px;font-weight:800}.rmb .rav{flex:none;width:32px;height:32px;border-radius:10px;display:grid;place-items:center;font-weight:900;font-size:15px;color:#fff;background:hsl(var(--h,210) 55% 42%);box-shadow:inset 0 -2px 0 #0003}.rmb .rav svg{width:16px;height:16px}.rmb .rtg{flex:none;font-style:normal;font-size:11px;font-weight:800;padding:3px 8px;border-radius:999px;background:#ffffff1f}.rmb .rtg.h{background:#ffd54a;color:#3a2a00}.rmb .rps.e{border-style:dashed;border-color:#ffffff30;background:#ffffff08;animation:none}.rmb .rps.e .rav{background:#ffffff10;border:1.5px dashed #ffffff40;box-shadow:none;color:#ffffff90}.rmb .rps.e>b{font-weight:700;opacity:.6}.rmb .rdt{flex:none;display:flex;gap:4px;margin-right:4px}.rmb .rdt i{width:5px;height:5px;border-radius:50%;background:#fff;opacity:.25;animation:rdt 1.2s ease-in-out infinite}.rmb .rdt i:nth-child(2){animation-delay:.2s}.rmb .rdt i:nth-child(3){animation-delay:.4s}@keyframes rdt{30%{opacity:.9;transform:translateY(-2px)}}.rmb .rwt{display:flex;align-items:center;justify-content:center;gap:10px;padding:11px 14px;border-radius:14px;background:#00000030;font-size:13px;font-weight:700}.rmb .rwt span{opacity:.8}.rmb .rg .rrow .mi.main{flex:1;min-width:0}.rmb .rsp{flex:none;width:18px;height:18px;border-radius:50%;border:2.5px solid #ffffff30;border-top-color:#ffd54a;animation:rsp .8s linear infinite}@keyframes rsp{to{transform:rotate(360deg)}}.rmb .tmw{margin:0}.rmb .sr{padding:9px 12px}body.lite .rmb .rps,body.lite .rmb .rdt i{animation:none}";document.head.appendChild(e)}
const RIC=p=>"<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\">"+p+"</svg>",RLK=RIC('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>');
function rshell(t,sub,body){rCss();const b=shell(t,sub,body),m=b.parentNode;m.classList.add("wd","rm");b.classList.add("rmb");
 const bk=[...b.querySelectorAll("button.mi")].find(x=>{const i=x.querySelector(".ic");return i&&i.textContent.trim()=="‹"}),lb=bk?(bk.querySelector("b")||{}).textContent||"":"",sq=!lb||lb=="Geri";
 const h=document.createElement("div");h.className="rh";h.innerHTML=(bk?`<button class="rbk${sq?" sq":""}" aria-label="${esc(lb||"Geri")}">${RIC('<path d="m15 5-7 7 7 7"/>')}${sq?"":`<span>${esc(lb)}</span>`}</button>`:"")+`<div><h1>${t}</h1><small>${sub||""}</small></div>`;
 if(bk){bk.classList.add("rhid");h.querySelector(".rbk").onclick=()=>bk.click()}b.prepend(h);return b}
const rHue=n=>{let h=0;for(const c of String(n||""))h=(h*31+c.codePointAt(0))%360;return h};
const rIni=n=>{const c=[...String(n||"").trim()][0];return c?esc(c.toLocaleUpperCase("tr")):""};
const rSlot=(n,tags)=>n==null?`<div class="rps e"><span class="rav">${RIC('<path d="M12 6v12M6 12h12"/>')}</span><b>Oyuncu bekleniyor</b><i class="rdt"><i></i><i></i><i></i></i></div>`:n===""?`<div class="rps e"><span class="rav"></span><b>Bağlanıyor</b><i class="rdt"><i></i><i></i><i></i></i></div>`:`<div class="rps"><span class="rav" style="--h:${rHue(n)}">${rIni(n)}</span><b>${esc(n)}</b>${(tags||[]).map(x=>`<em class="rtg${x=="Ev sahibi"?" h":""}">${x}</em>`).join("")}</div>`;
const rBot=()=>`<div class="rps"><span class="rav" style="--h:200">${RIC('<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/>')}</span><b>Bot</b></div>`;
const rCode=(c,pw,hint)=>`<div class="rcard"><div class="rl2">Oda Kodu</div><div class="code">${esc(String(c||"").toUpperCase())}</div>${hint?`<small>${hint}</small>`:""}${pw?`<div class="rpw">${RLK}<span>Şifre</span><b>${esc(pw)}</b></div>`:""}</div>`;
function nkBad(v){const a=String(v||"").toLocaleLowerCase("tr").replace(/[ığüşöç]/g,c=>({"ı":"i","ğ":"g","ü":"u","ş":"s","ö":"o","ç":"c"})[c]).replace(/[\s_.\-]/g,"");
 const b=a.replace(/[013457@$]/g,c=>({"0":"o","1":"i","3":"e","4":"a","5":"s","7":"t","@":"a","$":"s"})[c]).replace(/(.)\1+/g,"$1"),c=a.replace(/[0-9]/g,"").replace(/(.)\1+/g,"$1");
 return /orospu|orspu|yarak|amcik|aminako|sikerim|siktir|sikis|sikik|pezevenk|yavsak|kahpe|surtuk|gavat|kaltak|ibne|gotveren|gotlek|ananisik|fuck|shit|bitch|pusy|porn|hitler/.test(b)||[b,c].some(x=>/^(amk|aq|oc|pic|got|sik|sikim|sex|seks|pust)$/.test(x))}
window.nkBad=nkBad;
const btn=(ic,t,d,cls)=>`<button class="mi ${cls||""}"><span class="ic">${ic}</span><span><b>${t}</b>${d?`<small>${d}</small>`:""}</span></button>`;
function wire(root,map){[...root.querySelectorAll("button.mi")].forEach((b,i)=>{const f=map[i];if(f)b.onclick=()=>{sfx("tikla");f()}})}
const back=()=>{showMenu()};
function unavailable(msg,bk){const b=shell("Online Oyna","Kullanılamıyor",`<div class="sr">${esc(msg||"Online mod şu an kullanılamıyor.")}</div>${btn("‹","Geri")}`);wire(b,[bk||back])}
let LBK=null;
const lback=()=>{const f=LBK;LBK=null;(f||back)()};
function needLogin(fb,bk){if(offNow()){tstShow(NETMSG,2600);return Promise.resolve(false)}LBK=bk||null;return needLogin0(fb).finally(()=>{LBK=null})}
function needLogin0(fb){return new Promise(res=>{const GM=gOn();
 const b=shell("Giriş Gerekli",fb==3?"Oynamak için giriş yapmalısın":fb==2?"Arkadaşlar için hesap lazım":fb?"Geri bildirim için hesap lazım":"Online oynamak için hesap lazım",`<div class="sr" style="text-align:center;line-height:1.5"><div style="font-size:34px">🔒</div>${fb==3?"Oyuna başlayabilmen için önce":fb==2?"Arkadaş ekleyebilmen için önce":fb?"Geri bildirim yazabilmen için önce":"Arkadaşlarınla online oynayabilmen için önce"} <b style="display:inline;font-size:inherit">hesabınla giriş yapman</b> gerekir.<br><small style="opacity:.8">${GM?(fb==3?"Google hesabınla girebilir ya da misafir olarak devam edebilirsin.":"Google hesabınla birkaç saniyede girebilirsin."):fb==3?"Hesabın yoksa kayıt olabilir ya da misafir olarak devam edebilirsin.":"Hesabın yoksa birkaç saniyede oluşturabilirsin."}</small></div>${GM?gBtn("gsb","Google ile Devam Et")+'<div class="err" id="er"></div>'+btn("👤","Misafir Olarak Devam Et"):`<div class="dual">${btn("✔","Giriş Yap","","main")}${btn("✚","Kayıt Ol")}</div>${fb==3?btn("👤","Misafir Olarak Devam Et"):""}`}${btn("‹","Geri")}`);b.classList.add("ath");
 if(GM){$("gsb").onclick=()=>{sfx("tikla");gGo($("er"),res)};wire(b,[async()=>res(await supaLogin(2)),()=>{res(false);lback()}]);return}
 wire(b,[async()=>res(await supaLogin(0)),async()=>res(await supaLogin(1)),...(fb==3?[async()=>res(await supaLogin(2))]:[]),()=>{res(false);lback()}])})}
function supaLogin(m0){return new Promise(async res=>{
 const SB=window.FA_SRV.__supa;let s=null;try{s=await SB.session()}catch(e){__ce(e)}
 if(s)return res(true);
 let mode=m0==2?2:m0?1:0,em="",nk="";
 const GW='<div class="gwarn"><b>⚠ Dikkat</b>Misafir hesabında e-posta adresi yoktur. Şifreni unutursan hesabını bir daha geri alamazsın; kullanıcı adını ve şifreni bir yere not etmeyi unutma.</div>';
 const draw=msg=>{const G=mode>=2;
  if(!G&&gOn()){const b=shell("Giriş Yap","Google hesabınla gir ya da misafir olarak oyna",`${gBtn("gsb","Google ile Devam Et")}<div class="err" id="er">${esc(msg||"")}</div><div class="gor">veya</div>${btn("👤","Misafir olarak oyna")}<div class="gfoot"><a href="${PRIVU}" target="_blank" rel="noopener">Gizlilik Politikası</a></div>${btn("‹","Geri")}`);b.classList.add("ath");
   $("gsb").onclick=()=>{sfx("tikla");gGo($("er"),res)};wire(b,[async()=>{const er=$("er");if(SB.guestSaved()){er.textContent="Bağlanıyor…";try{window.faSetRem(true);if(await SB.guestResume())return res(true)}catch(e){if(SB.guestSaved()){er.textContent=String(e&&e.message||e);return}}}mode=2;draw()},()=>{res(false);lback()}]);return}
  const b=G?(mode==2?shell("Kullanıcı Adını Seç","Şifre gerekmez · hesap bu cihaza bağlanır",`<input class="in" id="nk" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)" value="${esc(nk)}"><div class="gwarn"><b>Bilgi</b>Misafir hesabı bu cihaza bağlıdır. Verileri silersen ya da başka cihaza geçersen hesabına ulaşamazsın. Google'a bağlarsan her cihazdan girebilirsin. Misafirler özel oda kuramaz ve arkadaş ekleyemez.</div><div class="pvn">Devam ederek <a href="${PRIVU}" target="_blank" rel="noopener">Gizlilik Politikası</a>’nı okuduğunu kabul edersin.</div><label class="rem"><input type="checkbox" id="rem" checked><span>Bu cihazda hatırla</span></label><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Başla","","main")}<div class="alt">${btn("↩","Eski şifreli hesabım var")}${gOn()?btn(GLOGO,"Google ile giriş"):btn("✉","E-postayla giriş")}</div>${btn("‹","Geri")}`)
   :shell("Eski Misafir Girişi","Kullanıcı adın ve şifrenle gir",`<input class="in" id="nk" maxlength="14" placeholder="Kullanıcı adı" value="${esc(nk)}"><input class="in" id="pw1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Şifre"><label class="rem"><input type="checkbox" id="rem" checked><span>Bu cihazda hatırla</span></label><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Giriş Yap","","main")}<div class="alt">${btn("✚","Yeni misafir hesabı")}${gOn()?btn(GLOGO,"Google ile giriş"):btn("✉","E-postayla giriş")}</div>${btn("‹","Geri")}`))
   :shell(mode?"Kayıt Ol":"Giriş Yap","Hesabınla online oyna",`<div class="seg"><button data-m="0" class="${mode?"":"on"}">Giriş Yap</button><button data-m="1" class="${mode?"on":""}">Kayıt Ol</button></div><input class="in" id="em" data-paste="1" data-sym="1" data-na="1" maxlength="60" placeholder="E-posta" value="${esc(em)}"><input class="in" id="pw1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Şifre (en az 6 karakter)">${mode?`<input class="in" id="nk" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)" value="${esc(nk)}"><div class="pvn">Devam ederek <a href="${PRIVU}" target="_blank" rel="noopener">Gizlilik Politikası</a>’nı okuduğunu kabul edersin.</div>`:""}<label class="rem"><input type="checkbox" id="rem" checked><span>Bu cihazda hatırla</span></label><div class="err" id="er">${esc(msg||"")}</div>${btn("✔",mode?"Hesap Oluştur":"Giriş Yap","","main")}<div class="alt">${mode?"":btn("✉","Şifremi unuttum")}${btn("👤","Misafir olarak oyna")}</div>${btn("‹","Geri")}`);
  b.classList.add("ath");b.querySelectorAll(".seg button").forEach(x=>x.onclick=()=>{if(+x.dataset.m===mode)return;sfx("tikla");em=($("em")||{}).value||em;nk=($("nk")||{}).value||nk;mode=+x.dataset.m;draw()});
  if(G){wire(b,[async()=>{nk=$("nk").value.trim();const er=$("er");
     if(mode==2){if(nkMsg(nk))return er.textContent=nkMsg(nk);if(window.nkBad(nk))return er.textContent="Bu kullanıcı adı kullanılamaz."}
     else if(nk.length<3)return er.textContent="Kullanıcı adını yaz.";
     const pw=mode==2?"":$("pw1").value;if(mode!=2&&pw.length<6)return er.textContent="Şifreni yaz.";
     window.faSetRem(($("rem")||{}).checked!==false);er.textContent=mode==2?"Hesap oluşturuluyor…":"Bağlanıyor…";
     try{if(mode==2)await SB.guestNew(nk);else await SB.guestSignIn(nk,pw);res(true)}catch(e){er.textContent=String(e&&e.message||e)}},
    ()=>{mode=mode==2?3:2;draw()},()=>{mode=0;draw()},()=>{res(false);lback()}]);return}
  wire(b,[async()=>{em=$("em").value.trim().toLowerCase();const pw=$("pw1").value;nk=mode?$("nk").value.trim():"";const er=$("er");
   if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return er.textContent="Geçerli bir e-posta yaz.";
   if(pw.length<6)return er.textContent="Şifre en az 6 karakter olmalı.";
   if(mode&&nkMsg(nk))return er.textContent=nkMsg(nk);if(mode&&window.nkBad(nk))return er.textContent="Bu kullanıcı adı kullanılamaz.";
   window.faSetRem(($("rem")||{}).checked!==false);er.textContent="Bağlanıyor…";
   try{if(mode){const has=await SB.signUp(em,pw,nk);if(!has){mode=0;return draw("Kayıt alındı. E-postana gelen doğrulama bağlantısına tıkla, sonra giriş yap.")}}else await SB.signIn(em,pw);res(true)}catch(e){er.textContent=String(e&&e.message||e)}},
   ...(mode?[]:[()=>{const e0=$("em").value.trim().toLowerCase();res(false);forgot(e0)}]),()=>{mode=2;draw()},()=>{res(false);lback()}])};
 if(m0==2&&SB.guestSaved()){try{window.faSetRem(true);if(await SB.guestResume())return res(true)}catch(e){if(SB.guestSaved()){mode=0;return draw(String(e&&e.message||e))}}}
 draw()})}
function forgot(e0,msg){const SB=window.FA_SRV.__supa;
 if(SB.isGuestEmail&&SB.isGuestEmail(e0)){e0="";msg="Misafir hesaplarında e-posta olmadığı için şifre sıfırlanamaz."}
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
function gNickOv(u,msg){gOv("ad",`<b>Kullanıcı Adını Seç</b><p>Diğer oyuncular seni bu adla görür.</p><input class="in" id="gnk" data-na="1" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)"><div class="err" id="gerr">${esc(msg||"")}</div><div class="tbn"><button class="nx" id="gok" type="button">Kaydet</button></div><button class="glo" id="glo" type="button">Çıkış Yap</button>`);
 $("gok").onclick=async()=>{sfx("tikla");const v=$("gnk").value.trim(),er=$("gerr"),bt=$("gok");if(nkMsg(v))return er.textContent=nkMsg(v);if(window.nkBad(v))return er.textContent="Bu kullanıcı adı kullanılamaz.";er.textContent="Kaydediliyor…";bt.disabled=true;
  try{const SB=gSB();if(!(await SB.nickFree(v)))throw new Error("Bu kullanıcı adı alınmış. Başka bir ad dene.");const D=await FA_SRV.use("db");await D.doc("players/"+u.id).set({nick:v,ts:Date.now()});ACN[u.id]=1;try{localStorage.setItem("fa_nick",v)}catch(x){__ce(x)}ME.nick=v;SB.metaSet({nick:v}).catch(x=>__ce(x));gOff();try{acctDraw()}catch(x){__ce(x)}acDone(true);acChk()}catch(x){er.textContent=String(x&&x.message||x);bt.disabled=false}};
 $("glo").onclick=()=>{sfx("tikla");gQuit()}}
function gLinkOv(msg){const old=gOld();gOv("bag",`<b>Hesabını Google'a Bağla</b><p>E-postayla giriş kaldırıldı. Hesabını Google'a bağla, bundan sonra Google ile gir. Kupaların, altının ve tüm ilerlemen korunur.</p>${GBB()}${old?'<p>Bunun için önce uygulamayı güncellemen gerekiyor.</p><div class="tbn"><button class="nx" id="gup" type="button">Uygulamayı Güncelle</button></div>':gBtn("gok","Google ile Bağla")}<div class="err" id="gerr">${esc(msg||"")}</div><button class="glo" id="glo" type="button">Çıkış Yap</button>`);
 if(old)$("gup").onclick=()=>{sfx("tikla");gUpd()};
 else $("gok").onclick=async()=>{sfx("tikla");const er=$("gerr");er.textContent="Google açılıyor…";try{const r=await gSB().googleLink();if(r==="git")return;er.textContent="";if(!r)return;gOff();toast("Hesabın Google'a bağlandı.");acChk()}catch(x){er.textContent=String(x&&x.message||x)}};
 $("glo").onclick=()=>{sfx("tikla");gQuit()}}
async function acChk(wait){const SB=gSB();if(!SB)return true;let s=null;try{s=await SB.session()}catch(e){__ce(e)}
 const oe=SB.oauthErr(),om=oe?oe.m:"";
 if(!s||!s.user){gOff();acDone(false);if(om)toast(om);return true}
 const u=s.user,G=SB.gHas(u),need=!G&&SB.gMode()&&(!SB.isGuestEmail(u.email)||!SB.guestOwn(u))?"bag":G&&!(await nkHas(u))?"ad":"",cur=$("gacv");
 if(G&&SB.guestOwn(u))SB.guestForget();
 if(G&&window.__gbTry!==u.id){window.__gbTry=u.id;SB.googleBonus().then(r=>{if(r&&r.granted)gBonusShow(r.added||100)}).catch(__ce)}
 if(!need){if(cur)gOff();acDone(true);if(om)toast(om);if(G)gPhoto(u);return true}
 if(!cur||cur.dataset.k!==need||om){if(need=="bag")gLinkOv(om);else gNickOv(u)}
 return wait?new Promise(r=>ACW.push(r)):false}
window.acChk=acChk;
function sonOnay(){return new Promise(r=>{const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>Son Onay</b><p>Hesabın, kupaların, altının ve tüm ilerlemen kalıcı olarak silinecek. Bu işlem geri alınamaz. Emin misin?</p><div class="tbn"><button class="sk" type="button">Vazgeç</button><button class="go" type="button">Evet, Sil</button></div></div>`;document.body.appendChild(e);const k=v=>{e.remove();r(v)};e.querySelector(".sk").onclick=()=>k(false);e.querySelector(".go").onclick=()=>k(true)})}
const GBB=()=>`<div class="gbr"><i class="gbc">${GC(24)}</i><span><b>100 altın hediye</b><small>Google'a bağlayınca hesabına eklenir</small></span></div>`;
const GBN=()=>`<span class="gbn">${GC(15)}<b>+100</b></span>`;
function gBonusShow(n){try{NTF({ic:"ok",t:"+"+n+" altın kazandın",s:"Google hesabın için hediye hesabına eklendi",snd:"ok"});walLoad(true)}catch(e){__ce(e)}}
async function gstChk(why){const SB=gSB();if(!SB)return false;let s=null;try{s=await SB.session()}catch(e){__ce(e)}const u=s&&s.user;if(!u||!SB.isGuestEmail(u.email)||SB.gHas(u))return false;gstOv(why);return true}
function gstOv(why){document.querySelectorAll(".cfm.gst").forEach(x=>x.remove());const e=document.createElement("div");e.className="cfm gst";e.innerHTML=`<div class="cfb"><b>Google Hesabı Gerekli</b><p>${esc(why)} Hesabını Google'a bağla, ilerlemen korunsun.</p>${GBB()}${gBtn("gwb","Google'a Bağla")}<div class="tbn"><button class="sk" type="button">Kapat</button></div></div>`;
 document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector("#gwb").onclick=async()=>{sfx("tikla");e.remove();await gLinkVol();api.account()}}
function gOutWarn(){const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>Misafir Hesabından Çık</b><p>Kullanıcı adını ve şifreni bilmeden bu hesaba geri giremezsin. Hesabını Google'a bağlarsan her cihazdan girebilirsin.</p>${gBtn("gwb","Google'a Bağla")}<div class="tbn"><button class="sk" type="button">Vazgeç</button><button class="go" type="button">Çıkış Yap</button></div></div>`;
 document.body.appendChild(e);e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove()};e.querySelector(".go").onclick=()=>{sfx("tikla");e.remove();api.logout()};e.querySelector("#gwb").onclick=async()=>{sfx("tikla");e.remove();await gLinkVol();api.account()}}
async function gAsk(n){n=n||0;const m=$("menu");if(!m||!m.classList.contains("mm")||document.body.classList.contains("ing")||$("gask")||!gOn()||gOld())return;
 const busy=()=>{if(!document.querySelector(".cfm,#gacv,#bk")&&!avAsk.p)return false;if(n<4)setTimeout(()=>gAsk(n+1),3500);return true};if(busy())return;
 const SB=gSB();let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s||!s.user||!SB.isGuestEmail(s.user.email)||SB.gHas(s.user))return;
 const k="fa_gask_"+s.user.id;let t=0;try{t=+localStorage.getItem(k)||0}catch(e){__ce(e)}if(Date.now()-t<3*864e5||!m.classList.contains("mm")||$("gask")||busy())return;
 try{localStorage.setItem(k,String(Date.now()))}catch(e){__ce(e)}
 const e=document.createElement("div");e.id="gask";e.innerHTML=`<span class="gai">${GLOGO}</span><span class="gat"><b>Hesabını Google'a bağla</b><small>${GBN()} 100 altın kazan, ilerlemen korunur.</small></span><button class="gab" type="button">Bağla</button><button class="gax" type="button" aria-label="Kapat"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>`;
 m.appendChild(e);const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),260)};
 e.querySelector(".gax").onclick=()=>{sfx("tikla");cl()};e.querySelector(".gab").onclick=()=>{sfx("tikla");cl();gLinkVol()};setTimeout(()=>{if(e.isConnected)cl()},12000)}
window.gAsk=gAsk;
async function open(){
 shell(GOADM?"Yönetici Paneli":"Online Oyna","Bağlanıyor…","");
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
 wire(b,[async()=>{const v=$("nk").value.trim();if(nkMsg(v))return $("er").textContent=nkMsg(v);if(window.nkBad(v))return $("er").textContent="Bu kullanıcı adı kullanılamaz.";
  try{await API.db.doc("players/"+ME.id).set({nick:v,ts:Date.now()});ME.nick=v;try{localStorage.setItem("fa_nick",v)}catch(e){__ce(e)}gate()}catch(e){$("er").textContent="Kayıt yapılamadı: "+(e&&e.message||e)}},back])}
const VER=(document.title.match(/v(\d+\.\d+)/)||[])[1]||"";
function blocked(){const b=shell("Erişim Kapalı","",`<div class="sr">Hesabın online oyundan engellenmiş.</div>${btn("‹","Geri")}`);wire(b,[back])}
function home(){if(GOADM){GOADM=false;if(ME.admin)return adminHub()}if(GOCREATE){GOCREATE=false;return createScreen()}if(RES){const r=RES;RES=null;return joinRoom(r.c,r.pw,1)}
 const b=shell("Online Oyna","",""),m=b.parentNode;m.classList.add("wd");
 const pc=(window.PMN||[0,1,2]).map(k=>cv(CL[k]).trim()),SH="M0-25 20-17V3C20 16 10 24 0 29-10 24-20 16-20 3v-20z",
  star='<path d="M0-10l3 6.3 6.9.9-5 4.8 1.3 6.9L0 5.6l-6.2 3.3 1.3-6.9-5-4.8 6.9-.9z" fill="#fff"/>',per='<circle cy="-5.5" r="4.6" fill="#fff"/><path d="M-8.6 11c0-5.8 3.6-8.6 8.6-8.6s8.6 2.8 8.6 8.6z" fill="#fff"/>',
  shd=(x,y,z,c,e,d,g)=>`<g transform="translate(${x} ${y}) scale(${z})"><ellipse cx="0" cy="33" rx="17" ry="3.2" fill="#000" opacity=".28"/><g class="fl" style="animation-delay:${d}s"><path d="${SH}" fill="${c}"/><path d="${SH}" fill="url(#${g})"/><path d="M0-21 16.5-14.6V3C16.5 13.6 8.6 20.4 0 24.6-8.6 20.4-16.5 13.6-16.5 3v-17.6z" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.3"/><path d="${SH}" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.5"/>${e}</g></g>`,
  df=g=>`<defs><linearGradient id="${g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".48" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".4"/></linearGradient><radialGradient id="${g}r"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><linearGradient id="${g}b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa6b8"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#8793a6"/></linearGradient></defs>`,
  sw=r=>`<g transform="rotate(${r})"><path d="M0-34 3.4-27V10H-3.4V-27z" fill="url(#onl4b)"/><path d="M0-34V10" stroke="#6b778a" stroke-width=".8" opacity=".7"/><rect x="-9.5" y="10" width="19" height="4" rx="1.6" fill="#f2c24a"/><rect x="-2.2" y="14" width="4.4" height="10" rx="1.4" fill="#8a5a1f"/><circle cy="26" r="3" fill="#f2c24a"/></g>`,
  art3=`<svg viewBox="0 0 150 72" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" aria-hidden="true">${df("onl3")}<circle cx="75" cy="34" r="34" fill="url(#onl3r)" opacity=".35"/>${shd(32,36,.9,pc[0],star,0,"onl3")}${shd(118,36,.9,pc[2],star,.8,"onl3")}${shd(75,32,1.18,pc[1],star,.4,"onl3")}</svg>`,
  art4=`<svg viewBox="-12 0 174 72" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" aria-hidden="true">${df("onl4")}${shd(4,40,.78,pc[0],per,.2,"onl4")}${shd(29,35,.95,pc[0],per,0,"onl4")}${shd(146,40,.78,pc[1],per,.6,"onl4")}${shd(121,35,.95,pc[1],per,.4,"onl4")}<circle class="pl" cx="75" cy="34" r="24" fill="url(#onl4r)"/><g transform="translate(75 36) scale(.88)">${sw(-40)}${sw(40)}</g></svg>`,
  I=p=>`<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`,fr=!!SBX();
 m.innerHTML=`<div class="onl"><div class="oh"><button class="ob" data-a="bk" aria-label="Geri">${I('<path d="m15 5-7 7 7 7"/>')}</button><div><h1>Online</h1><small>${esc(ME.nick)}</small></div></div>
<div class="ol2"><span>${I('<path d="M13 2 5 14h6l-1 8 8-12h-6z"/>')}Hızlı Eşleş</span><em>Bekleyen oyuncularla otomatik eşleşirsin</em></div>
<div class="hero"><button class="oc oc3" data-a="q3"><div class="oa">${art3}</div><div class="ot"><b>3 Kişilik</b><small>Herkes tek başına</small></div></button><button class="oc oc4" data-a="q4" style="--a:${pc[0]};--b:${pc[1]}"><div class="oa">${art4}</div><div class="ot"><b>Takım Savaşı</b><small>2 takım · 4 oyuncu</small></div></button></div>
<div class="ol2"><span>${I('<path d="M3 11l9-7 9 7M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>')}Arkadaşlarınla</span><em>Oda kodu ile birlikte oyna</em></div>
<div class="tiles${fr?"":" t2"}"><button class="ot2" data-a="mk"><span class="tic">${I('<path d="M12 5v14M5 12h14"/>')}</span><span><b>Oda Kur</b><small>Kod oluştur, arkadaşını çağır</small></span></button><button class="ot2" data-a="jn"><span class="tic">${I('<path d="M14 3h5a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1h-5M10 8l4 4-4 4M14 12H3"/>')}</span><span><b>Odaya Katıl</b><small>Kod ile gir</small></span></button>${fr?`<button class="ot2" data-a="fr"><span class="tic">${I('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M17 14c2.8 0 5 2.2 5 5"/>')}</span><span><b>Arkadaşlarım</b><small>Çevrimiçi arkadaşını davet et</small></span></button>`:""}</div></div>`;
 const go=(a,f)=>{const e=m.querySelector('[data-a="'+a+'"]');if(e)e.onclick=()=>{sfx("tikla");f()}};
 go("bk",back);go("q3",()=>quickMatch(false));go("q4",()=>quickMatch(true));go("mk",createScreen);go("jn",joinScreen);go("fr",()=>friendsScreen("play"));
 if(fr){frLoad().then(l=>{const sm=m.querySelector('[data-a="fr"] small');const n=l.filter(f=>f.rel=="friend"&&frOn(f)).length;const iq=l.filter(f=>f.rel=="in").length;if(sm)sm.textContent=(n?n+" arkadaşın çevrimiçi":"Çevrimiçi arkadaşını davet et")+(iq?" · "+iq+" yeni istek":"")})}}
// ---------- host ----------
const rArt=(m,pc)=>{const S="M0-25 20-17V3C20 16 10 24 0 29-10 24-20 16-20 3v-20z",st='<path d="M0-10l3 6.3 6.9.9-5 4.8 1.3 6.9L0 5.6l-6.2 3.3 1.3-6.9-5-4.8 6.9-.9z" fill="#fff"/>',pr='<circle cy="-5.5" r="4.6" fill="#fff"/><path d="M-8.6 11c0-5.8 3.6-8.6 8.6-8.6s8.6 2.8 8.6 8.6z" fill="#fff"/>',g=(x,y,z,c,e)=>`<g transform="translate(${x} ${y}) scale(${z})"><path d="${S}" fill="${c}" stroke="#fff" stroke-opacity=".85" stroke-width="2"/>${e}</g>`;return`<svg class="rart" viewBox="0 0 100 64" aria-hidden="true">${m==3?g(22,32,.74,pc[0],st)+g(78,32,.74,pc[2],st)+g(50,29,.95,pc[1],st):g(16,32,.72,pc[0],pr)+g(84,32,.72,pc[1],pr)+'<defs><linearGradient id="rswb" x1="0" x2="1"><stop offset="0" stop-color="#9aa6b8"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#8793a6"/></linearGradient></defs>'+[-38,38].map(r=>`<g transform="translate(50 36) scale(.92) rotate(${r})"><path d="M0-34 3.4-27V10H-3.4V-27z" fill="url(#rswb)"/><rect x="-9.5" y="10" width="19" height="4" rx="1.6" fill="#f2c24a"/><rect x="-2.2" y="14" width="4.4" height="10" rx="1.4" fill="#8a5a1f"/><circle cy="26" r="3" fill="#f2c24a"/></g>`).join("")}</svg>`};
function createScreen(){gstChk("Özel oda kurmak için Google hesabı gerekir.").then(b=>{if(!b)createScreen0()})}
function createScreen0(){
 let mode=3;const pc=(window.PMN||[0,1,2]).map(k=>cv(CL[k]).trim()),ck=RIC('<path d="m5 12 5 5 9-10"/>');
 const b=rshell("Oda Kur","Arkadaşlarınla özel oda aç",`<div class="rl2">Oyun Modu</div><div class="rmd" id="md"><button data-m="3" class="on">${rArt(3,pc)}<span><b>3 Kişilik</b><small>Herkes tek başına</small></span><i class="rck">${ck}</i></button><button data-m="4">${rArt(4,pc)}<span><b>Takım Savaşı</b><small>2 takım · 4 oyuncu</small></span><i class="rck">${ck}</i></button></div><div class="rl2">Oda Şifresi<em>İsteğe bağlı</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifresiz oda"></label>${btn("▶","Odayı Aç","","main")}</div><div class="err" id="er"></div>${btn("‹","Geri")}`);
 b.querySelectorAll("#md button").forEach(x=>x.onclick=()=>{sfx("tikla");mode=+x.dataset.m;b.querySelectorAll("#md button").forEach(y=>y.classList.toggle("on",y===x))});
 wire(b,[()=>{H4N=+((location.search.match(/dev22=(\d)/)||[])[1]||3);hostRoom(mode,$("pw").value.trim())},home])}
const CODE="abcdefghjkmnpqrstuvwxyz23456789",rc=()=>Array.from({length:5},()=>CODE[Math.random()*CODE.length|0]).join("");
let QM4=false,QN=3,QR=null,QT=0,QU=null,QMAP={},QDONE=0,QC=0,QS={n:1,at:0};
let H4N=3,QJ=false,QDF={v:1,at:0},QOK=0,QBJ={v:0,at:0};
function qStop(){clearInterval(QT);QT=0;clearInterval(QC);QC=0;if(QU){try{QU()}catch(e){__ce(e)}QU=null}if(QR){try{QR.leave()}catch(e){__ce(e)}QR=null}QMAP={}}
async function quickMatch(m4){
 QM4=!!m4;QN=QM4?4:3;qStop();QDONE=0;QDF={v:1,at:0};QOK=0;QBJ={v:0,at:0};const me={by:ME.id,nick:ME.nick,at:Date.now()};
 let ln=0;const draw=n=>{if(n===ln)return;ln=n;const b=shell("Eşleşme Aranıyor","Online bekleyen oyuncular eşleştiriliyor",`<div class="pl"><div class="pr2"><b>🔎 Bekleyen oyuncu: ${n} / ${QN}</b></div></div><div class="qcd" id="qcd"></div><div id="qok"></div><div id="qdf"></div><div class="sr">${QN}. oyuncu gelirse oyun hemen başlar.</div><div id="qbo"></div>${btn("‹","Aramayı İptal Et")}`);wire(b,[()=>{qStop();home()}]);cd()};
 const cd=()=>{const el=$("qcd");if(!el)return;const r=QS.n>=2&&QS.n<QN?Math.max(0,Math.min(20,Math.ceil((20000-(Date.now()-QS.at))/1000))):0,k=QS.n>=QN?"f":QS.n<2?"s":(r>0?"c":"x")+QS.n;if(el.dataset.k!==k){el.dataset.k=k;el.innerHTML=k=="f"?'<small>Oyuncular bulundu, oyun başlıyor…</small>':k=="s"?'<small>Rakip aranıyor…</small>':r>0?`<div class="qn"></div><small>saniye içinde ${QS.n+1}. oyuncu aranıyor</small><div class="qbar"><i></i></div>`:'<small>'+(QS.n+1)+'. oyuncu bulunamadı</small>'}if(r>0){const q=el.querySelector(".qn");if(q.textContent!==String(r)){q.textContent=r;el.querySelector(".qbar i").style.transform=`scaleX(${r/20})`}};
 {const qo=$("qok");if(qo){const due=QS.n>=2&&QS.n<QN,key=due?QOK+"|"+(QS.ok||[]).join(""):"";if(qo.dataset.k!==key){qo.dataset.k=key;if(!due)qo.innerHTML="";else{const nm=QS.nm||[];qo.innerHTML=`<div class="qok"><b>${QS.n} kişi + ${QN-QS.n} bot ile başlansın mı?</b><small>Beklemek istemiyorsanız iki oyuncu da onaylayınca oyun hemen başlar.</small><div class="qokp">${Array.from({length:QS.n},(_,i)=>i).map(i=>`<span class="${QS.ok&&QS.ok[i]?"on":""}">${QS.ok&&QS.ok[i]?"✓ ":""}${escH(nm[i]||"Oyuncu")}</span>`).join("")}</div>${QOK?'<small class="qokw">Onayladın · diğer oyuncu bekleniyor</small>':btn("⚡","Hızlı Başla","Botla hemen başla","main")}</div>`;const bb=qo.querySelector("button.mi");if(bb)bb.onclick=()=>{sfx("tikla");QOK=1;try{QR&&QR.emit("m",{t:"q",nick:ME.nick,at:me.at,v:VER,df:QDF.v,dfa:QDF.at,bj:QBJ.v,bja:QBJ.at,ok:1}).catch(()=>{})}catch(e){__ce(e)}if(QMAP[ME.id])QMAP[ME.id].ok=1;QS.ok=QS.ok||[0,0];const L=live();QS.ok=L.slice(0,Math.min(L.length,QN-1)).map(x=>x.ok?1:0);cd()}}}}}const qd=$("qdf");if(qd){if(QS.n==2&&!QM4){if(!qd.firstChild){qd.innerHTML=`<div class="sr"><span>Bot zorluğu</span><div class="seg">${["Kolay","Orta","Zor"].map((n,i)=>`<button data-i="${i}">${n}</button>`).join("")}</div></div><div class="sr"><span>Bot joker kullansın</span><div class="seg">${["Hayır","Evet"].map((n,i)=>`<button data-j="${i}">${n}</button>`).join("")}</div></div>`;qd.querySelectorAll("button").forEach(x=>x.onclick=()=>{sfx("tikla");if(x.dataset.j!=null)QBJ={v:+x.dataset.j,at:Date.now()};else QDF={v:+x.dataset.i,at:Date.now()};try{QR&&QR.emit("m",{t:"q",nick:ME.nick,at:me.at,v:VER,df:QDF.v,dfa:QDF.at,bj:QBJ.v,bja:QBJ.at}).catch(()=>{})}catch(e){__ce(e)}cd()})}qd.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x.dataset.j!=null?+x.dataset.j===QBJ.v:+x.dataset.i===QDF.v))}else if(qd.firstChild)qd.innerHTML=""}const bo=$("qbo");if(bo){if(QS.n==1&&Date.now()-me.at>=30000){if(!bo.firstChild){bo.innerHTML=btn("🤖","Botlarla Oyna","Rakip çıkmadı · kupa verilmez");bo.querySelector("button").onclick=()=>{sfx("tikla");qStop();$("menu").style.display="none";if(QM4)M4REQ=true;start()}}}else if(QS.n>1)bo.innerHTML=""}};
 draw(1);
 try{QR=await API.room.join(QM4?"fa-eslesme4":"fa-eslesme")}catch(e){return unavailable("Eşleşme odasına bağlanılamadı.")}
 const live=()=>{const now=Date.now();Object.keys(QMAP).forEach(k=>{if(now-QMAP[k].seen>6000&&k!==ME.id)delete QMAP[k]});QMAP[ME.id]={by:ME.id,nick:ME.nick,at:me.at,seen:now,ok:QOK};return Object.values(QMAP).sort((a,b)=>a.at-b.at||(a.by<b.by?-1:1))};
 QU=QR.on("m",m=>{const d=m.data;if(!d||QDONE)return;
  if(d.t=="q"&&m.by&&m.by!==ME.id&&d.v===VER){QMAP[m.by]={by:m.by,nick:String(d.nick||"?").slice(0,14),at:+d.at||0,seen:Date.now(),ok:d.ok?1:0,df:[0,1,2].includes(d.df)?d.df:1,bj:d.bj===1?1:0}}
  else if(d.t=="found"&&Array.isArray(d.to)&&d.to.includes(ME.id)&&m.by!==ME.id){QDONE=1;const c=String(d.code||"");qStop();if(/^[a-z0-9]{5}$/.test(c)){QJ=true;joinRoom(c,"")}}});
 const tick=async()=>{if(QDONE||!QR)return;try{QR.emit("m",{t:"q",nick:ME.nick,at:me.at,v:VER,df:QDF.v,dfa:QDF.at,bj:QBJ.v,bja:QBJ.at,ok:QOK}).catch(()=>{})}catch(e){__ce(e)}
  let L=live();if(L.length<2&&QOK){QOK=0;L=live()}QS={n:L.length,at:L.length>=2?Math.max(L[0].at,L[1].at):L[0].at,ok:L.slice(0,Math.min(L.length,QN-1)).map(x=>x.ok?1:0),nm:L.slice(0,Math.min(L.length,QN-1)).map(x=>x.by===ME.id?"Sen":x.nick)};draw(Math.min(L.length,QN));cd();
  const n=L.length;
  if(QM4){if(L[0].by===ME.id&&(n>=4||(n>=2&&L.slice(0,n).every(x=>x.ok)))){QDONE=1;qStop0(L.slice(0,Math.min(n,4)),4)}return}
  if(L[0].by===ME.id&&(n>=3||(n==2&&L[0].ok&&L[1].ok))){QDONE=1;const grp=L.slice(0,n>=3?3:2),mode=n>=3?3:2;qStop0(grp,mode)}};
 QT=setInterval(tick,1500);QC=setInterval(cd,250);tick()}
async function qStop0(grp,mode){const R=QR;clearInterval(QT);QT=0;if(QU){try{QU()}catch(e){__ce(e)}QU=null}QR=null;
 await hostRoom(mode,"",true);if(H&&mode==4){H.need=grp.length-1;H.qord=grp.slice(1).map(x=>x.by)}if(H&&mode==2){H.df=QDF.v;H.bj=QBJ.v;const o=grp.find(x=>x.by!==ME.id),q=o&&QMAP[o.by];H.qv=q?{df:q.df,bj:q.bj}:{df:1,bj:0}}const code=H&&H.code;
 if(R&&code){for(let i=0;i<4;i++){try{await R.emit("m",{t:"found",to:grp.map(x=>x.by).filter(x=>x!==ME.id),code})}catch(e){__ce(e)}await new Promise(r=>setTimeout(r,700))}}
 try{R&&R.leave()}catch(e){__ce(e)}QMAP={}}
const TMC=["#3b82f6","#ef4444"];
function tmCss(){if(document.getElementById("tmcss"))return;const e=document.createElement("style");e.id="tmcss";e.textContent=".tmw{display:flex;gap:10px;margin:6px 0 10px;width:100%}.tmc{flex:1;min-width:0;border-radius:16px;padding:9px 8px 10px;border:2px solid var(--c);background:linear-gradient(180deg,color-mix(in srgb,var(--c) 26%,#0b2238),#0b2238 85%);cursor:pointer;transition:transform .28s cubic-bezier(.2,1.4,.4,1),box-shadow .3s,filter .3s;filter:saturate(.75) brightness(.9);-webkit-tap-highlight-color:transparent}.tmc.me{transform:scale(1.04);filter:none;box-shadow:0 0 0 3px #ffffff30,0 0 22px color-mix(in srgb,var(--c) 70%,transparent)}.tmc:active{transform:scale(.96)}.tmc h5{margin:0 0 4px;font-size:13px;letter-spacing:.6px;text-align:center;color:#fff;display:flex;align-items:center;justify-content:center;gap:6px}.tmc h5 i{width:9px;height:9px;border-radius:50%;background:var(--c);box-shadow:0 0 8px var(--c)}.tmp{height:34px;border-radius:10px;margin-top:6px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;color:#ffffff80;background:#ffffff0f;border:1.5px dashed #ffffff40;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;padding:0 6px}.tmp.f{border:0;color:#fff;background:linear-gradient(180deg,var(--c),color-mix(in srgb,var(--c) 60%,#000));animation:tpop .38s cubic-bezier(.2,1.7,.4,1)}.tmp.b{opacity:.55;font-weight:700}@keyframes tpop{from{transform:scale(.35) translateY(-16px);opacity:0}to{transform:none;opacity:1}}.tmn{font-size:12px;opacity:.75;text-align:center;margin:0 0 6px}";document.head.appendChild(e)}
const tmCnt=t=>(H.hT===t?1:0)+RS().filter(x=>H.slots[x]&&H.slots[x].nick&&H.slots[x].tm===t).length;
function tmHtml(P,mine,bots){tmCss();return'<div class="tmw">'+[0,1].map(t=>{const L=P.filter(x=>x[1]===t);return'<div class="tmc'+(mine===t?" me":"")+'" data-t="'+t+'" style="--c:'+(window.PMN&&mine!=null?cv(CL[window.PMN[mine===t?0:1]]):TMP?cv(CL[TMP[t]]):TMC[t])+'"><h5><i></i>TAKIM '+(t+1)+"</h5>"+[0,1].map(i=>L[i]?'<div class="tmp f">'+esc(L[i][0])+(L[i][2]?" (sen)":"")+"</div>":'<div class="tmp'+(bots?" b":"")+'">'+(bots?"Bot":"Boş")+"</div>").join("")+"</div>"}).join("")+"</div>"}
function tmOvl(msg,sub,yes,no,fy,fn){if(!document.getElementById("tmocss")){const c=document.createElement("style");c.id="tmocss";c.textContent=".tmo{position:fixed;inset:0;z-index:9000;background:#000b;display:flex;align-items:center;justify-content:center;padding:18px;pointer-events:auto;animation:tmoi .25s ease-out}.tmo .tmk{width:min(360px,100%);box-sizing:border-box;padding:22px 20px 18px;border-radius:22px;text-align:center;color:#fff;background:linear-gradient(160deg,#17517f,#0b2a47 70%);border:1px solid #ffffff2e;box-shadow:0 18px 50px #000a,inset 0 1px 0 #ffffff22;display:flex;flex-direction:column;align-items:center;gap:8px;animation:tmop .35s cubic-bezier(.2,1.2,.3,1)}.tmo .tmg{width:54px;height:54px;border-radius:50%;background:#ffffff14;border:1px solid #ffffff33;display:flex;align-items:center;justify-content:center;margin-bottom:2px}.tmo .tmg svg{width:30px;height:30px;fill:none;stroke:#ffd45a;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.tmo b{font-size:18px;line-height:1.25}.tmo p{margin:0;font-size:13.5px;opacity:.8;line-height:1.4}.tmo button{width:100%;justify-content:center;margin:0}.tmo .tmb{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:8px}@keyframes tmoi{from{opacity:0}to{opacity:1}}@keyframes tmop{from{opacity:0;transform:translateY(14px) scale(.94)}to{opacity:1;transform:none}}";document.head.appendChild(c)}
 const e=document.createElement("div");e.className="tmo";e.innerHTML='<div class="tmk"><div class="tmg"><svg viewBox="0 0 24 24"><rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V5M9.5 13h.01M14.5 13h.01M9 16.5h6M3 13v3M21 13v3"/><circle cx="12" cy="4" r="1"/></svg></div><b>'+esc(msg)+'</b><p>'+esc(sub)+'</p><div class="tmb"><button class="mi main" id="tmy">'+esc(yes)+'</button><button class="mi" id="tmn">'+esc(no)+'</button></div></div>';document.body.appendChild(e);e.querySelector("#tmy").onclick=()=>{sfx("tikla");e.remove();fy()};e.querySelector("#tmn").onclick=()=>{sfx("tikla");e.remove();fn&&fn()};return e}
function triBotAsk(now){if(!H||H.started||H.mode!=3||document.getElementById("tmbq"))return;const n=1+RS().filter(x=>H.slots[x]&&H.slots[x].nick).length;if(n!=2){if(!now&&n<3)H.botT=window.setTimeout(triBotAsk,60000);return}tmOvl("Boş yer botla doldurulsun mu?","2 oyuncu hazır, kalan 1 yer bot ile doldurulur.","Botla Başla","Oyuncu Beklemeye Devam Et",()=>startHost(true),()=>{H&&(H.botT=window.setTimeout(triBotAsk,60000))}).id="tmbq"}
function tmBotAsk(){if(!H||H.started||!M4ON||document.getElementById("tmbq"))return;const n=1+RS().filter(x=>H.slots[x]&&H.slots[x].nick).length;if(n<2||n>=4)return;tmOvl("Takım botlarla tamamlansın mı?",n+" oyuncu hazır, kalan "+(4-n)+" yer bot ile doldurulur.","Botlarla Başla","Oyuncu Beklemeye Devam Et",()=>startHost(true),()=>{H&&(H.botT=window.setTimeout(tmBotAsk,60000))}).id="tmbq"}
async function hostRoom(mode,pw,auto){
 sessSet(null);const code=rc();
 try{room=await API.room.join("fa-"+code)}catch(e){return createScreen()}
 OL.on=true;OL.g=false;OL.rem=[null,null,null];M4ON=mode==4;H={code,mode,pw,need:mode==4?(H4N||3):mode==2?1:2,slots:{1:null,2:null,3:null},started:false,auto:!!auto,hT:0};
 if(M4ON&&!auto)H.botT=window.setTimeout(tmBotAsk,60000);if(mode==3&&!auto)H.botT=window.setTimeout(triBotAsk,60000);
 subs=[room.on("m",hostMsg),room.onPeers(ch=>ch.left.forEach(p=>peerLeft(p.peer)))];
 hostLobby();if(PENDINV.length&&!auto){const l=PENDINV;PENDINV=[];l.forEach(f=>sendInv(f))}}
function hostLobby(){
 if(!H)return;
 if(M4ON&&!H.auto){const P=[[ME.nick,H.hT,1]].concat(RS().filter(x=>H.slots[x]&&H.slots[x].nick).map(x=>[H.slots[x].nick,H.slots[x].tm,0])),n=P.length;
  const b=rshell("Oda Hazır","Takım Savaşı · arkadaşlarını bekle",`<div class="rg"><div>${rCode(H.code,H.pw,"Kodu arkadaşlarına söyle")}</div><div><div class="rl2">Takımını Seç<em>${n} / 4 oyuncu</em></div>${tmHtml(P,H.hT,false)}<div class="rrow">${btn("▶","Oyunu Başlat",n>=2?(n<4?"Boş yerlere bot gelir":""):"En az 2 oyuncu gerekli","main")}${SBX()?btn("👥","Davet Et","","rsm"):""}</div></div></div>${btn("‹","Odayı Kapat")}`);
  const st=b.querySelector("button.mi.main");if(n<2){st.disabled=true;st.style.opacity=.5}
  b.querySelectorAll(".tmc").forEach(c=>c.onclick=()=>{const t=+c.dataset.t;if(H.hT===t||tmCnt(t)>=2){sfx("no");return}sfx("tikla");H.hT=t;hostLobby()});
  wire(b,SBX()?[()=>startHost(false),()=>friendsScreen("lobby"),back]:[()=>startHost(false),back]);lobbySend();return}
 const n=RS().filter(s=>H.slots[s]&&H.slots[s].nick).length;
 if(H.auto){
  const b=rshell("Oyuncular Bağlanıyor","Oyun otomatik başlayacak",`<div class="pl">${[rSlot(ME.nick,["Sen"])].concat(RS().slice(0,H.need).map(s=>rSlot(H.slots[s]?H.slots[s].nick||"":""))).join("")}${H.mode==2?rBot():""}</div>${btn("‹","Ayrıl")}`);
  wire(b,[back]);if(n>=H.need&&!H.started&&!H.autoT)H.autoT=window.setTimeout(()=>startHost(true),1500);
  if(!H.fbT)H.fbT=window.setTimeout(()=>{if(H&&!H.started){leave();window.setTimeout(()=>{ME.id&&quickMatch(QM4)},400)}},20000);
  lobbySend();return}
 const b=rshell("Oda Hazır",H.mode==3?"3 Kişilik · arkadaşlarını bekle":"Arkadaşını bekle",`<div class="rg"><div>${rCode(H.code,H.pw,"Kodu arkadaşlarına söyle")}</div><div><div class="rl2">Oyuncular<em>${n+1} / ${H.need+1}</em></div><div class="pl">${[rSlot(ME.nick,["Ev sahibi","Sen"])].concat(RS().slice(0,H.need).map(s=>rSlot(H.slots[s]?H.slots[s].nick||"":null))).join("")}${H.mode==2?rBot():""}</div>${H.mode==2?`<div class="sr"><span>Bot zorluğu</span><div class="seg" id="odf">${["Kolay","Orta","Zor"].map((n,i)=>`<button data-i="${i}" class="${i==(H.df==null?1:H.df)?"on":""}">${n}</button>`).join("")}</div></div><div class="sr"><span>Bot joker kullansın</span><div class="seg" id="obj">${["Hayır","Evet"].map((n,i)=>`<button data-j="${i}" class="${i==(H.bj||0)?"on":""}">${n}</button>`).join("")}</div></div>`:""}<div class="rrow">${btn("▶","Oyunu Başlat",n>=H.need?"":(H.mode==3&&n>=1?"Boş yer bot ile doldurulur":"Oyuncular bekleniyor"),"main")}${SBX()?btn("👥","Davet Et","","rsm"):""}</div></div></div>${btn("‹","Odayı Kapat")}`);
 const st=b.querySelector("button.mi.main");if(n<(H.mode==3?1:H.need)){st.disabled=true;st.style.opacity=.5}
 document.querySelectorAll("#odf button").forEach(x=>x.onclick=()=>{H.df=+x.dataset.i;sfx("tikla");document.querySelectorAll("#odf button").forEach(y=>y.classList.toggle("on",y===x))});document.querySelectorAll("#obj button").forEach(x=>x.onclick=()=>{H.bj=+x.dataset.j;sfx("tikla");document.querySelectorAll("#obj button").forEach(y=>y.classList.toggle("on",y===x))});
 wire(b,SBX()?[startHost,()=>friendsScreen("lobby"),back]:[startHost,back]);if(H.auto&&n>=H.need&&!H.started&&!H.autoT)H.autoT=window.setTimeout(startHost,2500);
 lobbySend()}
function startHost(ok4){if(!H||H.started)return;const n=RS().filter(s=>H.slots[s]&&H.slots[s].nick).length;
 if(M4ON){if(n<1)return;if(n<3&&!ok4)return tmBotAsk();clearTimeout(H.botT);document.querySelectorAll("#tmbq").forEach(e=>e.remove());
  const A=RS().filter(x=>H.slots[x]&&H.slots[x].nick&&H.slots[x].tm===H.hT),B=RS().filter(x=>H.slots[x]&&H.slots[x].nick&&H.slots[x].tm!==H.hT),NS={1:null,2:null,3:null},NR=[null,null,null,null],mv=(o,t)=>{NS[t]=H.slots[o];NR[t]=OL.rem[o]};
  if(A[0]!=null)mv(A[0],2);if(B[0]!=null)mv(B[0],1);if(B[1]!=null)mv(B[1],3);
  H.slots=NS;OL.rem=NR;OL.rem.length=4;}
 else if(n<H.need){if(H.mode==3&&n>=1&&!H.auto){if(ok4!==true)return triBotAsk(true);H.mode=2;H.need=1;clearTimeout(H.botT);document.querySelectorAll("#tmbq").forEach(e=>e.remove())}else return}H.started=true;if(window.__DF0==null)window.__DF0=DF;let vr=null;if(H.mode==2){const gv=Object.values(H.vv||{})[0]||H.qv||{df:1,bj:0},sl=RS().find(x=>H.slots[x]&&H.slots[x].nick),rd=voteRes(H.df==null?1:H.df,gv.df==null?1:gv.df,3),rb=voteRes(H.bj?1:0,gv.bj?1:0,2);H.df=rd.v;H.bj=rb.v;vr={d:rd,b:rb,n:[ME.nick,sl?H.slots[sl].nick:""]}}DF=H.mode==2&&H.df!=null?H.df:1;if(window.__BJ0==null)window.__BJ0=BJ;BJ=H.mode==2?(H.bj||0):0;const go=()=>{if(!H)return;menu().style.display="none";startResync();start()};if(vr){const ms=voteFx(vr,0);RS().forEach(k=>OL.rem[k]&&send(k,{t:"vfx",a:[vr]}));window.setTimeout(go,ms)}else go()}
function lobbySend(){if(!H)return;if(M4ON&&!H.pc)H.pc=rnd([0,1,2]);if(M4ON)TMP=H.pc;const names=[ME.nick].concat(RS().map(s=>H.slots[s]&&H.slots[s].nick||null)),tm=M4ON?[H.hT].concat(RS().map(s=>H.slots[s]?H.slots[s].tm:null)):undefined;RS().forEach(s=>{const r=H.slots[s];if(r&&r.nick&&r.peer)room.emit("m",{t:"lobby",to:r.peer,names,tm,pc:M4ON?H.pc:undefined,mode:H.mode,auto:H.auto?1:0,s:++seq}).catch(()=>{})})}
async function hostMsg(m){
 const d=m.data;if(!d||(m.isMe&&m.sameTab))return;
 if(d.t=="hb"){if(H&&H.started&&H.code&&m.by&&m.by!==ME.id&&((d.ep|0)>(H.ep|0)||((d.ep|0)==(H.ep|0)&&String(m.by)<String(ME.id))))rejoin(H.code,H.pw);return}
 if(d.t=="hello")return admit(m,d);
 if(d.t=="team"){if(!H||H.started||!M4ON)return;const s=RS().find(x=>H.slots[x]&&H.slots[x].peer===m.peer);if(s&&H.slots[s].nick&&(d.x===0||d.x===1)&&H.slots[s].tm!==d.x&&tmCnt(d.x)<2){H.slots[s].tm=d.x;hostLobby()}return}
if(d.t=="vote"){const s=H&&RS().find(x=>H.slots[x]&&H.slots[x].peer===m.peer);if(s){H.vv=H.vv||{};H.vv[s]={df:[0,1,2].includes(d.df)?d.df:1,bj:d.bj===1?1:0}}return}
if(d.t=="jk"){const p=PEND[d.id],r=p&&OL.rem[p.slot];if(p&&r&&r.peer===m.peer&&p.gid===GID&&typeof d.k=="number")OLH.jk(p.slot,d.k,d.id,Array.isArray(d.x)?d.x.slice(0,2).map(String):undefined);return}
if(d.t=="mj"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(!s)return;const x=typeof d.x=="number"?d.x:null;if(d.k==12)KUMA[s]=d.v?1:0;else if(d.k==11)DBL2[s]=x;else if(d.k==10&&x!=null)trapSet(s,x);else if(d.k==16&&x!=null)shlSet(s,x);return}if(d.t=="jl"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&window.JSR)JSR(s,jlOk(d.jl));return}if(d.t=="chat"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&/^[peqf]$/.test(d.k)&&window.CHATSHOW){CHATSHOW(s,d.k,+d.i);RS().forEach(x=>{if(x!=s&&OL.rem[x])send(x,{t:"chat",a:[pm(s,x),d.k,d.i|0]})})}return}if(d.t=="cj"){const s=RS().find(x=>OL.rem[x]&&OL.rem[x].peer===m.peer);if(s&&JK[s]&&JK[s][7])ARM[s]=d.v?1:0;return}
if(d.t=="pk"){const p=PEND[d.id],r=p&&OL.rem[p.slot];if(p&&r&&r.peer===m.peer&&p.gid===GID&&p.onpk){const f=p.onpk;p.onpk=null;f(d.ok,d.c)}return}
 if(d.t=="a"){const p=PEND[d.id],r=p&&OL.rem[p.slot];if(p&&r&&r.peer===m.peer&&p.gid===GID){clearTimeout(p.tm);delete PEND[d.id];const v=d.v,ms=d.ms;p.cb(v==null||typeof v=="boolean"||(typeof v=="number"&&isFinite(v))?v:typeof v=="string"?v.slice(0,40):undefined,ms==null?ms:Math.max(0,Math.min(+ms||0,p.T||60000)))}return}
 if(d.t=="bye")peerLeft(m.peer)}
async function admit(m,d){
 const rep=(o)=>room.emit("m",Object.assign({to:m.peer,s:++seq},o)).catch(()=>{}),deny=w=>rep({t:"deny",why:w});
 if(!H)return;
 if(d.v!==VER)return deny("Sürümler eşleşmiyor (oda: v"+VER+", sen: v"+(d.v||"?")+"). Odaya katılan tüm oyuncuların oyunu güncel sürümde olduğundan emin olun.");
 const ex=RS().find(s=>H.slots[s]&&H.slots[s].peer===m.peer);if(ex&&H.slots[ex].nick)return rep({t:"welcome",slot:ex,mode:H.mode,v:VER});if(ex)return;
 if(H.started){const o=RS().find(x=>H.slots[x]&&H.slots[x].by===m.by&&H.slots[x].peer!==m.peer),g=H.gone&&H.gone[m.by],s0=o||(g&&g.s);if(!s0||!m.by)return deny("Oyun çoktan başladı.");
  const nick=(o?H.slots[o].nick:g.nick)||"Oyuncu";if(H.gone)delete H.gone[m.by];const sn=seenDec(d.sn);H.slots[s0]={peer:m.peer,by:m.by,nick,sn};OL.rem[s0]={peer:m.peer,by:m.by,nick,sn};if(M4ON){B4[s0]=false;M4P[s0]=nick;OLH.m4ref()}else{BOT[s0]=false;NM[s0]=nick}barNm();
  Object.keys(PEND).forEach(id=>{const p=PEND[id];if(p.slot===s0){clearTimeout(p.tm);delete PEND[id];p.cb(undefined)}});
  rep({t:"welcome",slot:s0,mode:H.mode,resume:1,v:VER});
  const nm=NM.slice();nm[0]=ME.nick;window.setTimeout(()=>{if(!H||!OL.rem[s0])return;{const pl=M4ON?OLH.m4init(s0,H.pm):{t:"init",a:[{pm:H.pm||[0,1,2],nm,bot:BOT.slice(),ord:ord.map(x=>pm(x,s0)),u:seatU(s0),mid:OL.mid}]};pl.a[0].jk=JK[s0]?JK[s0].slice():null;pl.a[0].trp=Object.keys(TRP).filter(k=>TRP[k]===s0||(M4ON&&TRP[k]===(s0&1))).map(Number);send(s0,pl)}RS().forEach(x=>OL.rem[x]&&x!=s0&&send(x,M4ON?OLH.m4nm(x):{t:"nm",a:[nmFor(x),botFor(x)]}));note("📡",nick.toUpperCase()+" GERİ DÖNDÜ","Oyuna devam ediyor","#3fb950",2400);dirty=true;flush()},400);return}
 if(!m.by)return deny("Kimlik doğrulanamadı.");
 if(H.pw&&d.pw!==netSafe(H.pw))return deny("Oda şifresi yanlış.");
 const H0=H;let s=RS().slice(0,H.need).find(x=>!H.slots[x]);if(M4ON&&H.qord){const qi=H.qord.indexOf(m.by);if(qi<0)return deny("Oda dolu.");s=qi+1;if(H.slots[s])return deny("Oda dolu.")}if(!s)return deny("Oda dolu.");
 H.slots[s]={peer:m.peer,by:m.by,nick:null,sn:seenDec(d.sn),tm:M4ON?(H.qord?s&1:(tmCnt(0)<=tmCnt(1)&&tmCnt(0)<2?0:1)):0};
 try{
  const pd=await API.db.doc("players/"+m.by).get(),ad=await API.db.doc("approved/"+m.by).get();
  if(!pd.exists){H.slots[s]=null;return deny("Önce takma ad kaydı yapmalısın (Online Oyna menüsü).")}
  if(H!==H0)return;/* oda beklerken kapandı */
  const a=ad.exists?ad.data():null;
  if(a&&a.ok===false){H.slots[s]=null;return deny("Erişimin kapalı.")}
  H.slots[s].nick=String(pd.data().nick||"Oyuncu").slice(0,14);
 }catch(e){if(H&&H===H0)H.slots[s]=null;return deny("Doğrulama başarısız.")}
 if(H!==H0||!H.slots[s])return;
 OL.rem[s]={peer:m.peer,by:m.by,nick:H.slots[s].nick,sn:H.slots[s].sn};
 rep({t:"welcome",slot:s,mode:H.mode,v:VER});hostLobby()}
function peerLeft(peer){
 if(!H)return;const s=RS().find(x=>H.slots[x]&&H.slots[x].peer===peer);if(!s)return;
 if(!H.started){H.slots[s]=null;OL.rem[s]=null;return hostLobby()}
 const nick=OL.rem[s]?OL.rem[s].nick:"";const by0=H.slots[s].by;(H.gone=H.gone||{})[by0]={s,nick};H.slots[s]=null;OL.rem[s]=null;if(M4ON){OLH.m4bot(s,nick)}else{BOT[s]=true;NM[s]=bnm(s)}window.JSLEFT&&JSLEFT(s);RNK[s]=nick;barNm();
 Object.keys(PEND).forEach(id=>{const p=PEND[id];if(p.slot===s){clearTimeout(p.tm);delete PEND[id];p.cb(undefined)}});
 RS().forEach(x=>OL.rem[x]&&send(x,M4ON?OLH.m4nm(x):{t:"nm",a:[nmFor(x),botFor(x)]}));
 note("📡",nick.toUpperCase()+" AYRILDI","Yerine bot devam ediyor","#8a8f98",2400)}
const RNK={},bnm=s=>"Bot "+CN[+String(COL[s]).slice(-1)];
const nmFor=G=>[0,1,2].map(i=>i==0?"Sen":(i+G)%3==0?ME.nick:NM[(i+G)%3]),botFor=G=>[0,1,2].map(i=>BOT[(i+G)%3]);
function startResync(){clearInterval(resync);resync=setInterval(()=>{if(OL.on&&!OL.g&&H&&H.started){dirty=true;flush();if(room)room.emit("m",{t:"hb",ep:H.ep||0,hu:[ME.id].concat(RS().map(x=>H.slots[x]&&H.slots[x].by).filter(Boolean)),s:++seq}).catch(()=>{})}},4000)}
const send=(slot,o)=>{const r=OL.rem[slot];if(!r||!room)return;room.emit("m",Object.assign({s:++seq,to:r.peer},o)).catch(()=>{})};
const ev=(t,a)=>RS().forEach(s=>OL.rem[s]&&send(s,{t,a:MA[t]?MA[t](a,s):a}));
const MA={
 note:(a,G)=>[a[0],a[1],mapTok(a[2],G),a[3],a[4]],
 atkAnim:(a,G)=>[pm(a[0],G),pm(a[1],G)],
 atkMark:(a,G)=>[pm(a[0],G),a[1],a[3]],
 castleFall:(a,G)=>[a[0],pm(a[1],G),a[2],a[3]],
 showEnd:(a,G)=>[pm(a[0],G),a[1],!!elim[M4ON?G&1:G]],
 watch:(a,G)=>[a[0],pm(a[1],G),pm(a[2],G),a[3],a[4],a[5]],
 jkBadge:(a,G)=>[pm(a[0],G),a[1]],
 goldAnim:(a,G)=>[a[0].map(x=>pm(x,G))],
 duelCue:(a,G)=>[a[0].map(x=>pq(x,G))],
 bn:(a,G)=>[a[0]==null?null:mapTok(a[0],G)]};
function snap(){if(!OL.on||OL.g||!H||!H.started)return;dirty=true;if(!dTm)dTm=setTimeout(()=>{dTm=null;flush()},40)}
function flush(){if(!dirty)return;dirty=false;if(dTm){clearTimeout(dTm);dTm=null}
 if(M4ON)return RS().forEach(G=>{if(!OL.rem[G])return;const L=x=>pm(x,G),A=a=>[0,1].map(i=>a[i^(G&1)]);send(G,{t:"snap",a:[{st:[0,1,2,3].map(i=>STS[(i+G)%4]),ph,round,oi:pq(oi,G),turn:L(turn),ord:[0,1,2,3].map(i=>L(ord[(i+G)%4])),elim:A(elim),bonus:A(bonus),lr,R:RG.map(r=>[L(r.o),r.cap?1:0,r.hp||0,r.v||0,L(r.ruin),r.km?1:0,r.sh?1:0]),jk:[0,1,2,3].map(i=>JK[(i+G)%4]),trp:Object.keys(TRP).map(k=>[+k,L(TRP[k])])}]})});
 RS().forEach(G=>{if(!OL.rem[G])return;const L=x=>pm(x,G),A=a=>[0,1,2].map(i=>a[(i+G)%3]);
  send(G,{t:"snap",a:[{st:A(STS),ph,round,oi,turn:L(turn),ord:ord.map(L),elim:A(elim),bonus:A(bonus),lr,R:RG.map(r=>[L(r.o),r.cap?1:0,r.hp||0,r.v||0,L(r.ruin),r.km?1:0,r.sh?1:0]),jk:[0,1,2].map(i=>JK[(i+G)%3]),trp:Object.keys(TRP).map(k=>[+k,L(TRP[k])])}]})})}
function ask(slot,pl,T,cb){flush();const r=OL.rem[slot],gid=GID;if(!r){window.setTimeout(()=>gid===GID&&cb(undefined),0);return}
 const id=++AID,p=PEND[id]={slot,cb,gid};p.t0=performance.now();p.T=T;p.to=()=>{if(PEND[id]){delete PEND[id];if(gid===GID)cb(undefined)}};p.tm=window.setTimeout(p.to,T);send(slot,Object.assign({t:"ask",id},pl))}
function bn(ex,text){BNON=text!=null;
 if(text==null){showBn(null);RS().forEach(s=>OL.rem[s]&&send(s,{t:"bn",a:[null]}));return}
 if(!ex.includes(0))showBn(text);else showBn(null);
 RS().forEach(s=>OL.rem[s]&&(ex.includes(s)?send(s,{t:"bn",a:[null]}):send(s,{t:"bn",a:[mapTok(text,s)]})))}
function showBn(t){if(t==null){if(bnEl){bnEl.remove();bnEl=null}return}if(!bnEl){bnEl=document.createElement("div");bnEl.className="wtb";document.body.appendChild(bnEl)}bnEl.textContent="⏳ "+NX(t)}
let SPQ=0,DFR=null,PSS=null,SWS=[],SPYW=null;
function psShow(l){let e=$("pst");if(bnEl)bnEl.style.display=l?"none":"";if(!l){if(e)e.remove();return}if(!e){e=document.createElement("div");e.id="pst";document.body.appendChild(e)}if(e.parentNode!==document.body||e.classList.contains("in")){e.classList.remove("in");document.body.appendChild(e)}e.innerHTML=l.filter(x=>x[0]!=0).map(([w,d])=>`<span class="${d?"dn":""}" style="--c:${cv(COL[M4?w&1:w])}"><i>${(M4?B4[w]:BOT[w])?"🤖":"👤"}</i>${esc(m4n(w))} ${d?"✓ cevapladı":"⏳ düşünüyor"}</span>`).join("")}
function psSend(){psShow(PSS);RS().forEach(s=>OL.rem[s]&&send(s,{t:"ps",a:[PSS?PSS.map(x=>[pq(x[0],s),x[1]]):null]}))}
function dreveal(){const D=DFR;if(!D)return;SPYW=null;clearTimeout(D.tm);DFR=null;OLH.psEnd();const a=D.q[1],picks=D.ps.map(x=>[x,D.pk[x]==null?null:D.pk[x]]).filter(x=>x[1]!=null);
 D.ps.forEach(p=>{if(p==0)window.RVL&&window.RVL({a,picks});else if(OL.rem[p])send(p,{t:"rv",a:[{a,picks:picks.map(x=>[pm(x[0],p),x[1]])}]})});
 [0,1,2].forEach(s=>{if(D.ps.includes(s))return;if(s==0)specE(a,picks);else if(OL.rem[s])send(s,{t:"sqe",a:[a,picks.map(x=>[pm(x[0],s),x[1]])]})})}
function specQ(tt,q,who,vs){seenAdd(q[0]);const d=$("q"),o=q.slice(1).sort(()=>Math.random()-.5),i=tt.indexOf('<span class="qq">'),tok=++SPQ;SPQ=tok;
 d.style.display="flex";sfx("soru_ac");d.innerHTML=`<div class="qh">${vsHTML(vs||{r:"w",l:[who]})}<span class="tm">⏳</span></div><div class="tb"><i id="tf"></i></div><div class="qt">${ct(q[0])}${i<0?tt:tt.slice(i)}</div><div class="qa" id="qa"></div>`;
 jbDrain();tbRun($("tf"),20000);const qa=$("qa");o.forEach((a,n)=>{const b=document.createElement("button");b.dataset.a=a;b.disabled=true;b.innerHTML=`<em>${"ABCD"[n]}</em><span>${esc(a)}</span>`;qa.appendChild(b)});specTap(d,qa,vsNm(vs,who));
 window.__spk=tok;specTimer(d);{const nw=Date.now(),qq=SJQ.filter(z=>nw-z[2]<4000);SJQ=[];qq.forEach(z=>specJ(z[0],z[1],1))}}
let SJQ=[];function specJ(k,x,q){const d=$('q'),qa=$('qa');if(!window.__spk||!d||!qa||d.style.display=='none'){if(!q)SJQ.push([k,x,Date.now()]);return}if(k==0&&Array.isArray(x))[...qa.children].forEach(b=>{if(x.includes(b.dataset.a)){b.disabled=true;b.classList.add('el')}});}
function specExt(){const tf=$("tf");if(!window.__spk||!tf)return;const el=performance.now()-SPT0;SPX+=10000;tbRun(tf,20000+SPX,el);stopTick();const q=$("q");if(q){q.querySelectorAll(".x10").forEach(e=>e.remove());const b=document.createElement("div");b.className="x10";b.textContent="⏱ Ek süre kullanıldı · +10 sn";q.appendChild(b);setTimeout(()=>b.remove(),2600)}}
function specTimer(d){clearInterval(SPI);stopTick();SPX=0;const tm=d.querySelector(".tm"),t0=SPT0=performance.now();if(tm)tm.textContent="20";SPI=setInterval(()=>{const r=Math.max(0,20000+SPX-(performance.now()-t0));if(tm){setTxt(tm,Math.ceil(r/1000));if(r<=5000)tm.classList.add("lo")}if(r<=5960&&r>0)startTick();if(r<=0){clearInterval(SPI);stopTick()}},100)}
function specN(tt,who){const d=$("q"),tok=++SPQ;SPQ=tok;d.style.display="flex";sfx("soru_ac");
 d.innerHTML=`<div class="qh"><span class="chip">👁 ${who.map(w=>esc(m4n(w))).join(" & ")} tahmin ediyor</span><span class="tm">20</span></div><div class="tb"><i id="tf"></i></div><div class="nl"><div class="nc"><div class="qt">${ct(tt)}${tt}</div></div></div>`;
 tbRun($("tf"),20000);window.__spk=tok;specTimer(d)}
function specE(ok,picks){const tok=window.__spk;if(!tok||tok!==SPQ)return;{const q0=$("qa");q0&&q0.classList.add("rv")}clearInterval(SPI);stopTick();{const hs=(picks||[]).filter(x=>!BOT[x[0]]),g=hs.some(x=>x[1]===ok);sfx(g?"ok":hs.length?"no":"sure_doldu")}const d=$("q"),bs=[...d.querySelectorAll("#qa button")];bs.forEach(x=>x.classList.add(x.dataset.a==ok?"good":"dim"));(picks||[]).forEach(([w,c])=>{const x=bs.find(y=>y.dataset.a==c);if(x){x.classList.remove("dim");x.classList.add(c==ok?"good":"bad");x.insertAdjacentHTML("beforeend",pills([w],1))}});{const r={};(picks||[]).forEach(([w,c])=>r[w]=c===ok);vsMark(r)}const tf=$("tf");if(tf)tf.style.animationPlayState="paused";window.setTimeout(()=>{if(SPQ===tok){d.style.display="none";window.__spk=0}},1500)}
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
  if(!L.length){fl.innerHTML='<div class="pr2 em"><b>Henüz arkadaşın yok</b><small>Arkadaş Ekle ile kullanıcı adı yazarak ekleyebilirsin</small></div>';return}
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
 await frLoad(true);draw();looksLoad(FR.list.map(x=>x.id)).then(()=>{if($("frl"))draw()});FRT=setInterval(async()=>{if(!$("frl")){frStop();return}await frLoad(true);draw()},6000)}
async function inviteTo(f,ctx){
 if(!H){PENDINV=[f];GOCREATE=true;frStop();return open()}
 const ok=await sendInv(f);if(!ok)toast("Davet gönderilemedi")}
async function sendInv(f){try{const R=API.room||(API.room=await FA_SRV.use("room"));const c=await R.join("fa-u-"+f.id);await c.emit("m",{t:"inv",code:H.code,pw:H.pw||"",nick:ME.nick,ts:Date.now()});window.setTimeout(()=>{try{c.leave()}catch(e){__ce(e)}},1500);NTF({ic:"inv",t:"Davet gönderildi",s:f.nick+" yanıt verdiğinde burada görünecek",snd:"ok"});return true}catch(e){return false}}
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
async function frNotifyPeer(nick,o0){try{await frLoad(true);const nw=FR.list.filter(x=>x.rel=="out"&&!(o0||[]).includes(x.id)),f=String(nick)[0]=="#"?(nw.length==1?nw[0]:null):FR.list.find(x=>x.nick.toLowerCase()===String(nick).toLowerCase()&&x.rel=="out");if(!f)return;const R=API.room||(API.room=await FA_SRV.use("room"));const c=await R.join("fa-u-"+f.id);await c.emit("m",{t:"frq",ts:Date.now()});window.setTimeout(()=>{try{c.leave()}catch(e){__ce(e)}},1500)}catch(e){__ce(e)}}
async function frAccNotify(id){try{const R=API.room||(API.room=await FA_SRV.use("room"));const c=await R.join("fa-u-"+id);await c.emit("m",{t:"fra",ts:Date.now()});window.setTimeout(()=>{try{c.leave()}catch(e){__ce(e)}},1500)}catch(e){__ce(e)}}
async function frPollIn(){try{blkSync();if(!SBX()||!INV)return;if(OL.on||menu().style.display=="none")return;const l=await frLoad();Object.keys(FRSEEN).forEach(k=>{if(!l.some(f=>f.id===k&&f.rel=="in"))delete FRSEEN[k]});l.filter(f=>f.rel=="in").forEach(f=>frIncoming(f))}catch(e){__ce(e)}}
LOOP(frPollIn,9000);window.setTimeout(frPollIn,4000);
// davet dinleyici
function invStop(){const i=INV;INV=null;if(i){try{i.rm.leave()}catch(e){__ce(e)}}}
async function invStart(){if(INV||!SBX())return;try{const s=await SBX().session();if(!s)return;const R=await FA_SRV.use("room");if(!R)return;const rm=await R.join("fa-u-"+s.user.id);INV={rm,id:s.user.id};rm.on("m",invMsg)}catch(e){INV=null}}
async function invReply(id,ok,why){try{const R=await FA_SRV.use("room");const c=await R.join("fa-u-"+id);await c.emit("m",{t:"invr",ok,why:why||"",ts:Date.now()});window.setTimeout(()=>{try{c.leave()}catch(e){__ce(e)}},1200)}catch(e){__ce(e)}}
const inBusy=()=>menu().style.display=="none"||OL.on;
async function invMsg(m){const d=m.data;if(!d||m.isMe)return;
 if(d.t=="fra"){if(!m.by||Date.now()-(+d.ts||0)>120000)return;const l=await frLoad(true);const f=l.find(x=>x.id===m.by&&x.rel=="friend");if(f)NTF({ic:"ok",t:f.nick+" ile arkadaş oldunuz",s:"Arkadaşlık isteğin kabul edildi",snd:"ok"});return}
 if(d.t=="frq"){if(!m.by||Date.now()-(+d.ts||0)>120000)return;const l=await frLoad(true);frIncoming(l.find(x=>x.id===m.by&&x.rel=="in"),true);return}
 if(d.t=="inv"){if(!m.by||Date.now()-(+d.ts||0)>120000)return;await frLoad(true);const f=FR.list.find(x=>x.id===m.by&&x.rel=="friend");if(!f)return;const code=String(d.code||"");if(!/^[a-z0-9]{5}$/.test(code))return;
  if(inBusy())return invReply(f.id,false,"oyunda");invModal(f,code,String(d.pw||"").slice(0,12))}
 else if(d.t=="invr"){await frLoad();const f=FR.list.find(x=>x.id===m.by);NTF({ic:d.ok?"ok":"no",t:(f?f.nick:"Arkadaşın")+(d.ok?" daveti kabul etti":d.why=="oyunda"?" şu an oyunda":" davetini reddetti"),snd:d.ok?"ok":"tikla"})}}
function invModal(f,code,pw){if(INVM)try{INVM()}catch(e){__ce(e)}
 INVM=NTF({key:"inv",ic:"inv",t:f.nick+" seni oyuna davet ediyor",s:"Oda "+code.toUpperCase(),ms:60000,btns:[{l:"Reddet",fn:()=>{INVM=null;invReply(f.id,false,"")}},{l:"Kabul Et",c:"ok",fn:()=>{INVM=null;invReply(f.id,true,"");RES={c:code,pw};open()}}]})}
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
window.setInterval(async()=>{if(document.hidden)return;const sb=SBX();if(!sb)return;try{const s=await sb.session();if(INV&&(!s||s.user.id!==INV.id))invStop();if(!INV&&s)invStart()}catch(e){__ce(e)}},8000);window.setTimeout(invStart,2500);
let DMS=0;
 async function devMsgs(){const sb=SBX();if(DMS||!sb||!sb.msgMine)return;let a=[];try{a=await sb.msgMine()}catch(e){__ce(e)}if(!a.length||DMS||$("menu").style.display=="none")return;DMS=1;const e=document.createElement("div");e.className="cfm";e.innerHTML=`<div class="cfb"><b>✉ Geliştiriciden bir mesaj var</b><div style="max-height:46vh;overflow:auto;margin:10px 0;text-align:left">${a.map(m=>`<p style="margin:8px 0;padding:10px 12px;border-radius:12px;background:#ffffff1a;font-size:14px;line-height:1.4">${esc(m.msg)}</p>`).join("")}</div><div class="tbn"><button class="sk">Tamam</button></div></div>`;document.body.appendChild(e);sfx("badge");e.querySelector(".sk").onclick=()=>{sfx("tikla");e.remove();sb.msgDone(a.map(m=>m.id)).catch(()=>{}).then(()=>{DMS=0})}}
 let ADMN=0,ADMS=null,ERRN=0;
 function hubPaint(){const N=ADMN+ERRN,bd=(b,n)=>{if(!b)return;const o=b.querySelector(".bdg");if(!n){if(o)o.remove();return}if(o)o.textContent=n;else{const i=document.createElement("i");i.className="bdg";i.textContent=n;b.appendChild(i)}};bd([...document.querySelectorAll("#menu button.mi")].find(x=>{const t=x.querySelector("b");return t&&t.textContent=="Bildirimler"}),N);document.querySelectorAll("#menu .ntb button").forEach(x=>{if(x.dataset.t=="e")bd(x,ERRN);else if(x.dataset.t=="r")bd(x,ADMN)})}
 function admPaint(){hubPaint();const b=document.querySelector('#menu button[data-adm="1"]');if(!b)return;const o=b.querySelector(".bdg"),N=ADMN+ERRN;if(!N){if(o)o.remove();return}if(o)o.textContent=N;else{const i=document.createElement("i");i.className="bdg";i.textContent=N;b.appendChild(i)}}
 async function admBadge(){try{if(localStorage.getItem("fa_adm")!=="1")return}catch(e){return}admPaint();if(ADMS)return;try{API.db=API.db||await FA_SRV.use("db");if(!API.db)return;ADMS=API.db.collection("reports").onSnapshot(sn=>{ADMN=new Set(sn.docs.map(d=>d.data().i)).size;admPaint()});API.db.collection("feedback").onSnapshot(sn=>{let sv=0;try{sv=+localStorage.getItem("fa_errseen")||0}catch(e){__ce(e)}ERRN=sn.docs.map(d=>d.data()).filter(d=>String(d.t||"").startsWith("[Otomatik]")&&(+new Date(d.ts)||d.ts||0)>sv).length;admPaint()})}catch(e){__ce(e)}}
 async function frBadge(){try{admBadge()}catch(e){__ce(e)}try{devMsgs()}catch(e){__ce(e)}const sb=SBX();if(!sb)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;try{dlgLogin()}catch(e){__ce(e)}const l=await frLoad(true);if(Date.now()-KOT>3e5){KOT=Date.now();kupaOvertake();kupaSeason()}const n=l.filter(f=>f.rel=="in").length;const b=document.querySelector('#menu button[data-fr="1"]');if(b&&n&&!b.querySelector(".bdg")){const i=document.createElement("i");i.className="bdg";i.textContent=n;b.appendChild(i)}}

let FBR={};
// ---- KUPA SİSTEMİ ----
const TIERS=[["acemi","Acemi",0],["bronz","Bronz",1100],["gumus","Gümüş",1250],["altin","Altın",1400],["elmas","Elmas",1600],["efsane","Efsane",1800]];
const tierName=c=>(TIERS.find(t=>t[0]==c)||TIERS[0])[1];
const PAL={acemi:["#a8dcb0","#2f6b47"],bronz:["#f4b07a","#8a4b1f"],gumus:["#f7f9fc","#7d8794"],altin:["#ffe47f","#b3820b"],elmas:["#b5f0ff","#2a7fd1"],efsane:["#ff9fe3","#7a2cc8"],yesil:["#94f2ab","#1f8a4c"],mavi:["#93cdff","#1f5fb0"],turuncu:["#ffc884","#d1561f"],mor:["#dcb9ff","#6a2cb8"]};
const GL={trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 5H5v2a3 3 0 0 0 3 3M16 5h3v2a3 3 0 0 1-3 3M11 13h2v3h-2zM8 19h8v-2H8z"/>',flame:'<path d="M12 3c1 3.5 5 5.5 5 10.2a5 5 0 0 1-10 0c0-2 1-3.2 2-4.2 0 2 1 3 2 3 0-3-1-6 1-9z"/>',bolt:'<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',star:'<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',crown:'<path d="M4 18l-1-9 5 4 4-7 4 7 5-4-1 9zM4 20h16v1H4z"/>',gem:'<path d="M7 4h10l4 6-9 11L3 10zM3 10h18M9 4l-2 6 5 11 5-11-2-6"/>',shield:'<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/>',castle:'<path d="M4 20V8h3v2h2V8h6v2h2V8h3v12zM10 20v-5h4v5"/>',swords:'<path d="M5 4l8 8-2 2-8-8V4zM19 4l-8 8 2 2 8-8V4zM6 17l-2 2 2 1 2-2zM18 17l2 2-2 1-2-2z"/>'};
const BD={acemi:["Acemi","","acemi","castle"],ilk_oyun:["İlk Adım","İlk online maçını oyna","mavi","swords"],ilk_zafer:["İlk Zafer","Bir online maç kazan","yesil","trophy"],g10:["Fatih","10 galibiyet","yesil","t:10"],g50:["Komutan","50 galibiyet","altin","t:50"],g100:["Hükümdar","100 galibiyet","efsane","t:100"],o25:["Savaşçı","25 online maç","mavi","t:25"],o100:["Gazi","100 online maç","mor","t:100"],seri3:["Ateş Hattı","Üst üste 3 galibiyet","turuncu","flame"],seri5:["Durdurulamaz","Üst üste 5 galibiyet","turuncu","bolt"],bronz:["Bronz Lig","1100 kupaya ulaş","bronz","shield"],gumus:["Gümüş Lig","1250 kupaya ulaş","gumus","shield"],altin:["Altın Lig","1400 kupaya ulaş","altin","star"],elmas:["Elmas Lig","1600 kupaya ulaş","elmas","gem"],efsane:["Efsane Lig","1800 kupaya ulaş","efsane","crown"],sezon_katilim:["Sezon Katılımı","Bir sezonu oynayarak bitir","mavi","castle"],sezon_top10:["Sezon İlk 10","Sezonu ilk 10'da bitir","gumus","star"],sezon_top3:["Sezon İlk 3","Sezonu ilk 3'te bitir","altin","trophy"],sezon_sampiyon:["Sezon Şampiyonu","Sezonu 1. bitir","efsane","crown"]};
const BLIST=["ilk_oyun","ilk_zafer","g10","g50","g100","o25","o100","seri3","seri5","bronz","gumus","altin","elmas","efsane","sezon_katilim","sezon_top10","sezon_top3","sezon_sampiyon"];
let BU=0;
function badgeSvg(code,sz,lk){const d=BD[code]||BD.acemi,p=PAL[d[2]],id="bg"+(++BU),g=d[3];
 const gl=g.startsWith("t:")?`<text x="24" y="30" text-anchor="middle" font-size="${g.length>4?13:16}" font-weight="900" fill="#fff" stroke="${p[1]}" stroke-width=".7" font-family="Arial,sans-serif">${g.slice(2)}</text>`:`<g transform="translate(9 9.2) scale(1.25)" fill="#fff" stroke="${p[1]}" stroke-width=".5" stroke-linejoin="round" stroke-linecap="round">${GL[g]}</g>`;
 return`<svg class="bsv${lk?" lk":""}" viewBox="0 0 48 48" width="${sz}" height="${sz}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${p[0]}"/><stop offset="1" stop-color="${p[1]}"/></linearGradient><radialGradient id="${id}r" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="${p[0]}"/><stop offset="1" stop-color="${p[1]}"/></radialGradient></defs><circle cx="24" cy="24" r="23" fill="url(#${id})"/><circle cx="24" cy="24" r="23" fill="none" stroke="#0005" stroke-width="1"/><circle cx="24" cy="24" r="18" fill="url(#${id}r)" stroke="#fffa" stroke-width="1.4"/><path d="M9.5 20a15.5 15.5 0 0 1 29 0" fill="none" stroke="#fff7" stroke-width="1.6" stroke-linecap="round"/>${gl}</svg>`}
// Sezon adı yalnızca görünümdür: sunucudaki ilk SZP sezon (ve SZT'ye kadar her sezon) "Sezon Öncesi", sonrası Sezon 1, 2, ...
const SZP=1,SZT=Date.parse("2027-01-01T00:00:00+03:00"),szPre=n=>+n<=SZP||Date.now()<SZT,SZA=["","Anka"],szAd=k=>"Sezon "+k+(SZA[k]?": "+SZA[k]:""),szN=n=>szPre(n)?"Sezon Öncesi":szAd(n-SZP);
const kLeft=(end,now)=>{let ms=Date.parse(end)-Date.parse(now);if(!(ms>0))return"bitiyor";const m=Math.floor(ms/6e4),d=Math.floor(m/1440),h=Math.floor(m%1440/60);return d>0?d+" gün "+h+" sa":h>0?h+" sa "+(m%60)+" dk":(m%60)+" dk"};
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
function medSvg(code,cls){const d=BD[code]||BD.acemi,k=VKN[code];if(!k)return cupSvg(code,cls);const p=PAL[d[2]],u="vm"+(++BU),g=d[3];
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
const vPrg=(k,c)=>{const n=(BD[k]||["","","",""])[3];if(k=="ilk_oyun")return[c.games,1,"maç"];if(k=="ilk_zafer")return[c.wins,1,"galibiyet"];if(k[0]=="g"&&n.startsWith("t:"))return[c.wins,+n.slice(2),"galibiyet"];if(k[0]=="o"&&n.startsWith("t:"))return[c.games,+n.slice(2),"maç"];if(k=="seri3"||k=="seri5")return[c.best_streak,+k.slice(4),"galibiyet"];const t=TIERS.find(x=>x[0]==k);return t?[c.best_cups,t[2],"kupa",1000]:null};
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
 const oth=!!u&&u!==ME_ID(),bg=c.badges||[],have=new Set(bg.filter(x=>!x.season).map(x=>x.code)),ss=bg.filter(x=>x.season>0);
 const ti=Math.max(0,TIERS.findIndex(t=>t[0]==c.tier)),nx=TIERS[ti+1],cur=TIERS[ti];
 const lo=cur[2]||1000,pg=nx?Math.max(0,Math.min(1,(c.cups-lo)/(nx[2]-lo))):1,wr=c.games?Math.round(c.wins/c.games*100):0;
 const all=VTG.flatMap(g=>g[1]),own=all.filter(k=>have.has(k)).length,got=t=>t==0||t<=ti||have.has(TIERS[t][0])||c.best_cups>=TIERS[t][2];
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
   else{const box=el&&el.getBoundingClientRect();(k?[[k,n]]:pend()).forEach(x=>taken.add(x[0]+":"+x[1]));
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
  X.innerHTML=`<div class="vrz"><div class="vdt"></div><div class="vsh">${VTG.map(([n,l])=>`<section><h4>${n}<em>${l.filter(k=>have.has(k)).length}/${l.length}</em></h4><div class="vrw">${l.map(k=>{const ok=have.has(k);return`<button type="button" data-k="${k}" class="${ok?"":"lk"}"><span>${medSvg(k)}${wait(k)?'<em class="vyn al">Ödül</em>':fresh.has(k)?'<em class="vyn">Yeni</em>':""}</span><b>${BD[k][0]}</b>${ok?"":vBar(vRat(k,c))}</button>`}).join("")}</div></section>`).join("")}</div></div>`;
  const D=X.querySelector(".vdt"),show=k=>{sel=k;const d=BD[k],ok=have.has(k),w=wait(k),p=vPrg(k,c),pl=PAL[d[2]];D.style.setProperty("--c1",pl[0]);D.style.setProperty("--c2",pl[1]);D.classList.toggle("lk",!ok);X.querySelectorAll(".vrw button").forEach(x=>x.classList.toggle("on",x.dataset.k==k));
   D.innerHTML=`<i class="vgw"></i><div class="vpo">${medSvg(k)}${ok?"":VLK}</div><b>${d[0]}</b><p>${d[1]}</p>${prz(k)}${w?'<button type="button" class="vcl">Ödülü Al</button>':ok?`<span class="vok">${PZ[k]?"Ödül alındı":"Kazanıldı"}</span>`:p?`${vBar(vRat(k,c))}<small>${num(Math.min(p[0]||0,p[1]))} / ${num(p[1])} ${p[2]}</small>`:""}`;const q=D.querySelector(".vcl");if(q)q.onclick=()=>claim(k,0,q)};
  show(sel);X.querySelectorAll(".vrw button").forEach(x=>x.onclick=()=>{sfx("tikla");show(x.dataset.k)});
  const o=X.querySelector(".vrw .on"),h=X.querySelector(".vsh");if(o&&o.offsetTop+o.offsetHeight>h.clientHeight)h.scrollTop=o.closest("section").offsetTop-6
 },
 sez(){
  const r=+c.rank||0,q=!c.games?-1:r==1?0:r&&r<=3?1:r&&r<=10?2:3,past=[...new Set(ss.map(x=>x.season))].sort((a,b)=>b-a);
  X.innerHTML=`<div class="vsz"><div class="vsn"><small>${szPre(c.season)?szAd(1)+", 1 Ocak'ta":"Devam eden"}</small><b>${szN(c.season)}</b><div class="vcd">${kLeft(c.season_end,c.now)}<small>kaldı</small></div><p>${oth?(r?`${num(r)}. sırada`:"Henüz sıralamada değil"):q<0?"Katılmak için bir online maç oyna":r?`${num(r)}. sıradasın`:"Henüz sıralamada değilsin"}</p><button type="button" class="vrk"><span>Sıralama</span></button></div><div class="vsr"><h4>Sezon sonu rozetleri</h4><div class="vsl">${VSZ.map((k,i)=>`<div class="${i==q?"on":""}"><span>${medSvg(k)}</span><b>${["Şampiyon","İlk 3","İlk 10","Katılım"][i]}</b><small>${i==q?(oth?"Şu anki yeri":"Şu anki yerin"):["1. sıra","2-3. sıra","4-10. sıra","Sezonu bitir"][i]}</small>${prz(k)}</div>`).join("")}</div><h4>Geçmiş sezonlar</h4>${past.length?`<div class="vps">${past.map(n=>`<div><b>${szN(n)}</b>${ss.filter(x=>x.season==n).sort((a,b)=>VSZ.indexOf(a.code)-VSZ.indexOf(b.code)).map(x=>{const w=wait(x.code,x.season);return`<button type="button" data-k="${esc(x.code)}" data-n="${+x.season}"${w?"":" disabled"} aria-label="${esc((BD[x.code]||[""])[0])}">${medSvg(x.code)}${w?'<em class="vyn al">Ödül</em>':fresh.has(x.code+x.season)?'<em class="vyn">Yeni</em>':""}</button>`}).join("")}</div>`).join("")}</div>`:`<div class="vem">${oth?"Tamamlanmış sezonu yok":"İlk sezon rozetin sezon bitince burada yer alacak"}</div>`}</div></div>`;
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
 const row=r=>`<div class="rk1${r.id===me?" me":""}" data-u="${r.id}"><span class="n">${med[r.rank-1]||r.rank}</span>${avH(LOOK[r.id],26,r.nick)}${badgeSvg(r.tier,26)}<b>${esc(r.nick)}${r.id===me?" (Sen)":""}${unL(r.id)}</b><span class="c">${r.cups}</span></div>`;
 const h=Math.max(90,($("menu").clientHeight||340)-185);
 let list=rows.length?rows.map(row).join(""):'<div class="pr2 em"><b>Sıralama henüz boş</b><small>İlk online maçı oynayan listeye girer</small></div>';
 if(mine)list+=(rows.length?'<div class="rk0">· · ·</div>':"")+row({rank:mine.rank||"–",id:me,nick:mine.nick,tier:mine.tier,cups:mine.cups});
 const b=shell("Sıralama","",`<div class="wt"><b>Sıralama</b><small>${szN(D.season)} · ${kLeft(D.season_end||(D.me&&D.me.season_end),D.now||(D.me&&D.me.now))} kaldı</small></div><div class="tabs"><button data-t="f" class="${tab=="f"?"on":""}">Arkadaşlar</button><button data-t="g" class="${tab=="g"?"on":""}">Genel Top 10</button></div><div class="pl" id="rkl" style="max-height:${h}px;overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y">${list}</div><div class="wr">${btn("🏆","Kariyerim")}${btn("‹","Geri")}</div>`);b.parentNode.classList.add("wd");
 b.querySelectorAll(".tabs button").forEach(x=>x.onclick=()=>{sfx("tikla");rankScreen(x.dataset.t,ctx)});
 b.querySelectorAll(".rk1[data-u]").forEach(x=>x.onclick=()=>{sfx("tikla");vitrinScreen(x.dataset.u,me2)});
 wire(b,[()=>vitrinScreen(null,me2),bk])}
// maç sonucu
const kHtml=r=>{const up=r.tier!=r.tier0&&r.cups>r.before,sg=r.delta>0?"+":"";
 return`<div class="kc1">${badgeSvg(r.tier,36)}<span class="kd ${r.delta>0?"up":r.delta<0?"dn":""}">${sg}${r.delta}</span><span class="kt2"><b>${r.cups} Kupa</b><small>${up?"LİG ATLADIN · ":""}${tierName(r.tier).toLocaleUpperCase("tr")} LİG</small></span></div>`+
 ((r.bonus>0||r.streak>=2||r.left)?`<small class="kn">${r.left?"Oyundan ayrılma cezası":""}${r.bonus>0?"Bonus +"+r.bonus:""}${r.streak>=2?" · 🔥 "+r.streak+" galibiyet serisi":""}</small>`:"")+(r.capped?'<small class="kn">Günlük kupa sınırına ulaşıldı</small>':"")+
 ((r.badges&&r.badges.length)?`<div class="kb2">${r.badges.filter(k=>BD[k]).map(k=>badgeSvg(k,30)).join("")}</div><small class="kn kn2">Yeni rozet: ${r.badges.filter(k=>BD[k]).map(k=>BD[k][0]).join(", ")}</small>`:"")};
function kupaShow(r){try{walTier(r)}catch(e){__ce(e)}const en=document.querySelector(".ovl.end .enb");if(en&&!en.querySelector(".kc")){const d=document.createElement("div");d.className="kc";d.innerHTML=kHtml(r);en.insertBefore(d,en.querySelector(".eb"))}else toast("Kupa "+(r.delta>=0?"+":"")+r.delta+" · "+r.cups+" ("+tierName(r.tier)+")");try{kFx(r);const k=ssKey();const o=JSON.parse(localStorage.getItem(k)||"null");if(o)localStorage.setItem(k,JSON.stringify({s:o.s,c:r.cups,t:r.tier}))}catch(e){__ce(e)}}
const newMid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,10),MJ={};
async function mjTry(mid){const j=MJ[mid],sb=SBX();if(!j||j.ok||!sb||!sb.matchJoin)return;try{let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;await sb.matchJoin(mid,j.ids);j.ok=1}catch(e){__ce(e)}}
function mjoin(mid,ids){if(!mid||!ids||MJ[mid])return;const j=MJ[mid]={ids:ids.slice(),ok:0};let n=0;const run=async()=>{await mjTry(mid);if(!j.ok&&++n<15)window.setTimeout(run,20000)};run()}
async function kupaReport(mid,ids,gone){const sb=SBX();if(!sb||!sb.reportMatch||!mid||!ids)return;const rp=ids.length==4?sb.reportMatch4:sb.reportMatch;if(!rp)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s||!ids.includes(s.user.id))return;
 if(!MJ[mid])MJ[mid]={ids:ids.slice(),ok:0};await mjTry(mid);
 try{await rp.call(sb,mid,ids,gone||[])}catch(e){return}
 for(let i=0;i<14;i++){let r=null;try{r=await sb.matchResult(mid)}catch(e){__ce(e)}if(r){kupaShow(r);return}if(i==3||i==8)try{await rp.call(sb,mid,ids,gone||[])}catch(e){__ce(e)}await new Promise(x=>window.setTimeout(x,1500))}}
function kupaHost(w){if(!OL.on||OL.g||!H||!H.started||!ME.id)return;
 if(M4ON){if(w!==0&&w!==1)return;const seat=[ME.id,null,null,null],gone=[];RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by)seat[s]=sl.by});
  Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&g.s>=1&&g.s<=3){seat[g.s]=u;gone.push(u)}});
  if(seat.some(x=>!x)||new Set(seat).size<4)return;
  const W=[0,1,2,3].filter(s=>(s&1)==w),L=[0,1,2,3].filter(s=>(s&1)!=w),ids=W.concat(L).map(s=>seat[s]),mid=OL.mid||newMid();
  RS().forEach(s=>OL.rem[s]&&send(s,{t:"mres",a:[mid,ids,gone]}));kupaReport(mid,ids,gone);return}
 const sc=[0,1,2].map(SC),seat=[ME.id,null,null];
 RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by&&!BOT[s])seat[s]=sl.by});const gone=[];
 Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&(g.s==1||g.s==2)){seat[g.s]=u;gone.push(u)}});
 const ids=[0,1,2].sort((x,y)=>sc[y]-sc[x]||x-y).map(s=>seat[s]||null);if(ids.filter(Boolean).length<2)return;
 const mid=OL.mid||newMid();
 RS().forEach(s=>OL.rem[s]&&send(s,{t:"mres",a:[mid,ids,gone]}));kupaReport(mid,ids,gone)}
const sumRot=G=>[0,1,2].map(i=>SUMD[(i+G)%3]);
{const o=window.showEnd;window.showEnd=function(...a){try{sessSet(null)}catch(e){__ce(e)}try{kupaHost(a[0])}catch(e){__ce(e)}try{if(!OL.g){SUMD=M4?null:[0,1,2].map(p=>Object.assign({},STS[p],{fr:RG.filter(r=>r.o==p).length,sc:SC(p),el:!!elim[p]}));if(OL.on&&H)RS().forEach(k=>OL.rem[k]&&send(k,{t:"msum",a:[sumRot(k)]}))}}catch(e){__ce(e)}return o.apply(this,a)}}
function kFx(r){const L=[];if(r.tier!=r.tier0&&r.cups>r.before)L.push({k:"rankup",c:r.tier,t:"LİG ATLADIN",s:tierName(r.tier)+" Lig"});(r.badges||[]).filter(k=>BD[k]).forEach(k=>L.push({k:"badge",c:k,t:"YENİ ROZET",s:BD[k][0]}));
 const run=i=>{const x=L[i];if(!x)return;const e=document.createElement("div");e.className="ovl fx";let sp="";for(let j=0;j<22;j++)sp+=`<s style="--a:${j*16.4}deg;--d:${.6+Math.random()*.9}s;animation-delay:${Math.random()*.4}s"></s>`;
  e.innerHTML=`<div class="fxr"></div>${sp}<div class="fxb">${badgeSvg(x.c,96)}<small>${x.t}</small><b>${esc(x.s)}</b></div>`;document.body.appendChild(e);sfx(x.k);
  let dn=0;const cl=()=>{if(dn)return;dn=1;e.classList.add("out");window.setTimeout(()=>{e.remove();run(i+1)},350)};e.onclick=cl;window.setTimeout(cl,3200)};
 if(L.length)window.setTimeout(()=>run(0),1100)}
const ssKey=()=>"fa_ss_"+ME.id;
async function kupaSeason(){const sb=SBX();if(!sb||!sb.myStats)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;let c;try{c=await sb.myStats()}catch(e){return}if(!c||!c.season)return;
 const key="fa_ss_"+s.user.id;let old=null;try{old=JSON.parse(localStorage.getItem(key)||"null")}catch(e){__ce(e)}
 const sv=()=>{try{localStorage.setItem(key,JSON.stringify({s:c.season,c:c.cups,t:c.tier}))}catch(e){__ce(e)}};sv();
 if(!old||!(old.s<c.season)||document.querySelector(".ovl.ss"))return;
 const nb=(c.badges||[]).filter(x=>x.season>=old.s&&x.season<c.season&&BD[x.code]);
 const e=document.createElement("div");e.className="ovl sm ss";
 e.innerHTML=`<div class="smb ssb"><h3>${szN(old.s).toLocaleUpperCase("tr")} SONA ERDİ</h3>${old.t?`<div class="ssr">${badgeSvg(old.t,54)}<span><small>SEZON SONU</small><b>${esc(tierName(old.t))} Lig · ${old.c} kupa</b></span></div>`:""}${nb.length?`<div class="ssg">${nb.map(x=>`<span>${badgeSvg(x.code,44)}<small>${esc(BD[x.code][0])}</small></span>`).join("")}</div>`:""}<div class="ssn"><small>YENİ SEZON</small><b>${szN(c.season)} başladı · ${c.cups} kupa · ${esc(tierName(c.tier))} Lig</b></div><button class="b2">Devam</button></div>`;
 document.body.appendChild(e);sfx(nb.length?"badge":"win");e.querySelector(".b2").onclick=()=>{sfx("tikla");e.remove()}}
let KOT=0;
const kCache=c=>{try{{const k="fa_ss_"+ME.id,o=JSON.parse(localStorage.getItem(k)||"null");if(o&&o.s==c.season)localStorage.setItem(k,JSON.stringify({s:o.s,c:c.cups,t:c.tier}))}localStorage.setItem("fa_kc",JSON.stringify({t:tierName(c.tier),c:c.cups}))}catch(e){__ce(e)}};
function statsScreen(){const o=stLoad(),pc=(a,b)=>b?Math.round(a*100/b)+"%":"–",card=(t,i,m)=>`<div class="stc"><div class="sth"><i>${i}</i><b>${t}</b><small>${m.g} oyun</small></div>${m.g?`<div class="stg"><span><b>${m.w}</b><small>Galibiyet · ${pc(m.w,m.g)}</small></span><span><b>${m.ok}</b><small>Doğru cevap · ${pc(m.ok,m.q)}</small></span><span><b>${m.rg}</b><small>Fethedilen bölge</small></span><span><b>${m.dw}</b><small>Kazanılan düello</small></span><span><b>${m.best}</b><small>En yüksek puan</small></span></div>`:'<div class="stz">Henüz oyun oynanmadı</div>'}</div>`;
 const b=shell("İstatistiklerim","Botlu ve online oyunların",`<div class="stw" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y;max-height:${Math.max(140,($("menu").clientHeight||360)-170)}px">${card("Botlu Oyunlar","🤖",o.b)}${card("Online Oyunlar","🌐",o.o)}</div>${btn("‹","Geri")}`);b.parentNode.classList.add("wd");wire(b,[()=>profileScreen()])}
function mastScreen(){const o=stLoad(),L=Object.keys(CTI).map(c=>{const a=o.c[c]||[0,0],v=mLv(a[1]);return{c,a,v}}),top=Math.max(...L.map(x=>x.a[1]));
 const t=x=>{const f=x.v.mx?1:x.v.a/x.v.b,k=x.v.mx?"#f5c542":CTI[x.c][1];return`<div class="mst${x.a[1]&&x.a[1]==top?" top":""}" style="--k:${k}"><div class="msi">${mIco(x.c,f,84)}<em>${x.v.l}</em></div><b>${x.c}</b><small>${x.v.mx?"MAKS":x.v.a+"/"+x.v.b}</small></div>`};
 const b=shell("Ustalık","",`<div class="msg">${L.map(t).join("")}</div>${btn("‹","Geri")}`);b.parentNode.classList.add("wd");wire(b,[()=>profileScreen()]);b.querySelectorAll(".mst").forEach((e,i)=>e.onclick=()=>{sfx("tikla");mastDet(L[i].c)})}
function mastDet(c){const a=(stLoad().c[c]||[0,0]),v=mLv(a[1]),k=v.mx?"#f5c542":CTI[c][1],f=v.mx?1:v.a/v.b,pc=a[0]?Math.round(a[1]*100/a[0]):0,nx=v.mx?0:MT[v.l]-a[1];
 const cell=(n,t)=>`<div><b>${n}</b><small>${t}</small></div>`,dots=MT.map((_,i)=>`<i class="${i<v.l?"on":""}"></i>`).join("");
 const b=shell(c,"",`<div class="mdt" style="--k:${k}"><div class="msi">${mIco(c,f,150)}<em>${v.l}</em></div><div class="mdd">${dots}</div>${mUn(c,v.l)?`<div class="mun">${mUn(c,v.l)}</div>`:""}<div class="mdg">${cell(a[1],"Doğru")}${cell(a[0]-a[1],"Yanlış")}${cell("%"+pc,"İsabet")}</div><div class="mdn">${v.mx?"MAKS":"Sonraki seviye: "+nx+" doğru"}</div></div>${btn("‹","Geri")}`);b.parentNode.classList.add("wd");wire(b,[()=>mastScreen()])}
// ===== PROFİL RESMİ (hayvan avatarları + fotoğraf) =====
const AVN=["Kedi","Köpek","Tilki","Panda","Ayı","Tavşan","Aslan","Penguen","Baykuş","Kurbağa","Kartal","Kurt","Kaplan","Boğa","Ejderha","Anka"];
// amblem avatar: yarım çizim aynalanır, sağ yarıya hafif gölge biner
const avM=(bg,h,sh,top)=>{const m=x=>`<g transform="matrix(-1 0 0 1 64 0)">${x}</g>`;return bg+h+m(h+`<path d="${sh}" fill="#000" opacity=".13"/>`)+top};
const AVS=[
'<circle cx="32" cy="32" r="32" fill="#ffe8c7"/><path d="M12 28 14 8 28 18Z" fill="#f0a04b"/><path d="M52 28 50 8 36 18Z" fill="#f0a04b"/><path d="M16 22l.5-9 6.5 5Z" fill="#ffb6c1"/><path d="M48 22l-.5-9L41 18Z" fill="#ffb6c1"/><ellipse cx="32" cy="36" rx="21" ry="19" fill="#f6ae55"/><path d="M32 18v6M26 19l1 5M38 19l-1 5" stroke="#c97a2b" stroke-width="2" stroke-linecap="round"/><circle cx="24" cy="34" r="3.3" fill="#2b1d12"/><circle cx="40" cy="34" r="3.3" fill="#2b1d12"/><circle cx="25" cy="33" r="1.1" fill="#fff"/><circle cx="41" cy="33" r="1.1" fill="#fff"/><path d="M29.5 39h5l-2.5 3z" fill="#ff8fa3"/><path d="M32 42v2M32 44q-3 3-6 1M32 44q3 3 6 1" stroke="#7a4a22" fill="none" stroke-width="1.4" stroke-linecap="round"/><circle cx="17" cy="41" r="3" fill="#ff9aa8" opacity=".55"/><circle cx="47" cy="41" r="3" fill="#ff9aa8" opacity=".55"/>',
'<circle cx="32" cy="32" r="32" fill="#d7ecff"/><ellipse cx="13" cy="30" rx="7" ry="13" fill="#8a5a35" transform="rotate(12 13 30)"/><ellipse cx="51" cy="30" rx="7" ry="13" fill="#8a5a35" transform="rotate(-12 51 30)"/><ellipse cx="32" cy="35" rx="20" ry="19" fill="#e9c9a0"/><circle cx="41" cy="31" r="7" fill="#8a5a35" opacity=".9"/><ellipse cx="32" cy="43" rx="10" ry="7.5" fill="#fff3e0"/><circle cx="24" cy="31" r="3.2" fill="#2b1d12"/><circle cx="40" cy="31" r="3.2" fill="#2b1d12"/><circle cx="25" cy="30" r="1.1" fill="#fff"/><circle cx="41" cy="30" r="1.1" fill="#fff"/><ellipse cx="32" cy="39.5" rx="4.2" ry="3" fill="#2b1d12"/><path d="M32 42.5v3M32 45.5q-3 3-6 .5M32 45.5q3 3 6 .5" stroke="#5a3a20" fill="none" stroke-width="1.4" stroke-linecap="round"/><path d="M30 47q2 5.5 4 0z" fill="#ff7f95"/>',
'<circle cx="32" cy="32" r="32" fill="#ffe6cf"/><path d="M10 30 12 6 28 20Z" fill="#e8732a"/><path d="M54 30 52 6 36 20Z" fill="#e8732a"/><path d="M15 23l-1-10 8 6Z" fill="#3b2418"/><path d="M49 23l1-10-8 6Z" fill="#3b2418"/><path d="M10 30Q32 14 54 30Q52 48 32 56Q12 48 10 30Z" fill="#ee7b30"/><path d="M10 33Q22 36 32 51Q16 50 10 33Z" fill="#fff4e6"/><path d="M54 33Q42 36 32 51Q48 50 54 33Z" fill="#fff4e6"/><circle cx="23" cy="34" r="3.2" fill="#2b1d12"/><circle cx="41" cy="34" r="3.2" fill="#2b1d12"/><circle cx="24" cy="33" r="1.1" fill="#fff"/><circle cx="42" cy="33" r="1.1" fill="#fff"/><ellipse cx="32" cy="50" rx="3.4" ry="2.6" fill="#2b1d12"/><path d="M26 46q6 6 12 0" stroke="#7a4220" fill="none" stroke-width="1.3" stroke-linecap="round"/>',
'<circle cx="32" cy="32" r="32" fill="#e1f5e1"/><circle cx="13" cy="15" r="8" fill="#2d2d33"/><circle cx="51" cy="15" r="8" fill="#2d2d33"/><ellipse cx="32" cy="35" rx="22" ry="20" fill="#fff"/><ellipse cx="23" cy="34" rx="6" ry="7.5" transform="rotate(20 23 34)" fill="#2d2d33"/><ellipse cx="41" cy="34" rx="6" ry="7.5" transform="rotate(-20 41 34)" fill="#2d2d33"/><circle cx="24" cy="33" r="2.7" fill="#fff"/><circle cx="40" cy="33" r="2.7" fill="#fff"/><circle cx="24.5" cy="33.5" r="1.6" fill="#111"/><circle cx="39.5" cy="33.5" r="1.6" fill="#111"/><ellipse cx="32" cy="42" rx="4" ry="3" fill="#2d2d33"/><path d="M32 45q-3 3-6 1M32 45q3 3 6 1" stroke="#2d2d33" fill="none" stroke-width="1.4" stroke-linecap="round"/><circle cx="16" cy="44" r="3" fill="#ffb3c1" opacity=".6"/><circle cx="48" cy="44" r="3" fill="#ffb3c1" opacity=".6"/>',
'<circle cx="32" cy="32" r="32" fill="#f4e6d4"/><circle cx="13" cy="16" r="8" fill="#9a6236"/><circle cx="51" cy="16" r="8" fill="#9a6236"/><circle cx="13" cy="16" r="4.2" fill="#d9a77a"/><circle cx="51" cy="16" r="4.2" fill="#d9a77a"/><ellipse cx="32" cy="35" rx="21" ry="20" fill="#a8693a"/><ellipse cx="32" cy="43" rx="10" ry="7.8" fill="#e8c79e"/><circle cx="24" cy="31" r="3" fill="#2b1d12"/><circle cx="40" cy="31" r="3" fill="#2b1d12"/><circle cx="25" cy="30" r="1" fill="#fff"/><circle cx="41" cy="30" r="1" fill="#fff"/><ellipse cx="32" cy="39.5" rx="4" ry="3" fill="#2b1d12"/><path d="M32 42.5v2.5M32 45q-3 3-6 .5M32 45q3 3 6 .5" stroke="#5a3a20" fill="none" stroke-width="1.4" stroke-linecap="round"/>',
'<circle cx="32" cy="32" r="32" fill="#ffe4ee"/><ellipse cx="22" cy="15" rx="6" ry="14" fill="#fff" stroke="#ecd7e0" stroke-width="1" transform="rotate(-8 22 15)"/><ellipse cx="42" cy="15" rx="6" ry="14" fill="#fff" stroke="#ecd7e0" stroke-width="1" transform="rotate(8 42 15)"/><ellipse cx="22" cy="16" rx="2.8" ry="9.5" fill="#ffb3c6" transform="rotate(-8 22 16)"/><ellipse cx="42" cy="16" rx="2.8" ry="9.5" fill="#ffb3c6" transform="rotate(8 42 16)"/><ellipse cx="32" cy="41" rx="20" ry="17" fill="#fff" stroke="#ecd7e0" stroke-width="1"/><circle cx="25" cy="38" r="3" fill="#2b1d12"/><circle cx="39" cy="38" r="3" fill="#2b1d12"/><circle cx="26" cy="37" r="1" fill="#fff"/><circle cx="40" cy="37" r="1" fill="#fff"/><path d="M30 42.5h4l-2 2.4z" fill="#ff8fa3"/><path d="M32 45q-2.5 3-5 1M32 45q2.5 3 5 1" stroke="#a86a7e" fill="none" stroke-width="1.3" stroke-linecap="round"/><rect x="30" y="47.5" width="4" height="4.5" rx="1" fill="#fff" stroke="#d9c6d0" stroke-width=".8"/><circle cx="17" cy="44" r="3" fill="#ffb3c6" opacity=".6"/><circle cx="47" cy="44" r="3" fill="#ffb3c6" opacity=".6"/>',
avM('<circle cx="32" cy="32" r="32" fill="#3a130c"/><circle cx="32" cy="33" r="25" fill="#7d3014"/>','<path d="M32 2L25 6L18 5L15.500 13L7 16L8 25L2.500 32L8 39L5.500 47L13.500 50L16.500 58L25 57.500L32 63Z" fill="#7c3410"/><path d="M32 7L26 11L19.500 10.500L17.500 18L10.500 21L12 29L7 34L13 41L11.500 47.500L18.500 50L21.500 56L32 60.500Z" fill="#c4631a"/><path d="M32 10L28 14L23 14.500L20.500 21L15 25L16.500 34L13 37L18 44L22 52L32 59Z" fill="#e58a26"/><path d="M32 15L24 18L18 24L16.500 35L20 45L25 53L32 58Z" fill="#f7bd55"/><path d="M17.500 28Q23 24 29 31L27 33.500L18.500 30.500Z" fill="#ffe5ae"/><path d="M32 17L28.500 21L30 28L32 31Z" fill="#d98324"/><path d="M32 27L28.800 32L27 42L32 44Z" fill="#ffd683"/><path d="M32 43L26 42.500Q20 46 23 52L28 56L32 56.500Z" fill="#fff3d9"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#2c1009"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ff9f1c"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#2c1009"/></g><path d="M32 41L26 41L28.800 45.500L32 47Z" fill="#5c2114"/><path d="M32 49L24.500 50.300Q26 55.500 32 56.500Z" fill="#4a0d14"/><path d="M25.500 50.200L28.200 49.700L27.200 54Z" fill="#fff"/><path d="M32 57L27 56L32 63Z" fill="#7c3410"/>','M32 15L24 18L18 24L16.500 35L20 45L25 53L32 58Z',''),
'<circle cx="32" cy="32" r="32" fill="#d3ebfa"/><ellipse cx="32" cy="34" rx="22" ry="22" fill="#2f3b52"/><path d="M32 24C22 20 13 26 14 36 15 46 24 53 32 53 40 53 49 46 50 36 51 26 42 20 32 24Z" fill="#fff"/><circle cx="25" cy="34" r="3" fill="#1b2233"/><circle cx="39" cy="34" r="3" fill="#1b2233"/><circle cx="26" cy="33" r="1" fill="#fff"/><circle cx="40" cy="33" r="1" fill="#fff"/><path d="M27 40Q32 37.5 37 40Q35 46.5 32 46.5 29 46.5 27 40Z" fill="#ffa51f"/><circle cx="19" cy="42" r="3" fill="#ffb3a1" opacity=".6"/><circle cx="45" cy="42" r="3" fill="#ffb3a1" opacity=".6"/>',
'<circle cx="32" cy="32" r="32" fill="#ece3d3"/><path d="M11 22 14 5 25 16Z" fill="#7a5230"/><path d="M53 22 50 5 39 16Z" fill="#7a5230"/><ellipse cx="32" cy="36" rx="22" ry="21" fill="#9a6b3f"/><circle cx="23" cy="33" r="9.5" fill="#fff0cf"/><circle cx="41" cy="33" r="9.5" fill="#fff0cf"/><circle cx="23" cy="33.5" r="5" fill="#2b1d12"/><circle cx="41" cy="33.5" r="5" fill="#2b1d12"/><circle cx="24.6" cy="31.8" r="1.7" fill="#fff"/><circle cx="42.6" cy="31.8" r="1.7" fill="#fff"/><path d="M28.5 39h7l-3.5 7z" fill="#ffa51f"/><path d="M20 50q12 6 24 0" stroke="#b78a5c" fill="none" stroke-width="2" stroke-linecap="round" opacity=".7"/>',
'<circle cx="32" cy="32" r="32" fill="#daf6cc"/><ellipse cx="32" cy="40" rx="23" ry="17" fill="#5dc455"/><circle cx="20" cy="23" r="9" fill="#5dc455"/><circle cx="44" cy="23" r="9" fill="#5dc455"/><circle cx="20" cy="23" r="6" fill="#fff"/><circle cx="44" cy="23" r="6" fill="#fff"/><circle cx="21" cy="24" r="3.2" fill="#1d2b1a"/><circle cx="43" cy="24" r="3.2" fill="#1d2b1a"/><circle cx="22" cy="23" r="1.1" fill="#fff"/><circle cx="44" cy="23" r="1.1" fill="#fff"/><circle cx="29" cy="36" r="1" fill="#2f7d2a"/><circle cx="35" cy="36" r="1" fill="#2f7d2a"/><path d="M15 42Q32 55 49 42" stroke="#2f7d2a" fill="none" stroke-width="2.2" stroke-linecap="round"/><circle cx="14" cy="42" r="3" fill="#ff9aa8" opacity=".55"/><circle cx="50" cy="42" r="3" fill="#ff9aa8" opacity=".55"/>',
'<circle cx="32" cy="32" r="32" fill="#dfe6ee"/><clipPath id="eac"><circle cx="32" cy="32" r="32"/></clipPath><g clip-path="url(#eac)"><path d="M3 68Q6 41 21 36L43 36Q58 41 61 68Z" fill="#3a2f2a"/><path d="M20 50q4 4 8 0M36 50q4 4 8 0M28 56q4 4 8 0M14 58q4 4 8 0M42 58q4 4 8 0" stroke="#5f4e44" stroke-width="1.8" fill="none" stroke-linecap="round"/></g><ellipse cx="32" cy="27" rx="17.5" ry="18.5" fill="#f6f1e8"/><path d="M19 13l3 4M26 9l1.5 5M38 9l-1.5 5M45 13l-3 4M15 22l4 2M49 22l-4 2" stroke="#d6ccbb" stroke-width="1.6" stroke-linecap="round"/><path d="M16.5 21Q24 22.5 29.5 28.5" stroke="#3a2f2a" stroke-width="3.6" fill="none" stroke-linecap="round"/><path d="M47.5 21Q40 22.5 34.5 28.5" stroke="#3a2f2a" stroke-width="3.6" fill="none" stroke-linecap="round"/><circle cx="24" cy="29.5" r="3.6" fill="#ffd23f"/><circle cx="40" cy="29.5" r="3.6" fill="#ffd23f"/><circle cx="24.6" cy="29.9" r="1.9" fill="#111"/><circle cx="40.6" cy="29.9" r="1.9" fill="#111"/><circle cx="25.2" cy="29" r=".7" fill="#fff"/><circle cx="41.2" cy="29" r=".7" fill="#fff"/><path d="M24.5 34Q32 29 39.5 34Q41.5 44 35.5 53Q33.5 57 31 53Q22.5 44 24.5 34Z" fill="#f2b01e"/><path d="M32 35v14" stroke="#c98a0c" stroke-width="1.3" stroke-linecap="round"/><path d="M28 51Q32 47 36 51" stroke="#c98a0c" stroke-width="1.2" fill="none" stroke-linecap="round"/><circle cx="29.2" cy="38" r="1" fill="#8a5c06"/><circle cx="34.8" cy="38" r="1" fill="#8a5c06"/>',
avM('<circle cx="32" cy="32" r="32" fill="#0f2136"/><circle cx="32" cy="33" r="25" fill="#1d4468"/>','<path d="M32 11L24 17L14 3L11 22L5 34L10 35L8 44L15 45L16 52L23 52L32 61Z" fill="#5d6f87"/><path d="M14.800 9L14 22L22 18.500Z" fill="#22314a"/><path d="M32 17L23 21.500L14 28L10 35L15 36L14 43L20 44L22 50L32 58Z" fill="#93a7bf"/><path d="M32 31L27 34L16 38L19 43.500L23 44L25 50.500L32 56Z" fill="#f2f7fc"/><path d="M32 12L26.500 19L29 29L32 37Z" fill="#465a75"/><path d="M32 34L28.500 40L27 47L32 52Z" fill="#cbd9e8"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#121c2b"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#7fe3ff"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#121c2b"/></g><path d="M14 28.500L28.500 33.500L28 36L15.500 31.500Z" fill="#34455e"/><path d="M32 44L27 44.500L28.800 48.500L32 50.500Z" fill="#121c2b"/><path d="M32 51.500L25.500 50L27.500 53.500L32 55.500Z" fill="#34455e"/>','M32 11L24 17L14 3L11 22L5 34L10 35L8 44L15 45L16 52L23 52L32 61Z',''),
avM('<circle cx="32" cy="32" r="32" fill="#33120a"/><circle cx="32" cy="33" r="25" fill="#7a2c0c"/>','<path d="M11 23Q5 7 16 6Q24 7 26 15Z" fill="#d9660f"/><path d="M13 19Q10 10.500 16 10Q20.500 11 21.500 15Z" fill="#2a1208"/><path d="M32 10Q20 11 13 20L7 32L11 34L7 43L14 45L16 53L23 53L32 61Z" fill="#f28a1e"/><path d="M10 38L20 41L25 52L23 53L16 53L14 45L7.500 42.500Z" fill="#fff0d8"/><path d="M16 27Q22 23 28.500 30L27 33L18 30Z" fill="#fff0d8"/><path d="M32 11L29 11.500L32 25Z M26.500 11.700L22.500 13.200L29.300 24Z M19.500 15L15.800 18L24.500 23Z M12 22L10 26L17.500 27.500Z M8 31L16.500 34L10.500 35.500Z M9 38.500L18 39.500L8.500 41.500Z M14 45.500L21.500 45L15.500 49.500Z" fill="#25100a"/><path d="M32 26L28.800 31L27 42L32 44Z" fill="#ffb04a"/><path d="M32 43L26 42.500Q19.500 46 22.500 52L28 56L32 56Z" fill="#fffaf0"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#25100a"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ffd83d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#25100a"/></g><path d="M32 41L26 41L28.800 45.500L32 47Z" fill="#7d2230"/><path d="M32 49L23.500 50Q25.500 57 32 58.500Z" fill="#4a0d14"/><path d="M24.800 50L28 49.500L26.800 55Z" fill="#fff"/>','M32 10Q20 11 13 20L7 32L11 34L7 43L14 45L16 53L23 53L32 61Z',''),
avM('<circle cx="32" cy="32" r="32" fill="#260d0d"/><circle cx="32" cy="33" r="25" fill="#5f1c1a"/>','<path d="M22 21Q3 23 3.500 4Q11 13 26 13.500Z" fill="#f3e6c8"/><path d="M22 21Q6 21.500 3.500 4Q8 17 23.500 17.500Z" fill="#c9b083"/><path d="M16 26L2.500 27L7.500 34L17.500 33Z" fill="#35201a"/><path d="M15.500 28L6 28.700L9 31.800L16.500 31Z" fill="#8d5a4a"/><path d="M32 14L22 16L15.500 23L17 35L22 45L23 53L32 58Z" fill="#5e3b2b"/><path d="M32 24L26 29L25.500 42L32 44Z" fill="#7b5140"/><path d="M32 9L25 12.500L22.500 18L27 17.500L27 23L30 21L32 28Z" fill="#241310"/><path d="M32 41L24.500 42.500L20.500 49.500L24.500 57L32 59Z" fill="#c49680"/><path d="M23.500 48L29 49.500L28 53L25 52Z" fill="#241310"/><g transform="translate(0 -1)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#1c0c0a"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ff6b3d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#1c0c0a"/></g><path d="M14.500 26.500L28.500 32L28 35L16 30Z" fill="#351e16"/>','M32 14L22 16L15.500 23L17 35L22 45L23 53L32 58Z','<circle cx="32" cy="56" r="4.200" fill="none" stroke="#ffc83d" stroke-width="2.200"/>'),
avM('<circle cx="32" cy="32" r="32" fill="#05241f"/><circle cx="32" cy="33" r="25" fill="#0d5244"/>','<path d="M15 25L1.500 17L6.500 28L.8 33L7.500 37L4 45L15 43Z" fill="#0c6b4c"/><path d="M14 28L5.500 22L9 30L4.500 33L10 36L8 41.500L15 39Z" fill="#18996a"/><path d="M25.500 18Q17 14 19.500 1Q7 9 14.500 25Z" fill="#f0bf4c"/><path d="M25.500 18Q14 15 19.500 1Q12 10 18.500 21.500Z" fill="#c48a22"/><path d="M32 12L23 17L15 25L12 34L18 41L21.500 52L32 60Z" fill="#1a9a66"/><path d="M32 9L28 17L32 30Z" fill="#8ff5bd"/><path d="M27 15.500L22.500 19L30 30Z" fill="#46d796"/><path d="M32 33L27 40L23 47.500L25 55L32 58Z" fill="#3fc98b"/><path d="M32 33L29.500 40L30 47L32 48Z" fill="#8ff5bd"/><g transform="translate(0 0)"><path d="M15.500 30.500L28.500 35.500L25 39L19 37.500Z" fill="#04201a"/><path d="M18.500 33L27 36.200L24.500 38L20 36.800Z" fill="#ffd83d"/><path d="M23 34.600L24.300 35.100L23.600 37.800L22.400 37.500Z" fill="#04201a"/></g><path d="M12 28.500L29 34.500L28.500 37.500L14 32Z" fill="#0a5a40"/><path d="M24.500 46.500L29 46L28 50Z" fill="#04201a"/><path d="M32 53L22 51L24 57L32 61Z" fill="#0a5a40"/><path d="M22.500 50.800L26 51.600L24.200 56.500Z M28 52L30.800 52.600L29.400 56Z" fill="#fff"/>','M32 12L23 17L15 25L12 34L18 41L21.500 52L32 60Z',''),
'<circle cx="32" cy="32" r="32" fill="#5a1030"/><circle cx="32" cy="34" r="25" fill="#8c1a2e"/><circle cx="32" cy="36" r="17" fill="#c2331f"/><path d="M32 60Q8 60 3 36Q11 42 14 40Q8 32 9 23Q17 33 21 33Z" fill="#e8450f"/><path d="M32 60Q56 60 61 36Q53 42 50 40Q56 32 55 23Q47 33 43 33Z" fill="#e8450f"/><path d="M32 60Q15 58 10 43Q17 47 20 45Q17 39 18 34Q24 41 27 42Z" fill="#ff9a1f"/><path d="M32 60Q49 58 54 43Q47 47 44 45Q47 39 46 34Q40 41 37 42Z" fill="#ff9a1f"/><path d="M17.5 24Q17.1 13.8 16 7Q24.2 16.4 26.5 24ZM37.5 24Q40.6 13.8 48 7Q47.8 16.4 46.5 24Z" fill="#e8450f"/><path d="M22.8 22Q23.5 11.2 25 4Q30.2 13.9 31.2 22ZM32.8 22Q34.7 11.2 39 4Q41.4 13.9 41.2 22Z" fill="#ff7a1a"/><path d="M27.4 22Q28.8 9.7 32 1.5Q36.1 12.8 36.6 22Z" fill="#ffc22e"/><circle cx="16.4" cy="8" r="1.9" fill="#ffe28a"/><circle cx="47.6" cy="8" r="1.9" fill="#ffe28a"/><path d="M32 17Q47 17 47.5 32Q47 47 32 56Q17 47 16.5 32Q17 17 32 17Z" fill="#ff7a1a"/><path d="M32 24Q41 26 44 33Q43 45 32 53Q21 45 20 33Q23 26 32 24Z" fill="#ffd257"/><path d="M32 18l3.2 7.5L32 32l-3.2-6.5z" fill="#fff0b0"/><path d="M18.5 28.5Q25 29 30 33.5Q25 37.5 20.5 34.5Z" fill="#7a1408"/><path d="M45.5 28.5Q39 29 34 33.5Q39 37.5 43.5 34.5Z" fill="#7a1408"/><ellipse cx="25" cy="32.6" rx="2.9" ry="2.3" fill="#fff59a"/><ellipse cx="39" cy="32.6" rx="2.9" ry="2.3" fill="#fff59a"/><circle cx="25.4" cy="32.7" r="1.3" fill="#3a0a04"/><circle cx="38.6" cy="32.7" r="1.3" fill="#3a0a04"/><path d="M27.5 37Q32 33 36.5 37Q37.5 45 32 52Q26.5 45 27.5 37Z" fill="#e06a00"/><path d="M29 37.5Q32 35 35 37.5Q35 43 32 47Q29 43 29 37.5Z" fill="#ff9f2a"/><circle cx="30.6" cy="38.6" r=".7" fill="#7a2f00"/><circle cx="33.4" cy="38.6" r=".7" fill="#7a2f00"/>'
];
const avSvg=(i,sz)=>`<svg viewBox="0 0 64 64" width="${sz}" height="${sz}" aria-hidden="true">${AVS[i]}</svg>`;
const okPh=p=>typeof p=="string"&&p.length<40000&&/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(p);
const okFr=f=>typeof f=="string"&&/^fr_[a-z]+$/.test(f);
const lkSelf=()=>{try{let o=JSON.parse(localStorage.getItem("fa_look")||"null");const cu=LKU||(typeof WAL!="undefined"&&WAL.u)||(typeof MEID!="undefined"&&MEID)||null;if(!o||!o.u||(cu?o.u!==cu:!localStorage.getItem("fa_nick")))o=null;return{a:o&&o.a!=null&&AVS[o.a]?+o.a:null,p:o&&okPh(o.p)?o.p:null,f:o&&okFr(o.f)?o.f:null}}catch(e){return{a:null,p:null,f:null}}};
const avH=(lk,sz,nick)=>{sz=sz||46;const st=`width:${sz}px;height:${sz}px`,fc=lk&&okFr(lk.f)?" fr-"+lk.f.slice(3):"";
 if(lk&&lk.p&&okPh(lk.p))return`<span class="pfa${fc}" style="${st}"><img alt="" src="${lk.p}"></span>`;
 if(lk&&lk.a!=null&&AVS[lk.a])return`<span class="pfa${fc}" style="${st}">${avSvg(lk.a,sz)}</span>`;
 const ch=nick&&nick!=="Sen"?[...String(nick).trim()][0]:"";if(ch&&/[\p{L}\p{N}]/u.test(ch)){let h=0;for(const c of String(nick))h=(h*31+c.charCodeAt(0))%360;return`<span class="pfa ini" style="${st};background:linear-gradient(145deg,hsl(${h} 52% 52%),hsl(${h} 52% 32%));font:800 ${Math.round(sz*.46)}px/1 system-ui,sans-serif;font-style:normal;transform:none;color:#fff;text-shadow:0 1px 2px #0006">${ch.toLocaleUpperCase("tr")}</span>`}
 return`<span class="pfa ini" style="${st}">${window.ICO?ICO("user",Math.round(sz*.58)):""}</span>`};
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
async function looksLoad(ids){const sb=SBX();if(!sb||!sb.looksGet)return;const need=[...new Set(ids)].filter(i=>i&&(!LOOK[i]||Date.now()-LOOK[i].t>60000));if(!need.length)return;
 const old={};need.forEach(i=>{old[i]=LOOK[i]});
 try{const r=await sb.looksGet(need);need.forEach(i=>{LOOK[i]={a:null,p:null,f:null,t:Date.now()}});(r||[]).forEach(x=>{LOOK[x.id]={a:x.avatar==null?null:+x.avatar,p:okPh(x.photo)&&!blkHas(x.id)?x.photo:null,f:okFr(x.frame)?x.frame:null,x:/^fx_[a-z]+$/.test(x.fx||"")?x.fx:null,u:UNV[x.un]?x.un:null,t:Date.now()}});if(LKU&&need.includes(LKU)&&LOOK[LKU]){const l=LOOK[LKU];try{localStorage.setItem("fa_look",JSON.stringify({u:LKU,a:l.a,p:l.p,f:l.f}))}catch(e){__ce(e)}}}catch(e){need.forEach(i=>{LOOK[i]=old[i]||{a:null,p:null,t:Date.now()}})}
 try{if(sb.levelsGet){const r=await sb.levelsGet(need);need.forEach(i=>{window.LVL[i]=1});(r||[]).forEach(x=>{window.LVL[x.id]=+x.lvl||1});if(WAL&&WAL.u&&XP&&XP.x!=null)window.LVL[WAL.u]=lvOf(XP.x).l}}catch(e){__ce(e)}}
window.lkEnsure=async f=>{if(window.__lke)return;window.__lke=1;try{const sb=SBX();if(!sb)return;const s=await sb.session();if(!s)return;LKU=s.user.id;const o=LOOK[LKU];if(o&&Date.now()-o.t<60000){f&&acctDraw();return}await looksLoad([LKU]);acctDraw()}catch(e){__ce(e)}finally{window.__lke=0}};setTimeout(()=>window.lkEnsure(1),400);setTimeout(()=>window.lkEnsure(1),2500);
async function lookSave(a,p,f){const c=(WAL&&WAL.u&&LOOK[WAL.u])||lkSelf();if(a===undefined)a=c.a;if(p===undefined)p=c.p;if(f===undefined)f=c.f;
 const sb=SBX();let s=null;try{s=sb&&await sb.session()}catch(e){__ce(e)}
 if(s&&s.user)LKU=s.user.id;
 try{localStorage.setItem("fa_look",JSON.stringify({u:s&&s.user?s.user.id:null,a,p,f}))}catch(e){__ce(e)}
 if(s)LOOK[s.user.id]={a,p,f,t:Date.now()};
 let okS=false;try{if(!(sb&&sb.lookSet))throw 0;let ok=false,err=null;
  for(let t=0;t<3&&!ok;t++){try{await sb.lookSet(a,p,f);ok=true}catch(e){err=e;const m=String(e&&e.message||"");
   if(/çerçeve/i.test(m)&&f){f=null;continue}
   if(/fotoğraf/i.test(m)&&p){p=await shrinkPh(p);if(p)continue}
   break}}
  if(!ok)throw err;okS=true;
  if(s){LOOK[s.user.id]={a,p,f,t:Date.now()};try{localStorage.setItem("fa_look",JSON.stringify({u:s.user.id,a,p,f}))}catch(e){__ce(e)}}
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
async function avatarScreen(){
 const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);
 let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const cur=()=>LOOK[s.user.id]||lkSelf();
 const gp=SB.gHas&&SB.gHas(s.user)?SB.gPic(s.user):"",gpc=()=>{try{return localStorage.getItem("fa_gph_"+s.user.id)||""}catch(e){return""}};
 const gpM=()=>{if(gp&&!(s.user.user_metadata||{}).gp)SB.metaSet({gp:1}).catch(e=>__ce(e))};
 const draw=()=>{const c=cur(),gc=gpc();const b=shell("Profil Resmi","Bir hayvan seç ya da fotoğraf ekle",`<div class="wt"><b>Profil Resmi</b><small>Bir hayvan seç ya da fotoğraf ekle</small></div><div class="avx"><div class="avl"><div class="avcur">${avH(c,88,nk)}</div><div class="avk"><button data-k="cam"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13.5" r="3.5"/></svg><span>Kamera</span></button><button data-k="gal"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/></svg><span>Galeri</span></button></div><p class="avnote">Fotoğrafın oyundaki tüm oyuncular tarafından görülür.</p></div><div class="avg2">${gp?`<button class="avb avim${c.p&&gc&&c.p===gc?" on":""}" data-k="gg" title="Google profil resmi"><img alt="" referrerpolicy="no-referrer" src="${esc(gc||gp)}"></button>`:""}<button class="avb avim${c.a==null&&!c.p?" on":""}" data-k="lt" title="Baş harf">${avH({a:null,p:null,f:null},52,nk)}</button>${AVS.map((_,i)=>{if(AVPRE[i]&&!shVis(AVPRE[i]))return"";const lk=AVPRE[i]&&!WAL.own.includes(AVPRE[i]);return`<button class="avb${c.a===i&&!c.p?" on":""}${lk?" lck":""}" data-i="${i}" title="${AVN[i]}">${avSvg(i,52)}${lk?"<u>🔒</u>":""}</button>`}).join("")}</div></div>${btn("‹","Geri")}`);
  b.parentNode.classList.add("wd");
  b.querySelectorAll(".avb[data-i]").forEach(x=>x.onclick=async()=>{sfx("tikla");const i=+x.dataset.i;if(AVPRE[i]&&!WAL.own.includes(AVPRE[i])){shopScreen("av");return}await lookSave(i,null);gpM();draw()});
  const set=async d=>{await lookSave(null,d);gpM();draw()};
  const gg=b.querySelector('[data-k="gg"]');if(gg)gg.onclick=async()=>{sfx("tikla");let d=gpc();if(!d){try{d=await gJpeg(gp);try{localStorage.setItem("fa_gph_"+s.user.id,d)}catch(e){__ce(e)}}catch(e){toast(String(e&&e.message||e));return}}set(d)};
  b.querySelector('[data-k="lt"]').onclick=async()=>{sfx("tikla");await lookSave(null,null);gpM();draw()};
  b.querySelector('[data-k="cam"]').onclick=()=>{sfx("tikla");pickCamera(set)};
  b.querySelector('[data-k="gal"]').onclick=()=>{sfx("tikla");pickGallery(set)};
  [...b.querySelectorAll("button.mi")].pop().onclick=()=>{sfx("tikla");profileScreen()}};
 draw();await looksLoad([s.user.id]);if($("menu").querySelector(".avp"))draw()}
async function avAsk(n){n=n||0;if(avAsk.p)return;const m=$("menu");if(!m||!m.classList.contains("mm")||document.body.classList.contains("ing"))return;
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
 ["fr_elmas","fr","Elmas Çerçeve","Işıldayan elmas çerçeve",500],
 ["av_kurt","av","Kurt","Özel avatar",250,11],
 ["av_kaplan","av","Kaplan","Özel avatar",250,12],
 ["av_boga","av","Boğa","Özel avatar",250,13],
 ["av_ejder","av","Ejderha","Özel avatar",400,14],
 ["av_anka","av","Anka","Sezon 1 koleksiyon profil avatarı",0,15],
 ["fr_kor","fr","Kor Halkası","Sezon 1 koleksiyon çerçevesi",0],
 ["fr_ejder","fr","Ejder Çerçevesi","Ejder Ateşi setinin ödülü",0],
 ["fr_kutup","fr","Kutup Tacı","Kutup Fırtınası setinin ödülü",0],
 ["fr_sultan","fr","Altın Taç","Altın Çağ setinin ödülü",0],
 ["fr_fatih","fr","Büyük Fetih Çerçevesi","Büyük Fetih setinin ödülü",0],
 ["fr_anka","fr","Anka Kanatları","Anka setinin ödülü",0],
 ["fx_anka","fx","Anka Yükselişi","Sezon 1 koleksiyon fetih efekti",0],
 ["fx_yok","fx","Standart","Varsayılan fetih efekti",0],
 ["fx_alev","fx","Alev Fethi","Bölge aldığında alevler yükselir",250],
 ["fx_yildiz","fx","Yıldız Yağmuru","Bölge aldığında yıldızlar saçılır",250],
 ["fx_simsek","fx","Şimşek","Bölge aldığında şimşek çakar",300],
 ["fx_konfeti","fx","Konfeti","Bölge aldığında konfeti patlar",200],
 ["fx_altin","fx","Altın Yağmuru","Bölge aldığında altın paralar saçılır",350],
 ["fx_kilic","fx","Kılıç Darbesi","Bölge aldığında kılıçlar çapraz iner",350],
 ["fx_buz","fx","Buz Patlaması","Bölge aldığında buz kristalleri dağılır",300],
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
 ["mu_mehter","mu","Mehter Marşı","Davul ve zurnalı fetih marşı",300],
 ["mu_epik","mu","Epik Fanfar","Trompet ve timpani ile görkemli zafer",300],
 ["mu_nese","mu","Neşeli Kutlama","Parlak ve şen bir zafer melodisi",200],
 ["mu_canlar","mu","Zafer Çanları","Çan sesleriyle zafer",250]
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
const RRN=["","Sıradan","Nadir","Destansı","Efsanevi"],RAR=/*RAR*/{jk4:4,jk5:4,jk7:1,jk8:2,jk9:2,jk11:4,jk13:3,jk16:3,jk17:2,jk18:2,jks1:2,jks2:3,jks3:3,fr_gumus:1,fr_altin:2,fr_ates:3,fr_gok:2,fr_elmas:3,fr_kor:4,av_kurt:2,av_kaplan:3,av_boga:2,av_ejder:3,av_anka:4,fx_konfeti:1,fx_alev:2,fx_yildiz:2,fx_simsek:2,fx_altin:2,fx_kilic:2,fx_buz:3,fx_anka:3,mu_nese:1,mu_canlar:1,mu_epik:2,mu_mehter:3,un_akinci:1,un_muhafiz:1,un_sancak:2,un_bilge:2,un_hazine:2,un_kuzey:2,un_strateji:3,un_ejder:3,un_serdar:3,un_efendi:4,un_fatih:4,un_cihan:4,un_anka:4,rc_mor:2,rc_turuncu:2,rc_turkuaz:2,rc_pembe:2,rc_altin:3,rc_gece:3,sp1:1,sp6:1,sp2:1,sp3:1,sp4:1,sp5:1,em1:2,em2:2,fr_ejder:4,fr_kutup:4,fr_sultan:4,fr_fatih:4,fr_anka:4}/*RAR*/;
const UNV={un_akinci:"Akıncı",un_muhafiz:"Muhafız",un_sancak:"Sancaktar",un_bilge:"Bilge",un_hazine:"Hazinedar",un_kuzey:"Kuzey Bekçisi",un_strateji:"Strateji Ustası",un_ejder:"Ejder Süvarisi",un_serdar:"Serdar",un_fatih:"Fatih",un_efendi:"Arenanın Efendisi",un_cihan:"Cihan Hakimi",un_anka:"Küllerinden Doğan"};
SHOP.push(["un_yok","un","Unvansız","Adının altında unvan görünmez",0]);for(const k in UNV)SHOP.push([k,"un",UNV[k],k=="un_anka"?"Sezon 1 koleksiyon unvanı":"Adının altında görünür",0]);
const SETS=[{id:"altin",n:"Altın Çağ",a:null,it:["fr_altin","fx_altin","mu_epik","un_hazine"],rw:"fr_sultan"},{id:"kutup",n:"Kutup Fırtınası",a:11,it:["av_kurt","fr_elmas","fx_buz","un_kuzey"],rw:"fr_kutup"},{id:"ejder",n:"Ejder Ateşi",a:14,it:["av_ejder","fr_ates","fx_alev","un_ejder"],rw:"fr_ejder"},{id:"fetih",n:"Büyük Fetih",a:12,it:["av_kaplan","fx_kilic","mu_mehter","un_fatih"],rw:"fr_fatih"},{id:"anka",n:"Anka",a:15,it:["av_anka","fr_kor","fx_anka","un_anka"],rw:"fr_anka"}];
const SZI=SETS[4].it,RWD={};SETS.forEach(x=>RWD[x.rw]=x);
const NEWI=new Set([...SZI,...Object.keys(RWD),...SHOP.filter(x=>x[1]=="un").map(x=>x[0])]);
let CAT=null;
const catNow=()=>Date.now()+(CAT&&CAT.df||0),tn=n=>Number(n||0).toLocaleString("tr-TR");
const szSt=()=>!CAT||!CAT.sf?"":catNow()<CAT.sf?"once":catNow()<CAT.st?"acik":"bitti";
const shVis=id=>!NEWI.has(id)||(!!CAT&&(!(SZI.includes(id)||id=="fr_anka")||WAL.own.includes(id)||szSt()!="bitti"));
const dlOf=id=>CAT&&CAT.u===WAL.u&&catNow()<CAT.de?CAT.dl.find(d=>d[0]==id):null,prOf=it=>{const d=dlOf(it[0]);return d?d[2]:it[4]};
const unT=id=>UNV[id]?`<span class="unv r${RAR[id]||1}" data-t="${UNV[id]}">${UNV[id]}</span>`:"",unOf=u=>u&&u===WAL.u?WAL.eq&&WAL.eq.un:u&&LOOK[u]&&LOOK[u].u,unL=u=>{const t=unT(unOf(u));return t?`<em class="unl">${t}</em>`:""};
function catSet(c){CAT=c;for(const x of SHOP){const v=c.it[x[0]];if(v){x[4]=+v[0];JLV[x[0]]=+v[1]||0;RAR[x[0]]=+v[2]||1}}}
async function catLoad(){const sb=SBX();if(!sb||!sb.shopState)return;const r=await sb.shopState();if(!r||!r.items)return;
 catSet({u:WAL.u,it:r.items,dl:r.deals||[],df:Date.parse(r.now)-Date.now(),de:Date.parse(r.day_end),sf:Date.parse(r.season_from),st:Date.parse(r.season_to),so:+r.set_off||0,t:Date.now()});try{localStorage.setItem("fa_cat",JSON.stringify(CAT))}catch(e){__ce(e)}
 if(r.set){WAL.own.includes(r.set)||WAL.own.push(r.set);walSave();setDone(r.set)}}
const SHT=()=>[...(CAT?[["on","Öne Çıkanlar"]]:[]),...(CAT&&szSt()!="bitti"?[["sz",szAd(1)]]:[]),["jk","Jokerler"],...(CAT?[["un","Unvanlar"]]:[]),["fr","Çerçeveler"],["av","Avatarlar"],["fx","Fetih Efekti"],["mu","Zafer Müziği"],...(CAT?[["st","Setler"]]:[]),["rc","Takım Rengi"],["sp","Konuşma Paketleri"],["em","Emoji Paketleri"],["info","Altın Kazan"]];
const AVPRE={11:"av_kurt",12:"av_kaplan",13:"av_boga",14:"av_ejder",15:"av_anka"};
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
function lvUp(l,rw){if(document.querySelector(".ovl.lvu"))return;const e=document.createElement("div");e.className="ovl lvu";e.innerHTML=`<div class="lvx"><div class="lvr"></div><small>SEVİYE ATLADIN</small><div class="lvn">${l}</div>${rw>0?`<div class="lvg">${GC(20)}<b>+${rw}</b></div>`:""}</div>`;document.body.appendChild(e);try{sfx("sira")}catch(x){__ce(x)}const c=()=>{if(e.isConnected){e.classList.add("out");setTimeout(()=>e.remove(),300)}};e.onclick=c;setTimeout(c,3600)}
function xpChip(r){const en=document.querySelector(".ovl.end .enb");if(!en||en.querySelector(".xpn"))return;const v=lvOf(r.xp),v0=lvOf(Math.max(0,r.xp-r.added)),d=document.createElement("div");d.className="xpn";d.innerHTML=`<span class="plb">${v0.l}</span><div class="plr"><small><b>+${r.added} TP</b><em>${v.c} / ${v.n}</em></small><div class="plt"><i style="width:${v0.l<v.l?0:Math.round(v0.c*100/v0.n)}%"></i></div></div>`;en.insertBefore(d,en.querySelector(".eb"));const bar=d.querySelector(".plt i"),nb=d.querySelector(".plb");setTimeout(()=>{bar.style.width=Math.round(v.c*100/v.n)+"%";nb.textContent=v.l},350)}
window.walReset=()=>{LKU=null;XP=null;try{localStorage.removeItem("fa_xp")}catch(e){__ce(e)}WAL={g:null,own:[],eq:{},u:null,t:0};LOOK={};try{localStorage.removeItem("fa_wal")}catch(e){__ce(e)}};window.walG=()=>WAL.g;window.walD=()=>WAL.g==null?"…":(WAL.adm?"∞":WAL.g);window.WOWN=id=>WAL.own.includes(id);
const walApply=r=>{if(!r)return;WAL.g=+r.gold||0;WAL.adm=!!r.admin;WAL.nm=!!r.normal;WAL.own=WAL.adm?SHOP.map(x=>x[0]):(Array.isArray(r.owned)?r.owned:[]);WAL.eq=r.equipped&&typeof r.equipped=="object"?r.equipped:{};WAL.t=Date.now();walSave();walMenu()};
function walMenu(){try{const b=[...document.querySelectorAll("#menu .mi")].find(x=>{const t=x.querySelector("b");return t&&t.textContent=="Mağaza"});if(b){const s=b.querySelector("small");if(s)s.innerHTML=WAL.g==null?"Altınla alışveriş":GC(12)+" "+(WAL.adm?"∞":WAL.g)+" altın"}const g=document.querySelector("#abg b");if(g)g.textContent=WAL.g==null?"…":(WAL.adm?"∞":WAL.g)}catch(e){__ce(e)}}
async function walLoad(force){const sb=SBX();if(!sb||!sb.wallet)return WAL;if(!force&&Date.now()-WAL.t<20000)return WAL;let s=null,sok=false;try{s=await sb.session();sok=true}catch(e){__ce(e)}if(!s){if(sok&&WAL.u){WAL={g:null,own:[],eq:{},u:null,t:0};XP=null;try{localStorage.removeItem("fa_wal");localStorage.removeItem("fa_xp")}catch(e){__ce(e)}xpDraw()}return WAL}
 if(WAL.u&&WAL.u!==s.user.id){WAL={g:null,own:[],eq:{},u:null,t:0}}WAL.u=s.user.id;
 try{walApply(await sb.wallet());frGuard()}catch(e){__ce(e)}xpLoad();return WAL}
let FRG=0;async function frGuard(){if(FRG)return;FRG=1;try{if(!WAL.u)return;await looksLoad([WAL.u]);const l=LOOK[WAL.u]||lkSelf();
 if(!WAL.adm){if(l&&l.f&&!WAL.own.includes(l.f)){try{localStorage.setItem("fa_admfr",l.f)}catch(e){__ce(e)}await lookSave(undefined,undefined,null);try{acctDraw()}catch(e){__ce(e)}}}
 else{let f=null;try{f=localStorage.getItem("fa_admfr")}catch(e){__ce(e)}if(f&&l&&!l.f){try{localStorage.removeItem("fa_admfr")}catch(e){__ce(e)}await lookSave(undefined,undefined,f);try{acctDraw()}catch(e){__ce(e)}}}}catch(e){__ce(e)}finally{FRG=0}}
async function walEarn(kind,amt,key){const sb=SBX();if(!sb||!sb.goldEarn||!(amt>0))return null;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return null;
 try{const r=await sb.goldEarn(kind,Math.round(amt),key||null);if(r&&r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}return r}catch(e){return null}}
async function walPen(amt){if(WAL.adm)return null;const sb=SBX();if(!sb||!sb.goldPenalty)return null;try{const r=await sb.goldPenalty(Math.round(amt));if(r&&r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}return r}catch(e){return null}}
window.walPen=walPen;
let DLG="",DLB=0;
async function dlgLogin(){if(DLB)return;DLB=1;let u="";try{const sb=SBX();if(!sb||!sb.dailyLogin)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}u=s&&s.user&&s.user.id||"";if(!u||DLG===u)return;
 DLG=u;const r=await sb.dailyLogin();if(!r)return;if(r.gold!=null){WAL.g=+r.gold;WAL.t=Date.now();walSave();walMenu()}if(!r.claimed)return;
 let n=0;const go=()=>{if($("menu").style.display!=="flex"&&++n<80)return setTimeout(go,1500);dlgShow(r)};setTimeout(go,900)}catch(e){if(u){const x=u;setTimeout(()=>{if(DLG===x)DLG=""},60000)}try{window.__rp&&window.__rp("GİRİŞ ÖDÜLÜ",e&&e.message||e,"daily_login",null,2)}catch(x){__ce(x)}}finally{DLB=0}}
window.setInterval(()=>{try{if(!document.hidden&&$("menu").style.display==="flex")dlgLogin()}catch(e){__ce(e)}},2500);
function dlgShow(r){const R=r.rewards||[10,15,20,25,30,35,50],p=r.pos||1,e=document.createElement("div");e.className="ovl nws";
 e.innerHTML=`<div class="nwb"><small class="nwk">GÜNLÜK GİRİŞ ÖDÜLÜ</small><b class="nwt">+${r.added} altın</b><div class="dgr">${R.map((a,i)=>`<div class="dgc${i+1<p?" dn":i+1==p?" nw":""}${i==6?" bg":""}"><small>${i+1}. gün</small><span>${GC(i==6?34:24)}</span><b>${a}</b>${i+1<p?'<i><svg viewBox="0 0 24 24" width="14" height="14"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></i>':""}</div>`).join("")}</div><div class="nwa"><button class="nw1">Tamam</button></div></div>`;
 document.body.appendChild(e);try{sfx("badge")}catch(x){__ce(x)}
 const cg=document.querySelector("#abg b"),fin=r.gold!=null?+r.gold:WAL.g,old=(fin!=null&&!WAL.adm)?fin-(r.added||0):null;if(cg&&old!=null)cg.textContent=old;let cl=0;
 e.querySelector(".nw1").onclick=()=>{if(cl)return;cl=1;sfx("tikla");const tg=document.querySelector("#abg"),src=e.querySelector(".nwt");
  if(!tg||!src||document.body.classList.contains("low")||!e.animate){e.remove();walMenu();return}
  const sr=src.getBoundingClientRect(),tr=tg.getBoundingClientRect(),N=Math.min(14,4+Math.round((r.added||10)/5)),per=(r.added||0)/N;let got=0;
  e.style.transition="opacity .5s ease .2s";e.style.opacity="0";e.querySelector(".nwb").style.pointerEvents="none";
  for(let i=0;i<N;i++){const c=document.createElement("div");c.innerHTML=GC(26);c.style.cssText="position:fixed;z-index:120;left:0;top:0;pointer-events:none;will-change:transform";document.body.appendChild(c);
   const sx=sr.left+sr.width/2-13+(Math.random()-.5)*90,sy=sr.top+sr.height/2-13+(Math.random()-.5)*24,ex=tr.left+tr.width*.3,ey=tr.top+tr.height/2-13,mx=(sx+ex)/2+(Math.random()-.5)*120,my=Math.min(sy,ey)-30-Math.random()*50;
   const an=c.animate([{transform:`translate(${sx}px,${sy}px) scale(1)`,opacity:1},{transform:`translate(${mx}px,${my}px) scale(1.15)`,opacity:1,offset:.45},{transform:`translate(${ex}px,${ey}px) scale(.55)`,opacity:.9}],{duration:900+Math.random()*250,delay:i*70,easing:"cubic-bezier(.45,.05,.55,.95)",fill:"both"});
   an.onfinish=()=>{c.remove();got++;if(cg&&old!=null)cg.textContent=Math.min(fin,Math.round(old+per*got));try{sfx("tikla")}catch(x){__ce(x)}tg.animate([{transform:"scale(1)"},{transform:"scale(1.14)"},{transform:"scale(1)"}],{duration:160});if(got==N){walMenu();e.remove()}}}
  setTimeout(()=>{if(e.isConnected){e.remove();walMenu()}},4500)}}
window.dlgLogin=dlgLogin;window.dlgShow=dlgShow;
async function walBuy(id){const sb=SBX(),it=SHOP.find(x=>x[0]==id);const r=await sb.shopBuy(id,CAT?prOf(it):null);walApply(r);if(r&&r.set)setTimeout(()=>setDone(r.set),500);return r}
// --- kazanç kancaları
function walChip(add,note){const en=document.querySelector(".ovl.end .enb");if(!en||en.querySelector(".gnp"))return;const d=document.createElement("div");d.className="gnp";d.innerHTML=`<span class="gni">${GC(18)}</span><b>+0</b><small>${note||"altın kazandın"}</small>`;en.insertBefore(d,en.querySelector(".eb"));sfx("ok");const b=d.querySelector("b");const t0=performance.now();const tk=n=>{const k=Math.min(1,(n-t0)/900);b.textContent="+"+Math.round(add*k);if(k<1)requestAnimationFrame(tk)};requestAnimationFrame(tk)}
async function walMatch(a){if(typeof TUT!=="undefined"&&TUT.on)return;const sb=SBX();if(!sb||!sb.goldEarn)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;
 const w=a[0],el=a[2];let sc=[0,0,0];try{sc=[0,1,2].map(k=>SC(k))}catch(e){__ce(e)}
 let place=w==0?1:1+RS().filter(k=>sc[k]>sc[0]).length;if(place<1)place=1;if(place>3)place=3;if(M4)place=w==0?1:2;
 let rg=0;try{rg=RG.filter(r=>r.o===0).length}catch(e){__ce(e)}
 let amt=(M4?[0,40,15,8]:[0,30,15,8])[place]+Math.min(20,rg*2);if(el)amt=Math.min(amt,8);if(OL.on)amt=Math.round(amt*1.5);
 const r=await walEarn("match",amt,null);if(r&&r.added>0)walChip(r.added,place==1?"zafer ödülü":"maç ödülü");else if(r&&r.capped)walChip(0,"")
 let ok=0;try{ok=+(STS[0]&&STS[0].ok)||0}catch(e){__ce(e)}let tp=[0,50,30,20][place]+Math.min(20,ok*2);if(el)tp=Math.min(tp,20);if(OL.on)tp=Math.round(tp*1.5);
 const x=await xpEarn("match",tp,null);if(x&&x.added>0)xpChip(x)}
function walTier(r){try{if(r.tier!=r.tier0&&r.cups>r.before){const i=TIERS.findIndex(t=>t[0]==r.tier);if(i>0)walEarn("tier",50*i,"t:"+r.tier).then(x=>{if(x&&x.added>0)toast("Lig atladın: +"+x.added+" altın")})}}catch(e){__ce(e)}}
window.walDaily=walDaily; let WMP=null;async function walDaily(keys){for(const k of keys){if(/^dls:/.test(k)){const n=+k.slice(4),sb=SBX();try{await WMP}catch(e){__ce(e)}try{const x=sb&&sb.streakClaim?await sb.streakClaim(n):null;if(x){if(x.gold!=null){WAL.g=+x.gold;WAL.t=Date.now();walSave();walMenu()}if(x.added>0)toast(n+" günlük seri ödülü: +"+x.added+" altın")}}catch(e){__ce(e)}continue}const big=/^dla:/.test(k);const y=await xpEarn("task",big?50:25,k);const x=await walEarn("task",big?20:10,k);if(x&&x.added>0)toast((big?"Tüm görevler tamam: +":"Görev ödülü: +")+x.added+" altın"+(y&&y.added>0?" · +"+y.added+" TP":""))}}
{const o=window.showEnd;window.showEnd=function(...a){const r=o.apply(this,a);try{WMP=walMatch(a)}catch(e){__ce(e)}return r}}
window.setTimeout(()=>walLoad(true).then(()=>WAL.u&&catLoad()).catch(e=>__ce(e)),2500);window.setInterval(()=>{if(!document.hidden)walLoad()},60000);
// Ana menüde mağaza ikonunun önündeki şerit: günün en yüksek indirimi. Mağaza o gün açılınca hareket durur, şerit kalır.
let SHT0=0;
function shTag(){if(WAL.u&&(!CAT||CAT.u!==WAL.u||CAT.de<=catNow())&&Date.now()-SHT0>6e4&&performance.now()>6e3){SHT0=Date.now();catLoad().catch(e=>__ce(e))}
 const b=document.querySelector('#menu.mm .mi[data-k="shop"]');if(!b)return;
 const m=CAT&&WAL.u&&CAT.u===WAL.u&&CAT.de>catNow()?Math.max(0,...CAT.dl.filter(d=>!WAL.own.includes(d[0])).map(d=>+d[1]||0)):0;let sn="";try{sn=localStorage.getItem("fa_shs")}catch(e){__ce(e)}
 b.classList.toggle("shgf",m>0);b.classList.toggle("shyn",m>0&&sn!=String(CAT.de));let e=b.querySelector(".shsr");if(!m){if(e)e.remove();return}
 if(!e){e=document.createElement("i");e.className="shsr";b.querySelector(".ic").appendChild(e)}const t="%"+m+" İNDİRİM";if(e.textContent!=t)e.textContent=t}
LOOP(shTag,1000);
{const _m=showMenu;showMenu=function(){const r=_m.apply(this,arguments);try{shTag()}catch(e){__ce(e)}return r}}
// --- Mağaza ekranı
const INFO=()=>`<div class="inf"><h4>Altın nasıl kazanılır?</h4><ul><li><b>Maçlar:</b> Maç sonunda 1. olana 30, 2. olana 15, 3. olana 8 altın verilir. Maç bitiminde sahip olunan her bölge için ayrıca 2 altın eklenir (en fazla 20).</li><li><b>Seviye atlama:</b> Her yeni seviyede 25 altın, her 5. seviyede 100 altın verilir. TP maçlardan ve günlük görevlerden kazanılır.</li><li><b>Online maçlar:</b> Kazanılan altın 1,5 katına çıkar.</li><li><b>Günlük görevler:</b> Tamamlanan her görev için 10 altın verilir. Üç görevin tamamı bitirildiğinde ek olarak 20 altın kazanılır.</li><li><b>Seri ödülleri:</b> Art arda oynanan gün sayısı 3, 7, 14 ve 30 olduğunda sırasıyla 50, 120, 300 ve 700 altın verilir.</li><li><b>Günlük giriş:</b> Türkiye saatiyle her gün 00.00-24.00 arasında girildiğinde 7 günlük seride ödül verilir; 7. gün ödülü en yüksektir. Bir gün atlanırsa seri 1. güne döner.</li><li><b>Lig atlama:</b> Üst lige çıkıldığında Bronz için 50, Gümüş için 100, Altın için 150, Elmas için 200, Efsane için 250 altın verilir.</li><li><b>Başlangıç hediyesi:</b> Yeni hesaplara 100 altın tanımlanır.</li></ul><p>Bir maçtan en fazla 70 altın kazanılabilir. Maçlardan elde edilen günlük kazanç sınırı 400 altındır. Elenen oyuncular maçtan en fazla 8 altın alır. Eğitim modunda altın kazanılmaz.</p></div>`;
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
 const l=LOOK[WAL.u]||lkSelf();return`<span class="spv">${avH({a:l.a!=null?l.a:0,p:null,f:id},RWD[id]||id=="fr_kor"?40:56,"")}</span>`};
const FXI={"fx_anka": "<path d=\"M18.2 6.5Q18.31 3.53 19.86 1.57Q20.31 4.18 18.8 6.7ZM17.47 7.44Q19.31 4.2 21.93 2.57Q20.86 5.63 17.93 7.86ZM16.76 8.38Q19.8 5.96 22.95 5.32Q20.73 7.85 17.04 8.94ZM16.07 9.31Q19.54 8.12 22.53 8.64Q19.75 10.21 16.13 9.93ZM15.38 10.21Q18.72 10.19 21.1 11.64Q18.22 12.23 15.22 10.83ZM14.67 11.08Q17.51 11.95 19.01 13.95Q16.37 13.72 14.33 11.61ZM13.95 11.88Q16.15 13.36 16.74 15.54Q14.5 14.67 13.45 12.27ZM13.2 12.49Q14.7 14.29 14.46 16.29Q12.72 15.01 12.6 12.71ZM5.2 6.7Q3.69 4.18 4.14 1.57Q5.69 3.53 5.8 6.5ZM6.07 7.86Q3.14 5.63 2.07 2.57Q4.69 4.2 6.53 7.44ZM6.96 8.94Q3.27 7.85 1.05 5.32Q4.2 5.96 7.24 8.38ZM7.87 9.93Q4.25 10.21 1.47 8.64Q4.46 8.12 7.93 9.31ZM8.78 10.83Q5.78 12.23 2.9 11.64Q5.28 10.19 8.62 10.21ZM9.67 11.61Q7.63 13.72 4.99 13.95Q6.49 11.95 9.33 11.08ZM10.55 12.27Q9.5 14.67 7.26 15.54Q7.85 13.36 10.05 11.88ZM11.4 12.71Q11.28 15.01 9.54 16.29Q9.3 14.29 10.8 12.49ZM12 17.2C10.3 15.4 10.4 12.7 11.3 11.2 11 9.8 11 8.4 12 7.6c.8-.5 1.7-.1 1.9.6l1.5.8-1.5.3c-.5.6-.6 1.2-.4 1.9C14.2 12.7 13.7 15.4 12 17.2ZM12.26 16.51Q11.73 19.61 9.9 21.59Q9.97 18.9 11.74 16.29ZM12.29 16.4Q12.95 20.14 12 23.2Q11.05 20.14 11.71 16.4ZM12.26 16.29Q14.03 18.9 14.1 21.59Q12.27 19.61 11.74 16.51Z\" fill=\"#ff7a1a\" stroke=\"#ffd257\" stroke-width=\".35\"/>", "fx_yok": "<circle cx=\"12\" cy=\"12\" r=\"8\"/><path d=\"M6.3 17.7L17.7 6.3\"/>", "fx_alev": "<path d=\"M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.2 2-4 .2 1.6 1 2.4 2 2.6C10.6 8.6 11 5.6 12 3z\" fill=\"#ff8a2a\" stroke=\"#ffd08a\"/>", "fx_yildiz": "<path d=\"M12 3l2.7 5.8 6.3.8-4.6 4.3 1.2 6.3L12 17.1 6.4 20.2l1.2-6.3L3 9.6l6.3-.8z\" fill=\"#ffd54a\" stroke=\"#fff3b0\"/>", "fx_simsek": "<path d=\"M13.5 2.5L5.5 13h5.2l-1.2 8.5L18.5 10h-5.4z\" fill=\"#7fd4ff\" stroke=\"#e6f6ff\"/>", "fx_konfeti": "<rect x=\"4\" y=\"6\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#ff4d6d\" stroke=\"none\" transform=\"rotate(-25 5 9)\"/><rect x=\"11\" y=\"3.5\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#4cc9f0\" stroke=\"none\" transform=\"rotate(20 12 6)\"/><rect x=\"16\" y=\"11\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#ffd54a\" stroke=\"none\" transform=\"rotate(-15 17 14)\"/><rect x=\"7\" y=\"14\" width=\"3.2\" height=\"6\" rx=\".8\" fill=\"#7bd88f\" stroke=\"none\" transform=\"rotate(35 8 17)\"/>", "fx_altin": "<circle cx=\"12\" cy=\"12\" r=\"8\" fill=\"#ffc933\" stroke=\"#8a5a05\"/><circle cx=\"12\" cy=\"12\" r=\"5.2\" stroke=\"#fff2a8\"/><path d=\"M12 8.5v7\" stroke=\"#8a5a05\"/>", "fx_kilic": "<path d=\"M5 19L18 6M14 6h4v4\" stroke=\"#e8eef6\"/><path d=\"M19 19L6 6M6 10V6h4\" stroke=\"#ffd08a\"/><path d=\"M4 20l2.4-2.4M20 20l-2.4-2.4\" stroke=\"#b8860b\"/>", "fx_buz": "<path d=\"M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9\" stroke=\"#bfe9ff\"/><path d=\"M12 3l-2 2.2M12 3l2 2.2M12 21l-2-2.2M12 21l2-2.2\" stroke=\"#bfe9ff\"/>", "mu_klasik": "<path d=\"M3 10v4h3l8 4V6L6 10H3z\" fill=\"#ffd54a\" stroke=\"#fff3b0\"/><path d=\"M17 9c1.4 1.8 1.4 4.2 0 6M19.5 6.5c2.6 3.2 2.6 7.8 0 11\"/>", "mu_mehter": "<ellipse cx=\"12\" cy=\"9\" rx=\"8\" ry=\"3\" fill=\"#c0392b\"/><path d=\"M4 9v7c0 1.7 3.6 3 8 3s8-1.3 8-3V9\"/><path d=\"M8 3l4 6M16 3l-4 6\" stroke=\"#ffd54a\"/>", "mu_epik": "<path d=\"M9 18V6l10-2v12\" /><circle cx=\"7\" cy=\"18\" r=\"2.4\" fill=\"#ffd54a\"/><circle cx=\"17\" cy=\"16\" r=\"2.4\" fill=\"#ffd54a\"/>", "mu_nese": "<path d=\"M5 20l3-11 8 8z\" fill=\"#ff9f1c\" stroke=\"#ffd08a\"/><path d=\"M13 5l.6 2M17 8l2-.6M15 3.5v.01M19.5 12l1.8.4\" stroke=\"#ff4d6d\"/>", "mu_canlar": "<path d=\"M6 17c1.5-1.2 2-3 2-6a4 4 0 0 1 8 0c0 3 .5 4.8 2 6z\" fill=\"#ffd54a\" stroke=\"#fff3b0\"/><path d=\"M10 20a2 2 0 0 0 4 0M12 4V3\"/>"};const FXV={"fx_kilic": "<svg viewBox=\"0 0 48 48\" style=\"width:46px!important;height:46px!important\" aria-hidden=\"true\"><defs><linearGradient id=\"swb\" x1=\"0\" x2=\"1\"><stop offset=\"0\" stop-color=\"#7b879b\"/><stop offset=\".48\" stop-color=\"#f7fbff\"/><stop offset=\".56\" stop-color=\"#c8d3e2\"/><stop offset=\"1\" stop-color=\"#7f8ba0\"/></linearGradient><linearGradient id=\"swg\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#fff1a8\"/><stop offset=\".55\" stop-color=\"#e0a826\"/><stop offset=\"1\" stop-color=\"#8a5a05\"/></linearGradient><radialGradient id=\"swf\"><stop offset=\"0\" stop-color=\"#fff\" stop-opacity=\".95\"/><stop offset=\"1\" stop-color=\"#ffd08a\" stop-opacity=\"0\"/></radialGradient></defs><g transform=\"translate(24 22) scale(.92) translate(-24 -24) rotate(36 24 30)\"><path d=\"M24 2.5l3 6.2v21.3h-6V8.7z\" fill=\"url(#swb)\" stroke=\"#4d586a\" stroke-width=\".7\" stroke-linejoin=\"round\"/><path d=\"M24 7v21\" stroke=\"#5b6678\" stroke-width=\".9\"/><path d=\"M22.6 8v20\" stroke=\"#fff\" stroke-opacity=\".8\" stroke-width=\".5\"/><path d=\"M16.5 30.2q.6-2.3 3-2.2h9q2.4-.1 3 2.2-.6 2.4-3 2.2h-9q-2.4.2-3-2.2z\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".7\"/><rect x=\"22.6\" y=\"32.2\" width=\"2.8\" height=\"7\" rx=\".8\" fill=\"#5a3218\" stroke=\"#2e170a\" stroke-width=\".5\"/><circle cx=\"24\" cy=\"41.6\" r=\"2.4\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".6\"/><circle cx=\"24\" cy=\"41.6\" r=\".9\" fill=\"#d7263d\"/></g><g transform=\"translate(24 22) scale(.92) translate(-24 -24) rotate(-36 24 30)\"><path d=\"M24 2.5l3 6.2v21.3h-6V8.7z\" fill=\"url(#swb)\" stroke=\"#4d586a\" stroke-width=\".7\" stroke-linejoin=\"round\"/><path d=\"M24 7v21\" stroke=\"#5b6678\" stroke-width=\".9\"/><path d=\"M22.6 8v20\" stroke=\"#fff\" stroke-opacity=\".8\" stroke-width=\".5\"/><path d=\"M16.5 30.2q.6-2.3 3-2.2h9q2.4-.1 3 2.2-.6 2.4-3 2.2h-9q-2.4.2-3-2.2z\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".7\"/><rect x=\"22.6\" y=\"32.2\" width=\"2.8\" height=\"7\" rx=\".8\" fill=\"#5a3218\" stroke=\"#2e170a\" stroke-width=\".5\"/><circle cx=\"24\" cy=\"41.6\" r=\"2.4\" fill=\"url(#swg)\" stroke=\"#6b4304\" stroke-width=\".6\"/><circle cx=\"24\" cy=\"41.6\" r=\".9\" fill=\"#d7263d\"/></g><circle cx=\"24\" cy=\"15\" r=\"7\" fill=\"url(#swf)\"/><path d=\"M24 9.5v11M18.5 15h11\" stroke=\"#fff\" stroke-width=\".9\" stroke-linecap=\"round\" opacity=\".9\"/></svg>", "fx_buz": "<svg viewBox=\"0 0 48 48\" style=\"width:46px!important;height:46px!important\" aria-hidden=\"true\"><defs><linearGradient id=\"icl\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#6fb4ee\"/><stop offset=\"1\" stop-color=\"#2c6fc0\"/></linearGradient><linearGradient id=\"icr\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#f2fbff\"/><stop offset=\"1\" stop-color=\"#8fcdf5\"/></linearGradient><radialGradient id=\"icg\"><stop offset=\"0\" stop-color=\"#bfe9ff\" stop-opacity=\".9\"/><stop offset=\"1\" stop-color=\"#bfe9ff\" stop-opacity=\"0\"/></radialGradient></defs><ellipse cx=\"24\" cy=\"41\" rx=\"20\" ry=\"5\" fill=\"url(#icg)\"/><g stroke=\"#fff\" stroke-width=\".8\" stroke-linejoin=\"round\"><g transform=\"rotate(-24 14 40)\"><path d=\"M9.5 40V22l4.5-8v26z\" fill=\"url(#icl)\"/><path d=\"M14 14l4.5 8v18H14z\" fill=\"url(#icr)\"/><path d=\"M9.5 22L14 14l4.5 8z\" fill=\"#fff\" fill-opacity=\".55\"/></g><g transform=\"rotate(24 34 40)\"><path d=\"M29.5 40V24l4.5-7v23z\" fill=\"url(#icl)\"/><path d=\"M34 17l4.5 7v16H34z\" fill=\"url(#icr)\"/><path d=\"M29.5 24L34 17l4.5 7z\" fill=\"#fff\" fill-opacity=\".55\"/></g><path d=\"M17.5 41V15L24 3.5V41z\" fill=\"url(#icl)\"/><path d=\"M24 3.5L30.5 15v26H24z\" fill=\"url(#icr)\"/><path d=\"M17.5 15L24 3.5 30.5 15z\" fill=\"#fff\" fill-opacity=\".6\"/></g><path d=\"M20.4 18v16\" stroke=\"#fff\" stroke-opacity=\".65\" stroke-width=\".8\" stroke-linecap=\"round\"/><path d=\"M40 8l1 2.4 2.4 1-2.4 1-1 2.4-1-2.4-2.4-1 2.4-1zM7 11l.7 1.6 1.6.7-1.6.7L7 15.6l-.7-1.6-1.6-.7 1.6-.7z\" fill=\"#fff\"/></svg>"};const fxIc=id=>FXV[id]?`<span class="spv">${FXV[id]}</span>`:id=="fx_altin"?`<span class="spv">${GC(44)}</span>`:`<span class="spv"><svg viewBox="0 0 24 24" width="42" height="42" fill="none" stroke="#e8eef6" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">${FXI[id]||FXI.fx_yok}</svg></span>`;
const JLV={fr_gumus:2,sp1:3,sp6:3,rc_mor:3,rc_turuncu:3,rc_turkuaz:3,rc_pembe:3,fr_altin:5,fx_konfeti:5,fx_altin:7,fx_kilic:9,fx_buz:12,rc_altin:5,rc_gece:5,bay_kartal:5,bay_aslan:5,bay_kurt:5,bay_kaplan:5,bay_boga:5,mu_nese:5,sp2:5,sp3:5,av_kurt:7,av_kaplan:7,av_boga:7,fx_alev:7,fx_yildiz:7,bay_ejder:7,mu_canlar:7,sp4:7,sp5:7,fr_ates:9,fx_simsek:9,mu_mehter:9,mu_epik:9,em1:9,em2:9,fr_gok:12,av_ejder:12,fr_elmas:15,jk9:2,jk7:3,jk13:4,jk17:6,jk8:8,jk18:10,jk16:12,jk11:14,jk4:16,jk5:18},myLv=()=>{try{if(xpOk())return lvOf(XP.x).l}catch(e){__ce(e)}return(window.LVL&&WAL&&WAL.u&&window.LVL[WAL.u])||1},lvLock=id=>!WAL.adm&&JLV[id]&&myLv()<JLV[id]?JLV[id]:0;
function lvLockPop(id){try{const need=JLV[id],it=SHOP.find(x=>x[0]==id)||[id,"",""],isj=/^jk\d/.test(id),k=+String(id).slice(2),D=isj&&JKD[k]?JKD[k]:{n:it[2],c:"#2f6fb0"},my=myLv();document.querySelectorAll(".lkp").forEach(e=>e.remove());const e=document.createElement("div");e.className="lkp";const f=Math.max(0,Math.min(1,(my-1)/Math.max(1,need-1)));
 e.innerHTML=`<div class="lkc" style="--jc:${D.c}"><div class="lki"><i class="jki2${isj?" jj":""}">${isj?JSV(k):(typeof shopPrev=="function"?shopPrev(it):"")}</i><svg class="lkl" viewBox="0 0 24 24"><path fill="#fff" d="M7 11V8a5 5 0 0 1 10 0v3h1.5v10h-13V11zm2 0h6V8a3 3 0 0 0-6 0z"/></svg></div><b>${D.n}</b><span>Seviye ${need}\u2019de açılır</span><div class="lkbr"><u style="--w:${Math.round(f*100)}%"></u></div><small>Seviyen ${my} / ${need}</small></div>`;
 document.body.appendChild(e);const x=()=>{e.classList.add("out");setTimeout(()=>e.remove(),260)};e.onclick=x;setTimeout(x,2600)}catch(er){tstShow("Bu joker daha sonra açılır",3000)}}
const rrT=id=>RAR[id]?`<i class="rrt">${RRN[RAR[id]]}</i>`:"",rrC=id=>RAR[id]?" rr"+RAR[id]:"";
const avMy=()=>{const l=lkCur();return l&&l.a!=null&&l.a!=15?l.a:10};
// sağdaki düğme(ler): önizleme + durum
function shBtn(it,eq){const[id,ty]=it,own=WAL.own.includes(id),lk=lvLock(id),isd=/_(klasik|yok)$/.test(id),d=dlOf(id),use='<button class="sbn use" disabled>Kullanılıyor</button>';let a;
 if(ty=="rc"&&RC_SOON&&!isd)a='<button class="sbn soon" disabled>Yakında</button>';
 else if(own||isd){
  if(ty=="fr")a=eq.f==id?use:`<button class="sbn ok" data-e="${id}">Kullan</button>`;
  else if(ty=="av")a=eq.a==it[5]&&!eq.p?use:`<button class="sbn ok" data-a="${it[5]}">Kullan</button>`;
  else if(["fx","mu","rc","bay","un"].includes(ty)){const cu=WAL.eq[ty]||"";a=(isd?!cu:cu==id)?use:`<button class="sbn ok" data-q="${id}" data-s="${ty}">Kullan</button>`}
  else a=`<button class="sbn use" disabled>${ty=="sp"||ty=="em"?"Satın alındı":"Açık ✓"}</button>`}
 else if(RWD[id])a='<button class="sbn soon" data-go="st">Set ödülü</button>';
 else if(SZI.includes(id)&&szSt()!="acik")a='<button class="sbn soon" disabled>1 Ocak</button>';
 else if(lk)a=`<button class="sbn soon" data-lk="${lk}" data-id="${id}">Seviye ${lk}<em>${GC(11)}${tn(prOf(it))}</em></button>`;
 else a=`<button class="sbn buy" data-b="${id}">${GC(13)} ${d?`<s>${tn(it[4])}</s>`:""}${tn(prOf(it))}</button>`;
 return`<span class="sbs">${(ty=="fx"||ty=="mu")&&!isd?`<button class="sbn pv" data-p="${id}" title="Önizle">▶</button>`:""}${a}</span>`}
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
const stPv=(x,z)=>x.a==null?frE(x.rw,z):avH({a:x.a,p:null,f:x.rw},z,"");
const ITT={av:"Avatar",fr:"Çerçeve",fx:"Fetih efekti",mu:"Zafer müziği",un:"Unvan"};
// set parçası: çerçevenin içi boş çizilir, avatar sanılmasın
const stPc=it=>it[1]=="fr"?`<span class="spv">${frE(it[0],56)}</span>`:shopPrev(it);
// set halinde alım (v297): kalan parçaların tamamı birlikte alınırsa indirimli. Fiyatı sunucu da aynı kuralla hesaplar.
const stBuy=x=>{const of=CAT&&CAT.so;if(!of||CAT.u!==WAL.u)return null;const L=x.it.filter(i=>!WAL.own.includes(i)).map(i=>SHOP.find(y=>y[0]==i));if(L.length<2)return null;
 return{of,L,full:L.reduce((t,i)=>t+i[4],0),pr:L.reduce((t,i)=>t+Math.min(Math.round(i[4]*(100-of)/1000)*10,prOf(i)),0),lv:L.map(i=>lvLock(i[0])).reduce((a,b)=>Math.max(a,b),0),soon:x.id=="anka"&&szSt()!="acik"}};
function stBtn(x){const s=stBuy(x);if(!s)return"";const pr=`<s>${tn(s.full)}</s>${tn(s.pr)}`;
 return`<div class="sty"><u>%${Math.round((1-s.pr/s.full)*100)}</u><span>${s.L.length==4?"Set halinde":"Kalan "+s.L.length+" parça birlikte"}</span>${s.soon?'<button class="sbn soon" disabled>1 Ocak</button>':s.lv?`<button class="sbn soon" disabled>Seviye ${s.lv}<em>${GC(11)}${tn(s.pr)}</em></button>`:`<button class="sbn buy" data-sb="${x.id}">${GC(13)} ${pr}</button>`}</div>`}
function setAsk(sid,done,earn){const x=SETS.find(y=>y.id==sid),s=x&&stBuy(x);if(!s||s.soon||s.lv)return;const have=WAL.g||0,ok=have>=s.pr,e=document.createElement("div");e.className="shq";
 e.innerHTML=`<div class="shc sbk"><b class="shn">${x.n} Seti</b><div class="sbl">${s.L.map(i=>`<span class="${rrC(i[0]).trim()}">${stPc(i)}<small>${i[2]}<em>${ITT[i[1]]}</em></small></span>`).join("")}<i>+</i><span class="rw">${stPv(x,46)}<small>${SHOP.find(y=>y[0]==x.rw)[2]}<em>Hediye çerçeve</em></small></span></div><small class="shs">Set tamamlanır, ${SHOP.find(y=>y[0]==x.rw)[2]} hediye</small><div class="shpc">${GC(20)}<s>${tn(s.full)}</s><b>${tn(s.pr)}</b></div>${ok?`<div class="shbl"><span>Bakiye</span><b>${tn(have)}</b><i>›</i><b class="shnw">${tn(have-s.pr)}</b></div>`:`<div class="shlw"><div class="shbar"><i style="width:${Math.max(4,Math.min(100,have/s.pr*100))}%"></i></div><span>${tn(s.pr-have)} altın eksik</span></div>`}<div class="shbt"><button class="shx">${ok?"Vazgeç":"Kapat"}</button>${ok?'<button class="shy">Seti Al</button>':'<button class="shy shw">Altın Kazan</button>'}</div></div>`;document.body.appendChild(e);
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200)},y=e.querySelector(".shy");e.onclick=v=>{if(v.target===e){sfx("tikla");cl()}};e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};
 y.onclick=async()=>{sfx("tikla");if(!ok){cl();earn&&earn();return}y.disabled=true;try{const r=await SBX().shopBuySet(sid,s.pr);walApply(r);sfx("badge");cl();done&&done();if(r&&r.set)setTimeout(()=>setDone(r.set),500)}catch(er){y.disabled=false;const m=String(er&&er.message||er);toast(m);if(/Fiyat değişti/.test(m)){cl();catLoad().then(()=>done&&done()).catch(z=>__ce(z))}}}}
// set kartı: dört parça ve ödül çerçevesi
function stCard(x,eq){const n=stN(x),ow=WAL.own.includes(x.rw);
 return`<div class="stw${ow?" own":""}"><div class="stt"><b>${x.n}</b><small>${ow?"Tamamlandı":n+" / 4 parça"}</small></div><div class="stp">${x.it.map(i=>{const it=SHOP.find(y=>y[0]==i),o=WAL.own.includes(i);return`<button type="button" class="stk${rrC(i)}${o?" ok":""}" data-pc="${i}">${stPc(it)}<span>${it[2]}<em>${ITT[it[1]]}</em></span></button>`}).join("")}</div><div class="str"><span class="stf">${stPv(x,58)}</span><small>Ödül çerçevesi</small>${ow?(eq.f==x.rw?'<button class="sbn use" disabled>Kullanılıyor</button>':`<button class="sbn ok" data-e="${x.rw}">Kullan</button>`):`<span>${SHOP.find(y=>y[0]==x.rw)[2]}</span>`}</div>${stBtn(x)}</div>`}
const szTx=()=>szSt()=="once"?`Sezonun başlamasına ${cdH(CAT.sf)}`:`Sezonun bitmesine ${cdH(CAT.st)}`;
function onHTML(eq){const D=CAT.u===WAL.u&&catNow()<CAT.de?CAT.dl.map(d=>[d,SHOP.find(x=>x[0]==d[0])]).filter(x=>x[1]):[];
 return(D.length?`<div class="shcat">Günün Fırsatı<span class="gfs">Kalan süre ${cdH(CAT.de)}</span></div><div class="gfl">${D.map(([d,it])=>`<div class="gfk${rrC(it[0])}" data-id="${it[0]}"><u>%${d[1]}</u>${shopPrev(it)}<b>${unT(it[0])||it[2]}</b>${rrT(it[0])}${shBtn(it,eq)}</div>`).join("")}</div>`:"")
 +(szSt()!="bitti"?`<button type="button" class="szb" data-go="sz"><span class="szi">${avH({a:15,p:null,f:"fr_anka"},62)}</span><span class="szt"><small>Sezon 1 Koleksiyonu</small><b>Anka</b><span>${szTx()}</span></span><i>›</i></button>`:"")
 +`<div class="shcat">Setler</div>${stVis().filter(x=>x.id!="anka").map(x=>`<button type="button" class="stc" data-go="st"><span class="stf">${stPv(x,46)}</span><span><b>${x.n}</b><span class="stb4">${[0,1,2,3].map(i=>`<i class="${i<stN(x)?"on":""}"></i>`).join("")}</span></span><em>${stN(x)}/4</em></button>`).join("")}`}
const szHTML=eq=>`<div class="szh"><span class="szi">${avH({a:15,p:null,f:"fr_anka"},74)}</span><div><small>Sezon 1 Koleksiyonu</small><b>Anka</b><span>${szTx()}</span></div></div>${SZI.map(i=>shCard(SHOP.find(x=>x[0]==i),eq,1)).join("")}${stCard(SETS[4],eq)}`;
async function shopScreen(tab,fid){let au=!tab;tab=tab||(CAT?"on":"jk");const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);
 const JG={jks1:0,jks2:0,jks3:0,jk4:1,jk8:1,jk9:1,jk5:2,jk13:2,jk18:2,jk7:3,jk11:3,jk16:3,jk17:3},JGN=["Joker Slotları","Şıklı Soru Jokerleri","Tahmin Sorusu Jokerleri","Harita Jokerleri"];
 const list=eq=>{const L=v=>JLV[v[0]]||0,F=v=>/_(klasik|yok)$/.test(v[0])?0:RWD[v[0]]?9:RAR[v[0]]||1;
  return SHOP.filter(x=>x[1]==tab&&shVis(x[0])).sort((a,b)=>tab=="jk"?((JG[a[0]]??9)-(JG[b[0]]??9))||L(a)-L(b):F(a)-F(b)||L(a)-L(b)||a[4]-b[4]).map((it,i,ar)=>(tab=="jk"&&(!i||JG[ar[i-1][0]]!==JG[it[0]])?`<div class="shcat">${JGN[JG[it[0]]]||"Diğer"}</div>`:"")+(tab=="sp"||tab=="em"?(i?"":pkTop(tab=="em"))+pkCard(it,eq):shCard(it,eq))).join("")};
 const IH=()=>{const eq=lkCur()||{};return tab=="info"?INFO():tab=="on"&&CAT?onHTML(eq):tab=="sz"&&CAT&&szSt()!="bitti"?szHTML(eq):tab=="st"&&CAT?stVis().map(x=>stCard(x,eq)).join(""):list(eq)};
 const TB=()=>SHT().map(([t,n])=>`<button class="stb${t==tab?" on":""}${t=="sz"?" sz":""}" data-t="${t}">${n}${t=="rc"&&RC_SOON?'<i class="ysn">Yakında</i>':""}</button>`).join("");
 const go=t=>{sfx("tikla");au=false;tab=t;draw(true);const m=menu().querySelector(".sgr"),k=m&&m.closest(".mb");if(k)k.scrollTop=0;const o=menu().querySelector(".stb.on");if(o&&o.scrollIntoView)o.scrollIntoView({block:"nearest",inline:"center"})};
 const draw=(part)=>{
  let b=part?menu().querySelector(".mb"):null;if(b&&b.querySelector(".sgr")){b.querySelector(".sgr").innerHTML=IH();const t=b.querySelector(".sht2");if(t.children.length!=SHT().length)t.innerHTML=TB();b.querySelectorAll(".stb").forEach(x=>x.classList.toggle("on",x.dataset.t==tab));const gg=b.querySelector("#shg");if(gg)gg.textContent=WAL.g==null?"…":(WAL.adm?"∞":tn(WAL.g))}else{b=shell("Mağaza","",`<div class="shh"><button class="jbk" id="bk">‹ Geri</button><div class="sht"><b>Mağaza</b><small>Maç, görev ve lig ödülleriyle altın kazan</small></div><div class="shg">${GC(20)} <b id="shg">${WAL.g==null?"…":(WAL.adm?"∞":tn(WAL.g))}</b></div></div><div class="sht2">${TB()}</div><div class="sgr">${IH()}</div>`);b.parentNode.classList.add("wd")}
  window.__shd=()=>draw(true);
  const earn=()=>{tab="info";draw(true)},ask=id=>shopAsk(id,()=>draw(true),earn);
  b.querySelector("#bk").onclick=()=>{sfx("tikla");if(window.jsRet){const f=window.jsRet;window.jsRet=null;f()}else showMenu()};
  b.querySelectorAll(".stb").forEach(x=>x.onclick=()=>go(x.dataset.t));
  b.querySelectorAll("[data-go]").forEach(x=>x.onclick=()=>go(x.dataset.go));
  b.querySelectorAll("[data-lk]").forEach(x=>x.onclick=()=>{sfx("tikla");lvLockPop(x.dataset.id)});
  b.querySelectorAll("[data-b]").forEach(x=>x.onclick=()=>{sfx("tikla");ask(x.dataset.b)});
  b.querySelectorAll("[data-sb]").forEach(x=>x.onclick=()=>{sfx("tikla");setAsk(x.dataset.sb,()=>draw(true),earn)});
  b.querySelectorAll("[data-pc]").forEach(x=>x.onclick=()=>{sfx("tikla");const id=x.dataset.pc;if(!WAL.own.includes(id))ask(id)});
  b.querySelectorAll("[data-e]").forEach(x=>x.onclick=async()=>{sfx("tikla");await lookSave(undefined,undefined,x.dataset.e);draw(true)});
  b.querySelectorAll("[data-q]").forEach(x=>x.onclick=async()=>{sfx("tikla");try{await walEquip(x.dataset.s,x.dataset.q);draw(true)}catch(er){toast(String(er&&er.message||er))}});
  b.querySelectorAll("[data-p]").forEach(x=>x.onclick=()=>shPlay(x.dataset.p));
  b.querySelectorAll("[data-ck]").forEach(x=>x.onclick=()=>{const n=Date.now(),em=x.dataset.ck=="f";if(n-(window.__pkt||0)<(em?2300:300))return;window.__pkt=n;let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}CHATSHOW(0,x.dataset.ck,+x.dataset.ci,{el:x,n:nk,c:"#4aa8ff"})});
  b.querySelectorAll("[data-a]").forEach(x=>x.onclick=async()=>{sfx("tikla");await lookSave(+x.dataset.a,null);draw()})};
 draw();await Promise.all([walLoad(true),catLoad().catch(e=>__ce(e))]);try{if(CAT)localStorage.setItem("fa_shs",String(CAT.de))}catch(e){__ce(e)}if(!menu().querySelector(".sgr"))return;if(au&&CAT&&tab=="jk")tab="on";draw(true);
 if(fid&&!WAL.own.includes(fid)){const r=menu().querySelector(`.sit[data-id="${fid}"]`);if(r)r.scrollIntoView({block:"center"});shopAsk(fid,()=>draw(true),()=>{tab="info";draw(true)})}}
const shPlay=id=>{if(/^mu_/.test(id)){if(!vicPlay(id))toast("Ses kapalı")}else{const c=PT()?[innerHeight/2,innerWidth/2]:[innerWidth/2,innerHeight/2];fxPlay(id,c[0],c[1])}};
// geri sayımlar yalnızca mağaza açıkken işler; süre dolunca katalog yeniden okunur
LOOP(()=>{const L=document.querySelectorAll("#menu .sgr [data-cd]");if(!L.length||!CAT)return;let z=0;L.forEach(e=>{const k=+e.dataset.cd-catNow();if(k<=0)z=1;setTxt(e,cdT(k))});if(z&&Date.now()-(CAT.t||0)>15e3){CAT.t=Date.now();catLoad().then(()=>{if(document.querySelector("#menu .sgr")&&window.__shd)window.__shd()}).catch(e=>__ce(e))}},1000);
// satın alma penceresindeki büyük önizleme
function shBig(it){const[id,ty]=it,l=lkCur()||{};let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 if(ty=="fr")return avH({a:l.a!=null?l.a:avMy(),p:l.p,f:id},84,nk);if(ty=="av")return avH({a:it[5],p:null,f:l.f},84,nk);
 if(ty=="sp"||ty=="em")return pkIn(id,46,0);
 if(ty=="un")return`<span class="unp">${avH(l,46,nk)}<span><b>${esc(nk)}</b>${unT(id)}</span></span>`;return shopPrev(it)}
function shopAsk(id,done,earn){const it=SHOP.find(x=>x[0]==id);if(!it)return;if(SZI.includes(id)&&szSt()!="acik"){toast("Anka koleksiyonu 1 Ocak'ta sezonla birlikte açılır");return}if(lvLock(id)){lvLockPop(id);return}
 if(["jk7","jk11","jk16","jk17"].includes(id)&&!WAL.adm&&!WAL.own.includes("jks3")){const sl=SHOP.find(x=>x[0]=="jks3"),q=document.createElement("div");q.className="shq";q.innerHTML=`<div class="shc"><div class="shp">${shopPrev(sl)}</div><b class="shn">Harita slotu gerekli</b><p style="margin:0 0 4px;font-size:13px;line-height:1.35;opacity:.9">${it[2]} jokerini kullanabilmek için önce Harita Joker Slotunu satın almalısın.</p><div class="shbt"><button class="shx">Vazgeç</button><button class="shy">Slota Git</button></div></div>`;document.body.appendChild(q);const c=()=>{q.classList.add("out");setTimeout(()=>q.remove(),200)};q.onclick=v=>{if(v.target===q){sfx("tikla");c()}};q.querySelector(".shx").onclick=()=>{sfx("tikla");c()};q.querySelector(".shy").onclick=()=>{sfx("tikla");c();shopAsk("jks3",done,earn)};return}
 const pr=prOf(it),dl=dlOf(id),st=CAT&&SETS.find(x=>x.it.includes(id)),have=WAL.g||0,ok=have>=pr;
 const e=document.createElement("div");e.className="shq";
 e.innerHTML=`<div class="shc${rrC(id)}"><div class="shp">${shBig(it)}</div><b class="shn">${it[2]}</b>${rrT(id)}${st?`<small class="shs">${st.n} setinin parçası${CAT.so?" · Set halinde %"+CAT.so+" indirimli":""}</small>`:""}<div class="shpc">${GC(20)}${dl?`<s>${tn(it[4])}</s>`:""}<b>${tn(pr)}</b></div>${ok?`<div class="shbl"><span>Bakiye</span><b>${tn(have)}</b><i>›</i><b class="shnw">${tn(have-pr)}</b></div>`:`<div class="shlw"><div class="shbar"><i style="width:${Math.max(4,Math.min(100,have/pr*100))}%"></i></div><span>${tn(pr-have)} altın eksik</span></div>`}<div class="shbt"><button class="shx">${ok?"Vazgeç":"Kapat"}</button>${ok?'<button class="shy">Satın Al</button>':(earn?'<button class="shy shw">Altın Kazan</button>':"")}</div></div>`;document.body.appendChild(e);
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200)};
 e.onclick=ev=>{if(ev.target===e){sfx("tikla");cl()}};
 e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};
 const w=e.querySelector(".shw");if(w)w.onclick=()=>{sfx("tikla");cl();earn&&earn()};
 const n=e.querySelector(".shy:not(.shw)");if(n)n.onclick=async()=>{sfx("tikla");n.disabled=true;try{await walBuy(id);sfx("badge");cl();toast(it[2]+" artık senin");done&&done()}catch(er){n.disabled=false;const m=String(er&&er.message||er);toast(m);if(/Fiyat değişti/.test(m)){cl();catLoad().then(()=>done&&done()).catch(x=>__ce(x))}}}}
// set tamamlanınca ödül çerçevesi kartı
function setDone(rw){const x=RWD[rw];if(!x||document.querySelector(".shq.std2"))return;const l=lkCur()||{};let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const e=document.createElement("div");e.className="shq std2";e.innerHTML=`<div class="shc rr4"><small class="stz">SET TAMAMLANDI</small><div class="shp">${avH({a:l.a!=null?l.a:avMy(),p:l.p,f:rw},92,nk)}</div><b class="shn">${SHOP.find(y=>y[0]==rw)[2]}</b><small class="shs">${x.n} setinin ödülü</small><div class="shbt"><button class="shx">Sonra</button><button class="shy">Kullan</button></div></div>`;document.body.appendChild(e);sfx("badge");
 const cl=()=>{e.classList.add("out");setTimeout(()=>e.remove(),200);if(document.querySelector("#menu .sgr")&&window.__shd)window.__shd()};
 e.querySelector(".shx").onclick=()=>{sfx("tikla");cl()};e.querySelector(".shy").onclick=async()=>{sfx("tikla");e.querySelector(".shy").disabled=true;await lookSave(undefined,undefined,rw);cl()}}
window.setDone=setDone;
const lkCur=()=>{const u=LKU||WAL.u||MEID,l=u&&LOOK[u],m=lkSelf();return l&&(l.a!=null||l.p)?l:(m.a!=null||m.p?Object.assign({},l||{},m):(l||m))};
window.avMe=(sz,n)=>avH(lkCur(),sz,n);
// ===== BÖLGE RENGİ & BAYRAK =====
const RCS={rc_mor:["#9b59d0",277],rc_turuncu:["#f08a1c",32],rc_turkuaz:["#12b5b0",178],rc_pembe:["#ff5fa2",331],rc_altin:["#e0b100",48],rc_gece:["#3b4252",null]};
const BAYI={bay_kartal:10,bay_aslan:6,bay_kurt:11,bay_kaplan:12,bay_boga:13,bay_ejder:14};
const CKH={b:215,r:5,g:125};
window.rcApply=()=>{if(typeof RC_SOON!="undefined"&&RC_SOON)return;const d=RCS[WAL.eq&&WAL.eq.rc];if(!d||typeof COL=="undefined")return;document.documentElement.style.setProperty("--rc",d[0]);COL[0]="--rc"};
window.rcFilter=()=>{if(typeof RC_SOON!="undefined"&&RC_SOON)return"";const d=RCS[WAL.eq&&WAL.eq.rc];if(!d)return"";if(d[1]==null)return"filter:grayscale(.9) brightness(.6);";return"filter:hue-rotate("+(((d[1]-(CKH[CK[0]]||215))%360+360)%360)+"deg);"};
// ===== ZAFER MÜZİĞİ (WebAudio ile üretilir, dış dosya yok) =====
function vicPlay(id){if(mute)return false;id=id||(WAL.eq&&WAL.eq.mu);if(!id||!/^mu_/.test(id))return false;let c;try{c=ac();c.state=="suspended"&&c.resume()}catch(e){return false}
 if(!["mu_mehter","mu_epik","mu_nese","mu_canlar"].includes(id))return false;
 const T=c.currentTime+.06,out=c.createGain(),comp=c.createDynamicsCompressor();out.gain.value=.55*Math.max(.25,typeof SV=="number"?SV:1);
 comp.threshold.value=-14;comp.knee.value=14;comp.ratio.value=5;comp.attack.value=.004;comp.release.value=.2;
 if(!c.__rb){const len=c.sampleRate*2.2|0,b=c.createBuffer(2,len,c.sampleRate);for(let ch=0;ch<2;ch++){const a=b.getChannelData(ch);for(let i=0;i<len;i++)a[i]=(Math.random()*2-1)*Math.pow(1-i/len,2.6)}c.__rb=b}
 const cvb=c.createConvolver();cvb.buffer=c.__rb;const wet=c.createGain();wet.gain.value=id=="mu_canlar"?.5:id=="mu_epik"?.42:.26;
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
 const pad=(f,t,d,v)=>{[-7,0,7].forEach(dt=>tone(f,t,d,{w:"triangle",v:(v||.06),a:Math.min(.7,d*.4),dt,f:1800,h:.6}))};
 const choir=(f,t,d,v)=>{[0,5,-5].forEach(dt=>{const os=c.createOscillator(),bq=c.createBiquadFilter(),bq2=c.createBiquadFilter(),g=c.createGain();os.type="sawtooth";os.frequency.value=f;os.detune.value=dt;bq.type="bandpass";bq.frequency.value=700;bq.Q.value=3;bq2.type="bandpass";bq2.frequency.value=1150;bq2.Q.value=4;env(g,t,Math.min(.8,d*.35),d,(v||.05)/3,.6);os.connect(bq);os.connect(bq2);bq.connect(g);bq2.connect(g);g.connect(out);os.start(T+t);os.stop(T+t+d+.05)})};
 const crash=(t,v)=>{noise(t,2.4,{v:v||.22,fq:3500,fq2:9000,a:.004,h:.02});noise(t,1.2,{v:(v||.22)*.6,fq:7000,a:.004})};
 const bell=(f,t,d,v)=>{[[1,1,1],[2.0,.55,.8],[2.76,.5,.7],[4.07,.3,.5],[5.4,.22,.4],[6.8,.12,.3]].forEach(([m,a,l])=>tone(f*m,t,d*l,{v:(v||.14)*a,a:.002}))};
 const mallet=(f,t,d,v)=>{tone(f,t,d,{w:"triangle",v:v||.2,a:.002});tone(f*4,t,d*.25,{v:(v||.2)*.35,a:.001});noise(t,.02,{v:(v||.2)*.25,fq:3000,ty:"bandpass",q:2})};
 const zurna=(f,t,d,v,orn)=>{v=v||.14;const os=c.createOscillator(),os2=c.createOscillator(),bq=c.createBiquadFilter(),bp=c.createBiquadFilter(),g=c.createGain(),l=c.createOscillator(),lg=c.createGain();os.type="sawtooth";os2.type="square";os.frequency.setValueAtTime(orn?f*1.059:f,T+t);if(orn)os.frequency.setValueAtTime(f,T+t+.05);os2.frequency.setValueAtTime(orn?f*1.059:f,T+t);if(orn)os2.frequency.setValueAtTime(f,T+t+.05);os2.detune.value=7;bq.type="lowpass";bq.frequency.value=3600;bp.type="peaking";bp.frequency.value=1500;bp.gain.value=9;bp.Q.value=1.4;l.frequency.value=5.6;lg.gain.setValueAtTime(0,T+t);lg.gain.linearRampToValueAtTime(f*.014,T+t+.3);l.connect(lg);lg.connect(os.frequency);lg.connect(os2.frequency);env(g,t,.018,d,v,.7);os.connect(bq);os2.connect(bq);bq.connect(bp);bp.connect(g);g.connect(out);os.start(T+t);os2.start(T+t);l.start(T+t);os.stop(T+t+d+.05);os2.stop(T+t+d+.05);l.stop(T+t+d+.05)};
 const davul=(t,v)=>kick(t,v||.6,120,48);
 const tek=(t,v)=>noise(t,.08,{v:v||.28,fq:2200,ty:"bandpass",q:1.2,a:.001});
 const zil=(t,v)=>{noise(t,.22,{v:v||.12,fq:7500,a:.001});noise(t,.12,{v:(v||.12)*.7,fq:11000,a:.001})};
 const F=s=>{const m=/^([A-G])([#b]?)(\d)$/.exec(s),b={C:0,D:2,E:4,F:5,G:7,A:9,B:11}[m[1]]+(m[2]=="#"?1:m[2]=="b"?-1:0);return 440*Math.pow(2,(b+12*(+m[3]+1)-69)/12)};
 const bass=(f,t,d,v)=>{tone(f,t,d,{w:"sawtooth",v:v||.13,f:420,a:.015,h:.5});tone(f/2,t,d,{v:(v||.13)*.9,a:.01})};
 if(id=="mu_epik"){const bt=.5,S=(a,fn)=>a.forEach(([n,b,d])=>fn(F(n),b*bt,d*bt));
  for(let i=0;i<14;i++)timp(98,i*.07,.1+i*.03);
  noise(0,1,{v:.14,fq:1500,fq2:8000,a:.9,h:.9});
  const mel=[["C5",2,.5],["E5",2.5,.5],["G5",3,1.5],["F5",4.5,.5],["E5",5,.5],["D5",5.5,.5],["E5",6,.5],["G5",6.5,.5],["C6",7,3.2]];
  S(mel,(f,t,d)=>{brass(f,t,d*.96,.2);brass(f/2,t,d*.96,.12)});
  [[2,2,["C4","E4","G4"]],[4,2,["F4","A4","C5"]],[6,1,["G4","B4","D5"]],[7,3.4,["C4","E4","G4","C5","E5"]]].forEach(([b,d,ns])=>ns.forEach(n=>{brass(F(n),b*bt,d*bt,.09);pad(F(n),b*bt,d*bt+.3,.04)}));
  [["C2",2,2],["F2",4,2],["G2",6,1],["C2",7,3.4]].forEach(([n,b,d])=>{bass(F(n),b*bt,d*bt,.17);timp(F(n)*1.5,b*bt,.7)});
  [2,3,4,5,6,6.5].forEach(b=>timp(98,b*bt,.4));
  choir(F("C4"),7*bt,1.8,.12);choir(F("G4"),7*bt,1.8,.1);choir(F("E5"),7*bt,1.8,.08);
  crash(7*bt,.34);kick(7*bt,.8,90,36);timp(65.4,7*bt,.9);timp(98,7.5*bt,.6);
  for(let i=0;i<6;i++)tone(F("C7")*(1+i*.12),7*bt+.05+i*.06,.4,{v:.04,a:.002})}
 else if(id=="mu_mehter"){const e=.2,S=(a,fn)=>a.forEach(([n,b,d])=>fn(F(n),b*e,d*e));
  tone(F("D2"),0,8.4,{w:"sawtooth",v:.07,f:420,a:.3});tone(F("D3"),0,8.4,{w:"sawtooth",v:.04,f:520,a:.3});
  for(let i=0;i<40;i++){const t=i*e;if(i%4==0)davul(t,.66);else if(i%4==2)davul(t,.4);if(i%2==1)tek(t,.26);else tek(t+e/2,.12);zil(t+e/2,i%2?.1:.06)}
  const mel=[["A4",0,2],["A4",2,1],["Bb4",3,1],["A4",4,2],["G4",6,2],["F#4",8,1],["G4",9,1],["A4",10,2],["D5",12,4],
   ["D5",16,2],["D5",18,1],["Eb5",19,1],["D5",20,2],["C5",22,2],["Bb4",24,1],["C5",25,1],["D5",26,2],["A4",28,2],["D5",30,2],["F#5",32,2],["A5",34,1],["G5",35,1],["F#5",36,1],["E5",37,1],["D5",38,2]];
  S(mel,(f,t,d)=>{zurna(f,t,d*.94,.15,0);brass(f/2,t,d*.9,.06)});
  S([["D5",40,0]],()=>{});
  [["D4","F#4","A4","D5"]].forEach(ns=>ns.forEach(n=>{brass(F(n),8,2.1,.1);brass(F(n),8,2.1,.0)}));
  crash(8,.36);davul(8,.9);davul(8+.16,.6);davul(8+.32,.7);zil(8,.2);
  ["D4","F#4","A4","D5","A5"].forEach(n=>{zurna(F(n),8,1.8,.12);brass(F(n),8,1.8,.1)});
  bass(F("D2"),8,1.8,.2);choir(F("D4"),8,1.8,.08);choir(F("A4"),8,1.8,.07)}
 else if(id=="mu_nese"){const e=.17,S=(a,fn)=>a.forEach(([n,b,d])=>fn(F(n),b*e,d*e));
  const mel=[["G4",0,1],["C5",1,1],["E5",2,1],["G5",3,2],["E5",5,1],["G5",6,1],["C6",7,3],["A5",11,1],["G5",12,1],["F5",13,1],["E5",14,1],["D5",15,1],["G5",16,1],["C6",17,2],["E6",19,1],["G6",20,1],["C7",21,6]];
  S(mel,(f,t,d)=>{mallet(f,t,Math.max(.3,d*.9),.2);tone(f,t,d*.9,{w:"triangle",v:.05,a:.01})});
  for(let i=0;i<14;i++){const b=i*2*e*1.0;if(b>21*e)break;kick(b,.4,130);noise(b+e,.08,{v:.2,fq:1800,ty:"bandpass",q:1})}
  [["C3",0,2],["G3",2,2],["C3",4,2],["G3",6,2],["F3",8,2],["G3",10,2],["C3",12,2],["G3",14,2],["F3",16,2],["G3",18,2],["C3",20,6]].forEach(([n,b,d])=>tone(F(n),b*e,d*e*.95,{w:"triangle",v:.2,a:.008,f:700}));
  const last=21*e;crash(last,.26);kick(last,.7,130);[["C5"],["E5"],["G5"],["C6"]].forEach(([n])=>pad(F(n),last,1.2,.07));
  for(let i=0;i<14;i++)tone(F("C7")*(1+i*.09),last+.02+i*.05,.3,{v:.05,a:.002});
  noise(last,.4,{v:.2,fq:2500,ty:"bandpass",q:.8,a:.002});noise(last+.2,.3,{v:.15,fq:2500,ty:"bandpass",q:.8})}
 else if(id=="mu_canlar"){const bt=.46;
  [["C5",0],["E5",1],["G5",2],["C6",3],["A5",4.5],["G5",5.5],["E5",6.5],["G5",7.5],["C6",8.5]].forEach(([n,b])=>{bell(F(n),b*bt,2.8,.15);bell(F(n)/2,b*bt,2.8,.07)});
  [["C",0,["C4","E4","G4"]],["F",4.5,["F4","A4","C5"]],["G",6.5,["G4","B4","D5"]],["C",8.5,["C4","E4","G4","C5"]]].forEach(([_,b,ns],i)=>ns.forEach(n=>{choir(F(n),b*bt,i==3?3.4:2,.08);pad(F(n),b*bt,i==3?3.6:2.2,.045)}));
  [0,2,4.5,6.5,8.5].forEach((b,i)=>bell(F(["C3","C3","F3","G3","C3"][i]),b*bt,4,.26));
  const L=8.5*bt;[["C6",0],["E6",.08],["G6",.16],["C7",.24]].forEach(([n,d])=>bell(F(n),L+d,2.4,.1));
  timp(65.4,L,.6);crash(L,.18);
  for(let i=0;i<10;i++)tone(F("C7")*(1+i*.08),L+.1+i*.07,.35,{v:.04,a:.002})}
 return true}
window.vicPlay=vicPlay;
// ===== FETİH EFEKTLERİ =====
const FXS={fx_alev:["","#ff7a1a"],fx_yildiz:["","#ffd54a"],fx_simsek:["","#7fd4ff"],fx_konfeti:["","#ffffff"],fx_altin:["","#ffd54a"],fx_kilic:["","#ffffff"],fx_buz:["","#bfe9ff"],fx_anka:["","#ff9a3a"]};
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
  ev.push({t:.35,fn:()=>{flashC="255,240,210";flashT=.14;flashS=T;ring(70,.5,"255,255,255",4,T);ring(115,.7,"255,190,110",2,T+.04);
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
  const ez=u=>1-Math.pow(1-u,3),cl=(a,b)=>Math.min(1,Math.max(0,(T-a)/(b-a))),io=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,im=(s,a)=>{g.globalAlpha=a;g.drawImage(s.c,-s.ox,-s.oy,s.w,s.h)};
  const pose=()=>{const op=ez(cl(.18,.72)),dn=io(cl(.86,1.2)),up=io(cl(1.24,1.75)),go=cl(1.45,2.5);return{op,rot:-52*(1-op)+34*dn-46*up,sx:.34+.66*op-.1*dn*(1-up),y:34-74*op+7*io(cl(.62,.86))-46*ez(cl(.9,1.5))-150*go*go,a:Math.min(1,cl(.12,.34))*(1-cl(1.95,2.3)),sc:.62*(.62+.38*op)*(1+.05*dn)}};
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
   else if(p.k=="sn"){g.globalCompositeOperation="source-over";g.globalAlpha=(1-f)*.9;g.fillStyle="#eaf8ff";g.beginPath();g.arc(0,0,p.s,0,TAU);g.fill()}
   else if(p.k=="c"||p.k=="r"){g.globalCompositeOperation="source-over";g.globalAlpha=f>.8?(1-f)*5:1;g.rotate(p.rot+p.vr*t);g.scale(1,Math.cos(t*9+p.ph));g.fillStyle=p.col;if(p.k=="c")g.fillRect(-p.s/2,-p.s*.3,p.s,p.s*.6);else{g.fillRect(-1.6,-p.s*1.6,3.2,p.s*3.2)}}
   g.restore()}
  g.restore();g.globalCompositeOperation="source-over";
  if(alive&&T<dur+.3)requestAnimationFrame(frame);else cv.remove()};
 /* confetti ve kıvılcım için hız sönümü ve yerçekimi: pozisyon analitik hesaplanır */
 P.forEach(p=>{if(p.k=="c"||p.k=="r"){p.gv=420;p.vx*=.55;p.vy*=.55}});
 if(id=="fx_simsek"){const f=document.createElement("div");f.className="cfxs";document.body.appendChild(f);window.setTimeout(()=>f.remove(),400)}
 requestAnimationFrame(t=>{last=t;frame(t)});window.setTimeout(()=>{try{cv.remove()}catch(e){__ce(e)}},3200)}
window.fxPlay=fxPlay;
function fxTake(k,po,pw){if(pw!="war"||po==null||po<0||typeof RG=="undefined"||!RG[k])return;const o=RG[k].o;if(o<0||o===po)return;let id=null;if(o===0)id=WAL&&WAL.eq&&WAL.eq.fx;else if(!M4&&!BOT[o]){const u=typeof seatUid=="function"?seatUid(o):null,l=u&&LOOK[u];id=l&&l.x;if(u&&!l)looksLoad([u])}if(!id||!FXS[id])return;const p=scr(k);fxPlay(id,p[0],p[1])}
{const _t=take;take=function(k){const po=RG[k]?RG[k].o:-1,pw=ph;const r=_t.apply(this,arguments);try{fxTake(k,po,pw)}catch(e){__ce(e)}return r}}
async function walEquip(slot,id){const sb=SBX();const v=/_(klasik|yok)$/.test(id)?"":id;if(sb&&sb.setEquipped)await sb.setEquipped(slot,v);WAL.eq=Object.assign({},WAL.eq);if(v)WAL.eq[slot]=v;else delete WAL.eq[slot];walSave()}

window.shopAsk=shopAsk;window.shopScreen=shopScreen;window.shopSess=async()=>{try{const B=SBX();return !!(B&&await B.session())}catch(e){return false}};window.toast=toast;window.SHOP=SHOP;
// profil ekranında sunucudan gelen bilgiler cihazda tutulur; ekran yüklenirken kaymasın
const pfGet=u=>{try{return JSON.parse(localStorage.getItem("fa_pf_"+u)||"null")||{}}catch(e){return{}}},pfSet=(u,o)=>{try{localStorage.setItem("fa_pf_"+u,JSON.stringify(Object.assign(pfGet(u),o)))}catch(e){__ce(e)}};
const pfLine=c=>tierName(c.tier)+" Lig · "+c.cups+" kupa"+(c.rank?" · Sıra #"+c.rank:"");
async function profileScreen(){
 const SB=SBX();if(!SB)return;let s=null;try{s=await SB.session()}catch(e){__ce(e)}if(!s)return api.login(0);
 let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
 const uid=s.user.id,pc=pfGet(uid);
 const b=shell("Profil","",`<div class="wt"><b>Profil</b><small>${esc(SB.gHas&&SB.gHas(s.user)?(SB.gEmail(s.user)||s.user.email||""):SB.isGuestEmail&&SB.isGuestEmail(s.user.email)?"Misafir hesabı":(s.user.email||""))}</small></div><div class="pcard"><button class="pfe" id="pfe" title="Profil resmini değiştir">${avH(LOOK[s.user.id]||lkSelf(),84,nk)}<i>✎</i></button><div class="pin"><b>${esc(nk)}</b><small class="ppid${pc.p?"":" bos"}" id="ppid">ID: <b>#${esc(pc.p||"0000000")}</b></small>${window.xpHTML?xpHTML():""}${unL(uid)||(()=>{const o=stLoad();let b=null;for(const c in CTI){const l=mLv((o.c[c]||[0,0])[1]).l;if(l>=5&&(!b||l>b[1]))b=[c,l]}return b?`<small class="pun">${mUn(b[0],b[1])}</small>`:""})()}<small id="pcs">${esc(pc.l||"Kupa bilgisi yükleniyor…")}</small></div><span id="pem">${pc.t?badgeSvg(pc.t,40):""}</span><button class="pfg" id="pfg" title="Hesap Ayarları"><svg width="22" height="22" style="width:20px!important;height:20px!important" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58a.49.49 0 0 0 .12-.61l-1.92-3.32a.49.49 0 0 0-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54a.48.48 0 0 0-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.09.63-.09.94s.02.64.07.94l-2.03 1.58a.49.49 0 0 0-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z"/></svg></button></div><div class="pgd">${btn("🏆","Kariyerim","Lig, rozet ve sezon")}${btn("📊","Sıralama","Arkadaşların ve genel")}${btn("📈","İstatistiklerim","Maç ve soru sayıların")}${btn('<svg width="22" height="22" viewBox="0 0 24 24"><path fill="#f5c542" d="m12 2 3 6.5 7 .9-5.2 4.8 1.4 7-6.2-3.5L5.8 21.2l1.4-7L2 9.4l7-.9z"/></svg>',"Ustalık","Kategori seviyelerin")}</div>${btn("‹","Geri")}`);
 b.parentNode.classList.add("wd");
 const pidSet=p=>{const e=$("ppid");if(!e||!p)return;e.classList.remove("bos");e.innerHTML="ID: <b>#"+esc(p)+"</b>";e.onclick=()=>{sfx("tikla");try{navigator.clipboard.writeText("#"+p).then(()=>toast("ID kopyalandı"),()=>toast("ID: #"+p))}catch(x){toast("ID: #"+p)}}};
 const bdg=k=>{const v=document.querySelector("#menu .pgd .mi");if(!v)return;let i=v.querySelector(".bdg");if(!k){if(i)i.remove();return}if(!i){i=document.createElement("i");i.className="bdg";v.appendChild(i)}i.textContent=k};
 pidSet(pc.p);
 SB.myPid().then(p=>{if(!p)return;pfSet(uid,{p});pidSet(p)});
 wire(b,[()=>vitrinScreen(null,"pf"),()=>rankScreen("f","pf"),()=>statsScreen(),()=>mastScreen(),()=>back()]);
 bdg(pc.k);
 {const e=$("pfg");if(e)e.onclick=()=>{sfx("tikla");api.account()}}
 {const pe=$("pfe");if(pe)pe.onclick=()=>{sfx("tikla");avatarScreen()};looksLoad([s.user.id]).then(()=>{const e=$("pfe");if(!e)return;const l=LOOK[s.user.id];const c=l&&(l.a!=null||l.p)?l:lkSelf();const n=e.querySelector(".pfa");if(n)n.outerHTML=avH(c,64,nk)})}
 try{const c=await SB.myStats();kCache(c);const l=pfLine(c);pfSet(uid,{l,t:c.tier});const e=$("pcs"),m=$("pem");if(!e||!e.isConnected)return;setTxt(e,l);if(m)m.innerHTML=badgeSvg(c.tier,40);const rw=SB.badgeRewards?await SB.badgeRewards():null;if(!rw||!rw.prizes)return;const k=(c.badges||[]).filter(x=>rw.prizes[x.code]&&!(rw.claimed||[]).includes(x.code+":"+(x.season||0))).length;pfSet(uid,{k});if(e.isConnected)bdg(k)}catch(e2){const e=$("pcs");if(e&&!pc.l)e.textContent="Kupa bilgisi alınamadı"}}
async function kupaOvertake(){const sb=SBX();if(!sb||!sb.friendBoard)return;let s=null;try{s=await sb.session()}catch(e){__ce(e)}if(!s)return;let D;try{D=await sb.friendBoard()}catch(e){return}
 const rows=D.rows||[],i=rows.findIndex(x=>x.id===s.user.id);if(i<0)return;const above=rows.slice(0,i).map(x=>x.id),key="fa_kb_"+s.user.id;let old=null;try{old=JSON.parse(localStorage.getItem(key)||"null")}catch(e){__ce(e)}
 try{localStorage.setItem(key,JSON.stringify({a:above,s:D.season}))}catch(e){__ce(e)}if(!old||old.s!==D.season)return;
 const ps=rows.slice(0,i).filter(x=>!old.a.includes(x.id)&&x.games>0);if(ps.length)toast(ps[0].nick+(ps.length>1?" ve "+(ps.length-1)+" kişi daha":"")+" seni sıralamada geçti")}
const api={
 open,join:joinRoom,snap,bn,ev,closeKb,sqx:[],profile:profileScreen,kFx,season:kupaSeason,vitrin(){vitrinScreen(null,null)},rankOpen(){rankScreen("f",null)},
 friends(){friendsScreen(null)},async addFriend(){if(!(await frAuth()))return;addFriendScreen("",false,0)},frBadge,
 needGame(){return needLogin(3)},
 login(m){supaLogin(m).then(async ok=>{if(!ok)return;try{const us=await window.FA_SRV.use("user"),v=await us.me();localStorage.setItem("fa_adm",v&&v.isOwner?"1":"");localStorage.setItem("fa_bkok",v&&v.isOwner?"1":"")}catch(e){__ce(e)}showMenu()})},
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
  add(btn("✎","Kullanıcı Adını Değiştir",esc(nk)),()=>{if(gu){$("er").textContent="Misafir hesabında kullanıcı adı değiştirilemez. Google'a bağlarsan değiştirebilirsin.";return}api.changeNick(s.user.id,nk)});
  if(!G&&!gu)add(btn("🔑","Şifre Değiştir","Mevcut şifrenle yenisini belirle"),()=>api.changePw(em));
  if(!G&&gOn())add(btn(GLOGO,"Google Hesabına Bağla","100 altın kazan"),async()=>{await gLinkVol();api.account()});
  add(btn("🚪","Çıkış Yap"),()=>gu&&gOn()&&!SB.guestOwn(s.user)?gOutWarn():api.logout());
  add(btn("🗑","Hesabı Sil","Kalıcı olarak silinir"),()=>api.delAcc(em,"",G,gu&&SB.guestOwn(s.user)));
  add(btn("‹","Geri"),()=>profileScreen());
  const b=shell("Hesabım",esc(nk),`<div class="sr" style="text-align:center">${G?"Google hesabı · "+esc(SB.gEmail(s.user)||em):gu?"Misafir hesabı · bu cihaza bağlı":esc(em)}</div><div class="err" id="er"></div>${B.join("")}`);
  wire(b,F)},
 delAcc(em,msg,G,gst){const SB=window.FA_SRV.__supa;
  if(G||gst){const nat=!gst&&!!(SB.gNat&&SB.gNat());let nk="";try{nk=localStorage.getItem("fa_nick")||""}catch(e){__ce(e)}
   const b=shell("Hesabı Sil",esc(nk),`<div class="sr" style="text-align:center">Hesabın ve takma adın kalıcı olarak silinir. Bu işlem geri alınamaz. ${nat?"Onaylamak için hesabına bağlı Google hesabını seç.":"Onaylamak için kullanıcı adını yaz."}</div>${nat?"":'<input class="in" id="dp" data-na="1" maxlength="14" placeholder="Kullanıcı adı">'}<div class="err" id="er">${esc(msg||"")}</div>${btn("🗑",nat?"Google ile Onayla ve Sil":"Hesabımı Kalıcı Olarak Sil","","main")}${btn("‹","Vazgeç")}`);
   wire(b,[async()=>{const er=$("er");
    if(nat){er.textContent="Google açılıyor…";try{if(!(await SB.googleCheck())){er.textContent="";return}}catch(e){return er.textContent=String(e&&e.message||e)}}
    else if($("dp").value.trim().toLocaleLowerCase("tr")!==nk.toLocaleLowerCase("tr")||!nk)return er.textContent="Kullanıcı adı aynı değil.";
    if(!(await sonOnay())){er.textContent="";return}er.textContent="Siliniyor…";try{await SB.deleteAccount();ME.id=null;ME.admin=false;showMenu()}catch(e){er.textContent=String(e&&e.message||e)}},()=>api.account()]);return}
  const b=shell("Hesabı Sil",esc(SB.isGuestEmail&&SB.isGuestEmail(em)?"Misafir hesabı":em),`<div class="sr" style="text-align:center">Hesabın ve takma adın kalıcı olarak silinir. Bu işlem geri alınamaz. Onaylamak için şifreni yaz.</div><input class="in" id="dp" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Şifre"><div class="err" id="er">${esc(msg||"")}</div>${btn("🗑","Hesabımı Kalıcı Olarak Sil","","main")}${btn("‹","Vazgeç")}`);
  wire(b,[async()=>{const o=$("dp").value,er=$("er");if(!o)return er.textContent="Şifreni yaz.";er.textContent="Kontrol ediliyor…";
   try{await SB.signIn(em,o)}catch(e){return er.textContent="Şifre yanlış."}
   if(!(await sonOnay())){er.textContent="";return}
   try{await SB.deleteAccount();ME.id=null;ME.admin=false;showMenu()}catch(e){er.textContent=String(e&&e.message||e)}},()=>api.account()])},
 changeNick(uid,nk,msg){
  const b=shell("Kullanıcı Adını Değiştir","Diğer oyuncular seni bu adla görür",`<input class="in" id="nk" data-na="1" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)" value="${esc(nk||"")}"><div class="err" id="er">${esc(msg||"")}</div>${btn("✔","Kaydet","","main")}${btn("‹","Geri")}`);
  wire(b,[async()=>{const v=$("nk").value.trim(),er=$("er");if(nkMsg(v))return er.textContent=nkMsg(v);if(window.nkBad(v))return er.textContent="Bu kullanıcı adı kullanılamaz.";er.textContent="Kaydediliyor…";
   try{const D=await window.FA_SRV.use("db");await D.doc("players/"+uid).set({nick:v,ts:Date.now()});try{localStorage.setItem("fa_nick",v)}catch(e){__ce(e)}try{ME.nick=v}catch(e){__ce(e)}try{acctDraw()}catch(e){__ce(e)}api.account()}catch(e){er.textContent="Kaydedilemedi: "+(e&&e.message||e)}},()=>api.account()])},
 changePw(em,msg,ok){const SB=window.FA_SRV.__supa;const gst=!!(SB.isGuestEmail&&SB.isGuestEmail(em));
  const b=shell("Şifre Değiştir",gst?"Misafir hesabı":esc(em),`<input class="in" id="op" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Mevcut şifre"><input class="in" id="np1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Yeni şifre (en az 6 karakter)"><input class="in" id="np2" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Yeni şifre (tekrar)">${gst?'<div class="pvn">Misafir hesabında e-posta olmadığı için şifre sıfırlanamaz. Şifreni değiştirmek için mevcut şifreni bilmen gerekir.</div>':""}<div class="err" id="er" ${ok?'style="color:#7be495"':""}>${esc(msg||"")}</div>${btn("✔","Şifreyi Değiştir","","main")}${gst?"":btn("✉","Şifremi Unuttum","E-postana kod gönderilir")}${btn("‹","Geri")}`);
  wire(b,[async()=>{const o=$("op").value,a=$("np1").value,c=$("np2").value,er=$("er");er.style.color="";if(!o)return er.textContent="Mevcut şifreni yaz.";if(a.length<6)return er.textContent="Yeni şifre en az 6 karakter olmalı.";if(a!==c)return er.textContent="Yeni şifreler aynı değil.";if(a===o)return er.textContent="Yeni şifre eskisinden farklı olmalı.";er.textContent="Kontrol ediliyor…";
   try{await SB.signIn(em,o)}catch(e){return er.textContent="Mevcut şifre yanlış."}
   try{await SB.setPassword(a);api.account()}catch(e){er.textContent=String(e&&e.message||e)}},...(gst?[]:[()=>forgot(em)]),()=>api.account()])},
 async logout(){LKU=null;invStop();FR={list:[],t:0};WAL={g:null,own:[],eq:{},u:null,t:0};try{localStorage.removeItem("fa_wal")}catch(e){__ce(e)}try{await window.FA_SRV.__supa.signOut()}catch(e){__ce(e)}ME.id=null;ME.admin=false;try{localStorage.setItem("fa_adm","");localStorage.removeItem("fa_sess");localStorage.removeItem("fa_nick")}catch(e){__ce(e)}showMenu()},
 sqb(p,t,q,vs){if(!OL.on||OL.g||!H||!H.started)return null;const ex=[p].concat(api.sqx||[]);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&rseen(s,q[0]));
  api.sqE=ex;api.sqL={t,p,vs};if(!ex.includes(0))specQ(t,q,p,vs);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&send(s,{t:"sq",a:[t,q,pm(p,s),vsMap(vs,s)]}));
  return (ok,c,pp,op)=>{const pk=c!=null?[[pp,c]]:[];if(op&&op.pk!=null)pk.push([op.c,op.pk]);if(!ex.includes(0))specE(q[1],pk);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&send(s,{t:"sqe",a:[q[1],pk.map(x=>[pm(x[0],s),x[1]])]}))}},
 sets(){return RS().map(s=>OL.rem[s]&&OL.rem[s].sn).filter(Boolean)},
 report(i,t,n){report(i,t,n)},
 admin(){GOADM=true;open()},bindKb(r){bindKb(r)},sess:sessGet,resume(){const r=sessGet();if(!r)return;RES=r;open()},
 names(pm_){RS().forEach(k=>{const r=OL.rem[k];if(r){NM[k]=r.nick;BOT[k]=false}})},
 m4names(){const f=rnd(["Deniz","Ece","Arda","Kaan","Selin","Mert","Defne","Yağız"].slice()),P=["Sen"];for(let i=1;i<4;i++){const r=OL.rem[i];P[i]=r?r.nick:"Bot "+f[i];B4[i]=!r}M4P=P;M4N=[P[0]+" & "+P[2],P[1]+" & "+P[3]]},
 init(pm_){H&&(H.pm=pm_);if(!OL.g){OL.mid=newMid();mjoin(OL.mid,M4ON?seatU4():seatU(0))}if(M4ON)return RS().forEach(k=>OL.rem[k]&&send(k,OLH.m4init(k,pm_)));const nm=NM.slice();nm[0]=ME.nick;RS().forEach(k=>OL.rem[k]&&send(k,{t:"init",a:[{pm:pm_,nm,bot:BOT.slice(),ord:ord.map(x=>pm(x,k)),u:seatU(k),mid:OL.mid}]}));dirty=true;flush()},
 m4ref(){M4N=[M4P[0]+" & "+M4P[2],M4P[1]+" & "+M4P[3]]},
 m4bot(s,nick){const f=["Deniz","Ece","Arda","Kaan","Selin","Mert","Defne","Yağız"];B4[s]=true;const i0=(s*3+(nick||"").length)%f.length;let j=0;while(j<f.length-1&&M4P.some((x,k)=>k!=s&&x==="Bot "+f[(i0+j)%f.length]))j++;M4P[s]="Bot "+f[(i0+j)%f.length];OLH.m4ref()},
 m4nm(k){const P=FNM(M4P,B4);P[0]=ME.nick||"Oyuncu";const r4=a=>[0,1,2,3].map(i=>a[(i+k)%4]);return{t:"nm4",a:[r4(P),r4(B4),r4(seatU4())]}},
 m4init(k,pm_){const P=FNM(M4P,B4);P[0]=ME.nick||"Oyuncu";const r4=a=>[0,1,2,3].map(i=>a[(i+k)%4]);return{t:"init",a:[{m4:1,G:k,pm:[pm_[k&1],pm_[(k&1)^1]],P:r4(P),B:r4(B4),ord:[0,1,2,3].map(i=>pm(ord[(i+k)%4],k)),u:r4(seatU4()),mid:OL.mid}]}},
 sel(p,list,mode){const sd=M4?oi:p,T=15000,br=mode=="atk"&&JK[p]&&JK[p][17]?brList(p):[];selTimer(T,M4?M4P[sd]:NM[p],p);specHl(list,p,mode);OLH.selw(p,T,list,mode);
  ask(sd,{k:"sel",list,mode,T,br},T+2500,v=>{if(typeof v=="number"&&(list.includes(v)||br.includes(v))){if(!list.includes(v))BRG[p]=1;act(p,v)}else{clr();busy=true;sfx("sure_doldu");timeUp();gt(selSkip,1600)}})},
 mc(p,t,q,cb,opp,onpk,dfr,vs){rseen(p,q[0]);const own=!BNON;if(own)bn([p],"\u0001"+p+"\u0001 soruyu yanıtlıyor");
  const id=AID+1;ask(p,{k:"mc",tt:t,q,dfr:dfr?1:0,jk:JK[p].slice(),df:t.includes("🛡")?1:0,vs:vsMap(vs,p),opp:opp?{c:pm(opp.c,p),ok:opp.ok,pk:opp.pk}:null},26000,v=>{if(own)bn(null);cb(v===true)});if(PEND[id])PEND[id].onpk=onpk},
 sab(s){send(s,{t:"sab"})},mjSend(k,v,x){if(room)room.emit("m",{t:"mj",k,v:v?1:0,x:x==null?null:x,s:++seq}).catch(()=>{})},jlSend(jl){if(room)room.emit("m",{t:"jl",jl,s:++seq}).catch(()=>{})},jsOpen(T){RS().forEach(x=>OL.rem[x]&&send(x,{t:"jsel",a:[T]}))},jsRd(rd){RS().forEach(x=>{if(!OL.rem[x])return;const a=[0,0,0];[0,1,2].forEach(p=>a[pm(p,x)]=rd[p]);send(x,{t:"jrd",a:[a]})})},jsGo(){RS().forEach(x=>OL.rem[x]&&send(x,{t:"jgo"}))},cjSend(v){if(room)room.emit("m",{t:"cj",v:v?1:0,s:++seq}).catch(()=>{})},chatSend(k,i){if(!room||!/^[peqf]$/.test(k))return;if(H&&!OL.g){RS().forEach(x=>{if(OL.rem[x])send(x,{t:"chat",a:[pm(0,x),k,i|0]})})}else room.emit("m",{t:"chat",k,i:i|0,s:++seq}).catch(()=>{})},
 catAsk(p,cb){ask(p,{k:"cat"},13000,v=>cb(typeof v=="string"&&CE[v]?v:null))},
 selw(p,T,l,m){OLH.selwEnd();const sd=M4ON?oi:p,sl=RS().filter(x=>x!=sd&&OL.rem[x]);sl.forEach(x=>send(x,{t:"selw",a:[pm(p,x),T,l||null,m||"",pq(sd,x)]}));SWS=sl},
 spl(p,l,m){const sd=M4ON?oi:p;RS().forEach(x=>{if(x!=sd&&OL.rem[x])send(x,{t:"spl",a:[pm(p,x),l,m]})})},
 selwEnd(){const sl=SWS;SWS=[];sl.forEach(x=>OL.rem[x]&&send(x,{t:"selw",a:[null]}))},
 sqn(L,t){(M4ON?[0,1,2,3]:[0,1,2]).forEach(x=>{if(L.includes(x))return;if(x==0)specN(t,L);else if(OL.rem[x])send(x,{t:"sqn",a:[t,L.map(y=>pq(y,x))]})})},
 exq(o){RS().forEach(G=>{if(OL.rem[G]){const m={};Object.keys(o).forEach(p=>m[pm(+p,G)]=o[p]);send(G,{t:"exq",a:[m]})}})},
 rank(a,rows){RS().forEach(G=>{if(OL.rem[G])send(G,{t:"rank",a:[a,rows.map(r=>[pq(r[0],G),r[1],r[2],r[3]])]})})},
 psBegin(l){PSS=l.map(w=>[w,false]);psSend()},
 ps(w){if(!PSS)return;const e=PSS.find(x=>x[0]==w);if(e&&!e[1]){e[1]=true;psSend()}OLH.spyChk()},qswap(p){const D=DFR;if(!D||!D.ps.includes(p))return;const q=D.q,nq=d1(Q,asked,CATM.get(q[0]))||d1(Q,asked),hu=x=>x==0||isRem(x),pk={};D.q=nq;D.ps.forEach(x=>{if(!hu(x)){const o=D.pk[x];pk[x]=o===q[1]?nq[1]:rnd(nq.slice(2))[0]}});D.pk=pk;clearTimeout(D.tm);D.t0=performance.now();D.T=22000;D.tm=window.setTimeout(dreveal,22000);SPYW=null;PSS=D.ps.map(w=>[w,false]);psSend();Object.keys(PEND).forEach(id=>{const pe=PEND[id];if(pe&&pe.to&&D.ps.includes(pe.slot)){clearTimeout(pe.tm);pe.T=performance.now()-pe.t0+26000;pe.tm=window.setTimeout(pe.to,26000)}});D.ps.forEach(x=>{if(!hu(x))gt(()=>OLH.ps(x),botTime()+600)});D.ps.forEach(x=>{if(x==0)window.QSWAP&&QSWAP(nq);else if(OL.rem[x])send(x,{t:"qsw",a:[nq]})});const L=api.sqL;if(L){const ii=L.t.indexOf('<span class="qq">'),nt=(ii<0?"":L.t.slice(0,ii))+'<span class="qq">'+nq[0]+'</span>';api.sqL.t=nt;[0,1,2].forEach(s=>{if(D.ps.includes(s))return;if(s==0)specQ(nt,nq,L.p,L.vs);else if(OL.rem[s])send(s,{t:"sq",a:[nt,nq,pm(L.p,s),vsMap(L.vs,s)]})})}},spyArm(p){if(!DFR||!DFR.ps.includes(p))return;SPYW={p,sn:new Set()};OLH.spyChk()},spyChk(){const W=SPYW;if(!W||!DFR||!PSS){return}PSS.filter(x=>x[1]&&x[0]!==W.p&&DFR.pk[x[0]]!=null&&!W.sn.has(x[0])).forEach(e=>{W.sn.add(e[0]);const w=e[0],pk=DFR.pk[w];if(W.p===0)window.SPYF&&SPYF(w,pk);else if(OL.rem[W.p])send(W.p,{t:"spy",a:[pm(w,W.p),pk]})});if(W.sn.size>=DFR.ps.filter(x=>x!==W.p).length)SPYW=null},
 psEnd(){if(PSS){PSS=null;psSend()}},
 dfrBegin(L,q,pre){SPYW=null;if(DFR)clearTimeout(DFR.tm);DFR={ps:L,q,pk:Object.assign({},pre||{}),t0:performance.now(),T:22000,tm:window.setTimeout(dreveal,22000)};OLH.psBegin(L)},
 dpick(p,c){if(!DFR)return;DFR.pk[p]=c===undefined?null:c;OLH.ps(p);if(DFR.ps.every(x=>DFR.pk[x]!==undefined))dreveal()},
 elim(d){send(d,{t:"elim"})},
 jk(s,k,id,x){jkUse(s,k,id,x)},
 sjk(k,x){const ex=api.sqE;if(!ex)return;if(!ex.includes(0))specJ(k,x);RS().forEach(s=>OL.rem[s]&&!ex.includes(s)&&send(s,{t:"sj",a:[k,x||null]}))},
 jkx(p,id){const pe=PEND[id];if(pe&&pe.to){const el=performance.now()-pe.t0;pe.T+=10000;clearTimeout(pe.tm);pe.tm=window.setTimeout(pe.to,Math.max(100,pe.T-el))}
  if(DFR){const el=performance.now()-DFR.t0;DFR.T+=10000;clearTimeout(DFR.tm);DFR.tm=window.setTimeout(dreveal,Math.max(100,DFR.T-el))}
  const ex=[p].concat(api.sqx||[]);[0,1,2].forEach(s=>{if(ex.includes(s))return;if(s==0)specExt();else if(OL.rem[s])send(s,{t:"sx"})})},
 duel(vw){RS().forEach(G=>{if(!OL.rem[G])return;const[v,ms,a,g,tb,bot,hw,L]=vw(M4ON?G&1:G);send(G,{t:"duel",a:[v,ms,a,g,tb,pm(bot,G),hw,pm(L,G)]})})},
 cursel(){return CURSEL||[]},
 pick(k){const br=JMODE=="bridge"&&GBR.includes(k)&&!(CURSEL&&CURSEL.includes(k));if(!CURSEL||(!CURSEL.includes(k)&&!br))return;if(br)GMJ[17]=0;CURSEL=null;busy=true;stopSel();clr();ans(SELID,k)},
 leave
};
api.num=(p,t,cb,a)=>{rseen(p,t);const gid=GID;const id=++AID,r=OL.rem[p];if(!r)return window.setTimeout(()=>gid===GID&&cb(null,20000),0);flush();const pe=PEND[id]={slot:p,gid,cb:(v,ms)=>cb(v==null||!isFinite(+v)?null:+v,ms==null?20000:ms)};pe.t0=performance.now();pe.T=24000;pe.to=()=>{if(PEND[id]){delete PEND[id];if(gid===GID)cb(null,20000)}};pe.tm=window.setTimeout(pe.to,24000);send(p,{t:"ask",id,k:"num",tt:t,a,jk:JK[p].slice()})};
// ---------- guest ----------
function joinScreen(...a){gstChk("Odaya katılmak için Google hesabı gerekir.").then(b=>{if(!b)joinScreen0(...a)})}
function joinScreen0(msg){
 const b=rshell("Odaya Katıl","Arkadaşının paylaştığı kodu gir",`<div class="rl2">Oda Kodu</div><label class="rcd"><input class="in" id="cd" data-nc="1" maxlength="5" autocapitalize="characters" autocomplete="off" aria-label="Oda kodu">${"<i></i>".repeat(5)}</label><div class="rl2">Oda Şifresi<em>Varsa</em></div><div class="rrow"><label class="rin">${RLK}<input class="in" id="pw" maxlength="12" placeholder="Şifre (varsa)"></label>${btn("➜","Katıl","","main")}</div><div class="err" id="er">${esc(msg||"")}</div>${btn("‹","Geri")}`);
 {const cd=$("cd"),cs=[...b.querySelectorAll(".rcd i")],up=()=>{const v=cd.value.replace(/[^a-z0-9]/gi,"").slice(0,5);if(v!==cd.value)cd.value=v;const f=document.activeElement===cd;cs.forEach((c,i)=>{c.textContent=(v[i]||"").toUpperCase();c.classList.toggle("f",!!v[i]);c.classList.toggle("rc",f&&i==Math.min(v.length,4))})};["input","focus","blur"].forEach(e=>cd.addEventListener(e,up));up()}
 wire(b,[()=>{const c=$("cd").value.trim().toLowerCase();if(!/^[a-z0-9]{5}$/.test(c))return $("er").textContent="5 karakterlik kodu yaz.";joinRoom(c,$("pw").value.trim())},home])}
async function joinRoom(code,pw,rs){GV={df:1,bj:0};if(!rs)sessSet(null);SESS={c:code,pw:pw||"",t:Date.now()};if(!window.__sk)window.__sk=setInterval(()=>{if(OL.on&&SESS&&sessGet())sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()})},20000);
 rshell("Bağlanıyor","Oda "+esc(code.toUpperCase()),`<div class="rwt"><i class="rsp"></i><span>Odaya bağlanılıyor…</span></div>`);
 try{room=await API.room.join("fa-"+code)}catch(e){return joinScreen("Odaya bağlanılamadı.")}
 OL.on=true;OL.g=true;OL.G=0;hostPeer=null;myPeer=null;let tries=0;
 subs=[room.on("m",guestMsg),room.onPeers(ch=>{if(hostPeer&&ch.left.some(p=>p.peer===hostPeer))hostGone()})];
 const hi=()=>{if(hostPeer)return;if(++tries>7){clearInterval(hello);if(rs)sessSet(null);dropRoom();if(QJ){QJ=false;if(ME.id)return quickMatch(QM4)}return joinScreen(rs?"Oda bulunamadı. Ev sahibi oyundan çıkmış olabilir.":"Oda bulunamadı veya ev sahibi yanıt vermedi.")}room.emit("m",{t:"hello",pw,sn:seenEnc(),v:VER,s:++seq}).catch(()=>{})};
 clearInterval(hello);hello=setInterval(hi,1500);hi()}
const mine=()=>myPeer||((room&&room.peers&&room.peers().find(p=>p.isMe&&p.sameTab))||{}).peer;
function dropRoom(){OL.auto=false;OL.st=false;clearInterval(hello);clearInterval(resync);subs.forEach(u=>{try{u()}catch(e){__ce(e)}});subs=[];if(room){try{room.leave()}catch(e){__ce(e)}}room=null;M4ON=false;OL.on=false;OL.g=false;OL.G=0;OL.rem=[null,null,null];H=null;hostPeer=null;myPeer=null;CURSEL=null;lastJ="";showBn(null)}
function leave(){if(room){try{room.emit("m",OL.g?{t:"bye",s:++seq}:{t:"hbye",s:++seq}).catch(()=>{})}catch(e){__ce(e)}}Object.keys(PEND).forEach(id=>{clearTimeout(PEND[id].tm);delete PEND[id]});window.setTimeout(dropRoom,150);OL.on=false;OL.g=false;if(window.__DF0!=null){DF=window.__DF0;window.__DF0=null}if(window.__BJ0!=null){BJ=window.__BJ0;window.__BJ0=null}}
function seatU4(){const U=[ME.id,null,null,null];if(H){RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by&&!B4[s])U[s]=sl.by});Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&g.s>=1&&g.s<=3&&!U[g.s])U[g.s]=u})}return U}
function seatU(G){const U=[ME.id,null,null];if(H){RS().forEach(s=>{const sl=H.slots[s];if(sl&&sl.by&&!BOT[s])U[s]=sl.by});Object.keys(H.gone||{}).forEach(u=>{const g=H.gone[u];if(g&&(g.s==1||g.s==2))U[g.s]=u})}return[0,1,2].map(i=>U[(i+G)%3])}
function seatUid(k){if(k==0)return ME.id||(WAL&&WAL.u)||null;if(M4?B4[k]:BOT[k])return null;if(H&&H.slots&&H.slots[k]&&H.slots[k].by)return H.slots[k].by;return GU[k]||null}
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
  L.innerHTML=BLK.length?'<div style="max-height:46vh;overflow:auto;margin:8px 0;text-align:left">'+BLK.map(x=>'<div class="blr" data-i="'+xe(x.id)+'" style="display:flex;align-items:center;gap:8px;padding:7px 0;border-bottom:1px solid rgba(255,255,255,.1)"><span style="flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">'+xe(x.n||"Oyuncu")+'</span><button class="bl_u" style="padding:6px 10px;border-radius:8px;border:1px solid rgba(255,255,255,.25);background:transparent;color:inherit;font:inherit;font-size:13px;flex:none">Engeli kaldır</button></div>').join("")+'</div>':'<p style="margin:10px 0;font-size:14px">Engellediğin oyuncu yok.</p>';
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
async function miniProf(uid,nick){if(document.querySelector(".cfm.mpf"))return;const e=document.createElement("div");e.className="cfm mpf";e.innerHTML=`<div class="cfb mpb"><div class="mpa">${avL(uid,LOOK[uid]||null,76,nick)}</div><b>${esc(nick)}</b><div class="mpu"></div><p class="mpl">Yükleniyor…</p><div class="tbn"><button class="sk mpc">Kapat</button></div></div>`;document.body.appendChild(e);const close=()=>{try{e.remove()}catch(x){__ce(x)}};e.querySelector(".mpc").onclick=()=>{sfx("tikla");close()};e.onclick=ev=>{if(ev.target===e)close()};
 try{await looksLoad([uid]);const c=await SBX().playerCard(uid);if(!e.isConnected)return;const nk=c.nick||nick;e.querySelector(".mpa").innerHTML=avL(uid,LOOK[uid]||null,76,nk);e.querySelector(".mpu").innerHTML=unL(uid);const wr=c.games?Math.round(c.wins/c.games*100):0;e.querySelector(".mpl").innerHTML=`${esc(tierName(c.tier))} · ${c.cups} kupa<br>${c.games} oyun · %${wr} galibiyet`;
  const me=uid===ME.id||uid===(WAL&&WAL.u);frLoad();const known=FR.list.some(f=>f.id===uid);
  if(!me&&!/\(Bot\)$/.test(nk)){const t=e.querySelector(".tbn"),rb=document.createElement("button");rb.className="sk";rb.textContent="Bildir / Engelle";rb.onclick=()=>{sfx("tikla");close();pMod(uid,nk)};t.insertBefore(rb,t.firstChild)}
  if(!me&&!known&&!blkHas(uid)&&!/\(Bot\)$/.test(nk)){const t=e.querySelector(".tbn"),ad=document.createElement("button");ad.className="sk mpa2";ad.textContent="Arkadaş ekle";ad.onclick=async()=>{ad.disabled=true;try{const r=await SBX().friendAdd(nk);FR.t=0;await frLoad(true);NTF({ic:"ok",t:r=="accepted"?nk+" ile arkadaş oldunuz":"Arkadaşlık isteği gönderildi",s:r=="accepted"?"":nk+" kabul edince listene eklenecek",snd:"ok"});if(r!="accepted")frNotifyPeer(nk);ad.textContent=r=="accepted"?"Arkadaşsınız":"İstek gönderildi"}catch(er){toast(String(er&&er.message||er));ad.disabled=false}};t.insertBefore(ad,t.firstChild)}
 }catch(er){const l=e.querySelector(".mpl");if(l)l.textContent="Profil bilgisi alınamadı."}}
const scUn=(c,id)=>{const v=UNV[id]?id:"";if((c.dataset.un||"")===v)return;c.dataset.un=v;let e=c.querySelector(".scu");if(!v){if(e)e.remove();return}if(!e){e=document.createElement("em");e.className="scu";c.appendChild(e)}e.innerHTML=unT(v)};
function barAv(){try{const bar=$("bar");if(!bar)return;M4&&m4Ord();[...bar.children].forEach(c=>{const k=+c.dataset.k;if(isNaN(k))return;const i=c.querySelector("i");if(!i)return;
  if(M4){const us=c.querySelectorAll("i.tm2 u");[k,k+2].forEach((sk,j)=>{const m=us[j];if(!m)return;
   if(B4[sk]){if(m.dataset.av){delete m.dataset.av;m.classList.remove("avi");m.textContent="🤖";m.onclick=null}return}
   const uid=seatUid(sk),lk=sk==0?lkCur():(uid?LOOK[uid]:null);if(uid&&!LOOK[uid])looksLoad([uid]).catch(()=>{});
   const lu=uid||(sk==0&&WAL&&WAL.u)||null,nk=sk==0?(ME.nick||M4P[0]):(M4P[sk]||""),key=(uid||"")+"|"+(lk?[lk.a,lk.f,lk.p?lk.p.length:0].join(","):"")+"|"+nk+"|"+(lu&&window.LVL[lu]||"");
   if(m.dataset.av===key&&m.querySelector(".pfa"))return;m.dataset.av=key;m.classList.add("avi");m.innerHTML=avH(lk,30,nk)+(window.lvT?lvT(lu):"");
   m.onclick=lu?async e=>{e.stopPropagation();sfx("tikla");let u=uid;if(!u){try{const ss=await SBX().session();u=ss&&ss.user.id}catch(x){__ce(x)}}if(u)miniProf(u,nk)}:null});return}
  if(BOT[k]){scUn(c,"");if(i.dataset.av){delete i.dataset.av;i.classList.remove("avi");i.textContent="🤖";i.onclick=null}return}
  const uid=seatUid(k);let lk=k==0?lkCur():(uid?LOOK[uid]:null);if(uid&&!LOOK[uid])looksLoad([uid]).catch(()=>{});
  const lu=uid||(k==0&&WAL&&WAL.u)||null;scUn(c,k==0&&WAL.u?WAL.eq&&WAL.eq.un:unOf(uid));const key=(uid||"")+"|"+(lk?[lk.a,lk.f,lk.p?lk.p.length:0].join(","):"")+"|"+NM[k]+"|"+(lu&&window.LVL[lu]||"");
  if(i.dataset.av===key&&i.querySelector(".pfa"))return;
  i.dataset.av=key;i.classList.add("avi");i.innerHTML=avH(lk,30,NM[k])+(window.lvT?lvT(lu):"");i.onclick=uid?e=>{e.stopPropagation();sfx("tikla");miniProf(uid,NM[k])}:(k==0?async e=>{e.stopPropagation();sfx("tikla");let u=seatUid(0);if(!u){try{const ss=await SBX().session();u=ss&&ss.user.id}catch(x){__ce(x)}}if(u)miniProf(u,NM[0])}:null)})}catch(x){__ce(x)}}
LOOP(barAv,1000);
window.avPill=(n,sz)=>{const u=seatUid(n),lk=n==0?lkCur():(u?LOOK[u]:null);if(u&&!LOOK[u])looksLoad([u]).catch(()=>{});return avH(lk,sz,M4?(n==0?(ME.nick||M4P[0]):M4P[n]):NM[n])};
(()=>{
const PH=["Merhaba","İyi oyunlar","Güzel hamle","Hadi bakalım","Tebrikler","Şanslıydın","Bu sefer bende","Teşekkürler"];
const FS=(b,f)=>`<circle cx="32" cy="32" r="29" fill="${b}" stroke="#7a4a00" stroke-width="2.2"/><path d="M57.1 17.5A29 29 0 0 1 17.5 57.1A24 24 0 0 0 57.1 17.5Z" fill="#000" opacity=".12"/><ellipse cx="25" cy="15" rx="13" ry="6" fill="#fff" opacity=".32" transform="rotate(-18 25 15)"/>${f}`;
const K='stroke="#3a2000" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const HR=(x,y,s)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 6C-9 -1-8-9-2.5-9-1-9 0-8 0-6.5 0-8 1-9 2.5-9 8-9 9-1 0 6Z" fill="#e5484d" stroke="#8a1c22" stroke-width="1.2"/>`;
const FC=[
FS("#ffcf3a",`<path d="M15 25q5-7 11 0M38 25q5-7 11 0" ${K}/><path d="M15 35h34c0 12-8 18-17 18s-17-6-17-18z" fill="#4a1500" stroke="#3a2000" stroke-width="2.4" stroke-linejoin="round"/><path d="M19 35h26v5H19z" fill="#fff"/><path d="M24 48q8-6 16 0q-3 5-8 5t-8-5z" fill="#ff7a8a"/><path d="M11 29c-2 3-2 5 0 6 2-1 2-3 0-6zM53 29c2 3 2 5 0 6-2-1-2-3 0-6z" fill="#5ab4ff"/>`),
FS("#ffcf3a",`<path d="M14 21l12 4M50 21l-12 4" ${K}/><circle cx="22" cy="31" r="3.4" fill="#3a2000"/><circle cx="42" cy="31" r="3.4" fill="#3a2000"/><path d="M21 38c-4 6-4 11 0 13 4-2 4-7 0-13zM43 38c-4 6-4 11 0 13 4-2 4-7 0-13z" fill="#5ab4ff" stroke="#2a74c0" stroke-width="1.4"/><path d="M23 50q9-8 18 0" ${K}/>`),
FS("#ffcf3a",`${HR(22,27,1.2)}${HR(42,27,1.2)}<path d="M21 40q11 12 22 0" ${K}/>`),
FS("#ffcf3a",`<circle cx="21" cy="25" r="3.2" fill="#3a2000"/><circle cx="39" cy="25" r="3.2" fill="#3a2000"/><path d="M16 35q9 9 18 1" ${K}/><g transform="translate(33 30) scale(.62)"><path d="M0 14v26h12V14zM12 18l9-17c4-1 7 2 6 6l-2 10h17c4 0 7 4 5 8l-5 17c-1 3-3 4-6 4H12" fill="#ffe0b0" stroke="#8a5a28" stroke-width="2.8" stroke-linejoin="round"/></g>`),
FS("#ffcf3a",`<path d="M13 15q8-6 16 0M35 15q8-6 16 0" ${K}/><circle cx="22" cy="28" r="7.5" fill="#fff" stroke="#3a2000" stroke-width="2"/><circle cx="42" cy="28" r="7.5" fill="#fff" stroke="#3a2000" stroke-width="2"/><circle cx="22" cy="29" r="3.2" fill="#3a2000"/><circle cx="42" cy="29" r="3.2" fill="#3a2000"/><ellipse cx="32" cy="47" rx="6" ry="8" fill="#4a1500" stroke="#3a2000" stroke-width="2.4"/>`),
FS("#ff7a45",`<path d="M13 20l15 8M51 20l-15 8" stroke="#3a1000" stroke-width="4.2" stroke-linecap="round" fill="none"/><circle cx="22" cy="33" r="3.4" fill="#3a1000"/><circle cx="42" cy="33" r="3.4" fill="#3a1000"/><path d="M22 51q10-10 20 0" ${K}/>`)];
const FSVG=(i,z)=>`<svg viewBox="0 0 64 64" width="${z}" height="${z}" aria-hidden="true">${FC[i]}</svg>`;
const ST=(x,y,z,c)=>`<path transform="translate(${x} ${y}) scale(${z})" d="M0-9L2.6-3 9.5-2.8 4 1.6 6 8.5 0 4.6-6 8.5-4 1.6-9.5-2.8-2.6-3Z" fill="${c}" stroke="#8a4a00" stroke-width="1.3" stroke-linejoin="round"/>`;
const EY=(x,y,p)=>`<g class="abl"><ellipse cx="${x}" cy="${y}" rx="6" ry="7.4" fill="#fff" stroke="#3a2000" stroke-width="1.8"/><circle cx="${x+(p||0)}" cy="${y+1.2}" r="3.7" fill="#2a1500"/><circle cx="${x+(p||0)-1.2}" cy="${y-.4}" r="1.3" fill="#fff"/></g>`;
const TT='<path d="M20 41h24q-2 12-12 12t-12-12z" fill="#4a1500" stroke="#3a2000" stroke-width="2.2" stroke-linejoin="round"/><path d="M22.4 42.4h19.2v4H22.4z" fill="#fff"/>';
const FX=[[
FS("#ffcf3a",`<path d="M7 29q2-4 6-4M57 29q-2-4-6-4" ${K}/><path d="M11 24h19q1 0 1.4 1.2L29 35q-1.4 4-5.4 4h-5q-4 0-5.4-4zM53 24H34q-1 0-1.4 1.2L35 35q1.4 4 5.4 4h5q4 0 5.4-4z" fill="#14181f" stroke="#000" stroke-width="1.6" stroke-linejoin="round"/><path d="M30 27q2-2 4 0" ${K}/><path class="ash2" d="M14 27l6 0M38 27l6 0" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M19 44q13 11 26 0" ${K}/>`),
FS("#ffcf3a",`<path d="M13 20l4-13 8 8 7-11 7 11 8-8 4 13z" fill="#ffb21c" stroke="#8a4a00" stroke-width="2.2" stroke-linejoin="round"/><path d="M13 20h38" stroke="#8a4a00" stroke-width="2"/><g class="atw2"><circle cx="32" cy="14" r="2.6" fill="#e5484d" stroke="#8a1c22" stroke-width="1"/></g><g class="atw2 d"><circle cx="20" cy="15" r="1.8" fill="#4aa8f0"/><circle cx="44" cy="15" r="1.8" fill="#4aa8f0"/></g>${EY(22,33)}${EY(42,33)}<path d="M21 47q11 8 22 0" ${K}/>`),
FS("#ffcf3a",`<path d="M14 32q6 5 12 0M38 32q6 5 12 0" ${K}/><ellipse cx="32" cy="46" rx="4.6" ry="3.8" fill="#4a1500" stroke="#3a2000" stroke-width="1.6"/><g class="az"><path d="M44 8h9l-9 10h9M54 20h6l-6 7h6" stroke="#2a74c0" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`),
FS("#ffcf3a",`${EY(22,29)}<path d="M36 30q6-7 12 0" ${K}/><ellipse cx="14" cy="40" rx="4.5" ry="3" fill="#ff7a7a" opacity=".5"/><ellipse cx="50" cy="40" rx="4.5" ry="3" fill="#ff7a7a" opacity=".5"/>${TT}`),
FS("#ffcf3a",`<path d="M13 24l11 5-11 5M51 24l-11 5 11 5" ${K}/><path d="M16 41h32" ${K}/><path class="atw" d="M25 41v10q7 8 14 0V41z" fill="#ff6f8a" stroke="#8a1c3a" stroke-width="2" stroke-linejoin="round"/><path d="M32 42v8" stroke="#8a1c3a" stroke-width="1.6" stroke-linecap="round"/>`)],[
FS("#ffcf3a",`<g class="atw2">${ST(21,27,1.5,"#ffb300")}</g><g class="atw2 d">${ST(43,27,1.5,"#ffb300")}</g>${TT}`),
FS("#ffcf3a",`<path d="M13 19q7-7 15-2M36 22h14" ${K}/>${EY(22,31,2)}${EY(42,31,2)}<path d="M22 49q5-4 10 0t10 0" ${K}/><g class="abob"><circle cx="50" cy="11" r="2.4" fill="#cfe6ff" stroke="#2a74c0" stroke-width="1.2"/><circle cx="55" cy="5" r="3.4" fill="#cfe6ff" stroke="#2a74c0" stroke-width="1.2"/></g>`),
FS("#8fd3ff",`<path d="M13 31q6 4 12 0M39 31q6 4 12 0" ${K}/><ellipse cx="15" cy="41" rx="5" ry="3.2" fill="#4aa8f0" opacity=".6"/><ellipse cx="49" cy="41" rx="5" ry="3.2" fill="#4aa8f0" opacity=".6"/><path d="M17 47l4-4 4 4 4-4 4 4 4-4 4 4 4-4 2 2" ${K}/><g class="asp"><path d="M50 8v12M44 14h12M45.6 9.6l8.8 8.8M54.4 9.6l-8.8 8.8" stroke="#fff" stroke-width="2" stroke-linecap="round"/></g>`),
FS("#ffcf3a",`<path d="M12 15l13 3M52 15l-13 3" ${K}/><ellipse cx="22" cy="29" rx="7.6" ry="8.6" fill="#fff" stroke="#3a2000" stroke-width="2"/><ellipse cx="42" cy="29" rx="7.6" ry="8.6" fill="#fff" stroke="#3a2000" stroke-width="2"/><circle cx="22" cy="29" r="2.2" fill="#2a1500"/><circle cx="42" cy="29" r="2.2" fill="#2a1500"/><path d="M25 46q7-6 14 0q-2 9-7 9t-7-9z" fill="#4a1500" stroke="#3a2000" stroke-width="2.2" stroke-linejoin="round"/><path class="adr" d="M56 22q3 5 0 8-3-3 0-8z" fill="#5ab4ff" stroke="#2a74c0" stroke-width="1.2"/>`),
FS("#b45ad0",`<path d="M13 17L8 3l14 7zM51 17l5-14-14 7z" fill="#e5484d" stroke="#6a1018" stroke-width="2" stroke-linejoin="round"/><path d="M13 22l14 6M51 22l-14 6" stroke="#2a0030" stroke-width="3.4" stroke-linecap="round"/><ellipse cx="22" cy="34" rx="4.4" ry="3.6" fill="#ffe14a" stroke="#2a0030" stroke-width="1.6"/><ellipse cx="42" cy="34" rx="4.4" ry="3.6" fill="#ffe14a" stroke="#2a0030" stroke-width="1.6"/><circle cx="22" cy="34" r="1.5" fill="#2a0030"/><circle cx="42" cy="34" r="1.5" fill="#2a0030"/><path d="M16 43q16 15 32 0z" fill="#3a0a40" stroke="#2a0030" stroke-width="2.2" stroke-linejoin="round"/><path d="M22 44l3 6 3-6M36 44l3 6 3-6" fill="#fff"/>`)]];
const FVG=(k,i,z)=>{i=i|0;if(k==="e")return FC[i]?FSVG(i,z):"";if(k==="f"){const f=FX[Math.floor(i/10)],d=f&&f[i%10];return d?`<svg viewBox="0 0 64 64" width="${z}" height="${z}" aria-hidden="true">${d}</svg>`:""}return""};
window.CHFACE=(pk,ix,z)=>FVG("f",pk*10+ix,z);
const PKT=(k,i)=>{i=i|0;if(k==="p")return PH[i]||"";if(k==="q"){const pk=window.CHPK&&CHPK.sp[Math.floor(i/10)];return pk&&pk.t[i%10]||""}return""};
const own=id=>{try{return !!(window.WOWN&&window.WOWN(id))}catch(e){return false}};
const css=`#chb{position:fixed;left:0;top:0;z-index:62;width:34px;height:34px;border-radius:11px;border:1.5px solid #ffffff55;background:linear-gradient(180deg,#1d3550ee,#0c1b2dee);color:#ffd54a;display:none;align-items:center;justify-content:center;box-shadow:0 3px 8px #0007;padding:0;margin:0}#chb.on{display:flex}#chb svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
#chp{position:fixed;left:10px;top:60px;z-index:61;width:min(318px,calc(100vw - 20px));box-sizing:border-box;padding:10px;border-radius:16px;background:linear-gradient(180deg,#16314ef7,#0a1a2cf7);border:1px solid #ffd54a77;box-shadow:0 14px 34px #000b,inset 0 0 0 1px #ffffff12;color:#fff;display:none}#chp.on{display:block;animation:faPop .18s ease backwards}
#chp small{display:block;font-size:10px;font-weight:900;letter-spacing:1.4px;color:#ffd54a;margin:0 2px 6px}.chg{display:grid;grid-template-columns:1fr 1fr;gap:6px}.chg button{padding:7px 8px;border-radius:10px;border:1px solid #ffffff2e;background:#ffffff14;color:#fff;font-weight:800;font-size:12.5px;text-align:center}.chg button:active,.chf button:active{transform:scale(.95);background:#ffffff2a}.chf{display:flex;justify-content:space-between;gap:4px;margin-top:9px;padding-top:9px;border-top:1px solid #ffffff22}.chf button{flex:1;padding:3px 0;border:0;background:transparent;line-height:0;border-radius:10px}.chf svg{width:34px;height:34px}.chf{overflow-x:auto;justify-content:flex-start;scrollbar-width:none}.chf button{flex:none;padding:3px 3px}.chf i{flex:none;width:1px;background:#ffffff33;margin:2px 4px}.cht{display:flex;gap:5px;overflow-x:auto;margin:0 0 7px;scrollbar-width:none}.cht button{flex:none;padding:4px 10px;border-radius:9px;border:1px solid #ffffff30;background:#ffffff10;color:#fff;font-size:11px;font-weight:800}.cht button.on{background:#ffd54a;color:#3a2a00;border-color:#ffd54a}
.chm{position:fixed;z-index:70;pointer-events:none;min-width:84px;max-width:210px;box-sizing:border-box;text-align:center;padding:5px 16px 6px;border-radius:12px;background:linear-gradient(180deg,#1d3a58f7,#0a1c30f7);border:1.5px solid var(--c);box-shadow:0 8px 22px #000a,0 0 16px color-mix(in srgb,var(--c) 55%,transparent),inset 0 0 0 1px #ffffff18;animation:chIn .32s cubic-bezier(.2,1.5,.4,1) backwards;overflow:hidden}.chm small{display:block;font-size:9.5px;font-weight:900;letter-spacing:1.3px;text-transform:uppercase;color:#fff;opacity:.75}.chm b{display:block;font-size:15px;font-weight:800;color:#fff;margin-top:1px;line-height:1.2}.chm::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 35%,#ffffff40 50%,transparent 65%);transform:translateX(-130%);animation:nts .9s .25s ease-out both}.chm.out{opacity:0;transform:translateY(-6px);transition:opacity .3s,transform .3s}@keyframes chIn{from{opacity:0;transform:translateY(-10px) scale(.7)}}
.chE{position:fixed;left:0;top:0;pointer-events:none;z-index:75;will-change:transform,opacity;filter:drop-shadow(0 4px 8px #0008)}
.chE svg *{transform-box:fill-box;transform-origin:center}.chE .abl{animation:abl 3s infinite}@keyframes abl{0%,90%,100%{transform:scaleY(1)}94%{transform:scaleY(.1)}}
.chE .az{animation:az 1.6s ease-in-out infinite}@keyframes az{0%{transform:translate(-3px,5px) scale(.7);opacity:0}35%{opacity:1}100%{transform:translate(4px,-7px) scale(1.15);opacity:0}}
.chE .asp{animation:asp 3s linear infinite}@keyframes asp{to{transform:rotate(360deg)}}
.chE .adr{animation:adr 1.2s ease-in infinite}@keyframes adr{0%{transform:translateY(-3px);opacity:0}25%{opacity:1}100%{transform:translateY(12px);opacity:0}}
.chE .abob{animation:abob 1.8s ease-out infinite}@keyframes abob{0%{transform:translateY(5px) scale(.5);opacity:0}40%{opacity:1}100%{transform:translateY(-4px) scale(1.1);opacity:.2}}
.chE .atw{animation:atw .5s ease-in-out infinite alternate;transform-origin:50% 0!important}@keyframes atw{to{transform:scaleY(1.22) rotate(4deg)}}
.chE .atw2{animation:atw2 1s ease-in-out infinite alternate}.chE .atw2.d{animation-delay:.35s}@keyframes atw2{from{transform:scale(.82) rotate(-8deg)}to{transform:scale(1.18) rotate(8deg)}}
.chE .ash2{animation:ash2 1.8s ease-in-out infinite}@keyframes ash2{0%,100%{opacity:.2}50%{opacity:.85}}
.chE[data-a=bounce] svg{animation:fB .7s ease-in-out infinite}@keyframes fB{50%{transform:translateY(-5px) scale(1.05)}}
.chE[data-a=sway] svg{animation:fS 1.2s ease-in-out infinite}@keyframes fS{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
.chE[data-a=nod] svg{animation:fN 1.8s ease-in-out infinite}@keyframes fN{0%,100%{transform:rotate(-5deg) translateY(0)}50%{transform:rotate(5deg) translateY(4px)}}
.chE[data-a=pulse] svg{animation:fP .55s ease-in-out infinite alternate}@keyframes fP{to{transform:scale(1.1)}}
.chE[data-a=wiggle] svg{animation:fW .45s ease-in-out infinite}@keyframes fW{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg) scale(1.04)}}
.chE[data-a=tilt] svg{animation:fT 2s ease-in-out infinite}@keyframes fT{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}
.chE[data-a=shiver] svg{animation:fV .09s linear infinite}@keyframes fV{0%{transform:translate(-1.6px,0)}50%{transform:translate(1.6px,.6px)}100%{transform:translate(-1.6px,0)}}
.chE[data-a=shake] svg{animation:fK .14s linear infinite}@keyframes fK{0%,100%{transform:translateX(-2.4px)}50%{transform:translateX(2.4px)}}
.chH{position:fixed;left:0;top:0;pointer-events:none;z-index:74;border-radius:50%}.chH.g{background:radial-gradient(circle,color-mix(in srgb,var(--c) 70%,#fff) 0,color-mix(in srgb,var(--c) 40%,transparent) 38%,transparent 70%)}.chH.r{border:3px solid var(--c);box-shadow:0 0 22px var(--c),inset 0 0 18px color-mix(in srgb,var(--c) 60%,transparent)}
.chN{position:fixed;left:0;top:0;pointer-events:none;z-index:76;padding:3px 14px 4px;border-radius:999px;background:linear-gradient(180deg,#1d3a58f7,#0a1c30f7);border:1.5px solid var(--c);color:#fff;font-weight:900;font-size:12px;letter-spacing:.6px;box-shadow:0 6px 16px #000a,0 0 14px color-mix(in srgb,var(--c) 55%,transparent);white-space:nowrap}
body.low .chE svg,body.low .chE svg *{animation:none!important}`;
const st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
const b=document.createElement("button");b.id="chb";b.setAttribute("aria-label","Mesaj");b.innerHTML='<svg viewBox="0 0 24 24"><path d="M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-7l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="M7.5 10.5h.01M12 10.5h.01M16.5 10.5h.01" stroke-width="2.6"/></svg>';
const p=document.createElement("div");p.id="chp";
document.body.appendChild(p);
let last=0,tab=0;const close=()=>p.classList.remove("on");
const build=()=>{const o1=p.querySelector(".cht"),o2=p.querySelector(".chf"),x1=o1?o1.scrollLeft:0,x2=o2?o2.scrollLeft:0;const sps=(window.CHPK?CHPK.sp:[]).map((x,i)=>[x,i]).filter(([x])=>own(x.id)),ems=(window.CHPK?CHPK.em:[]).map((x,i)=>[x,i]).filter(([x])=>own(x.id));
 if(tab>sps.length)tab=0;
 const tabs=sps.length?'<div class="cht">'+['Hazır'].concat(sps.map(([x])=>x.n)).map((n,i)=>`<button data-t="${i}" class="${i==tab?"on":""}">${esc(n)}</button>`).join("")+'</div>':"";
 const list=tab==0?PH.map((t,i)=>[t,"p",i]):sps[tab-1][0].t.map((t,i)=>[t,"q",sps[tab-1][1]*10+i]);
 const fs=FC.map((f,i)=>`<button data-k="e" data-i="${i}" aria-label="Tepki">${FSVG(i,34)}</button>`).join("")+ems.map(([x,pi])=>'<i></i>'+FX[pi].map((f,j)=>`<button data-k="f" data-i="${pi*10+j}" aria-label="Tepki">${FVG("f",pi*10+j,34)}</button>`).join("")).join("");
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
  const w=e.offsetWidth;e.style.left=Math.max(6,Math.min(innerWidth-w-6,r.left+r.width/2-w/2))+"px";e.style.top=(r.bottom+8)+"px";sfx("tikla");
  setTimeout(()=>{e.classList.add("out");setTimeout(()=>e.remove(),350)},2800);return}
 if(!FVG(k,i,8))return;
 const ic=sc.querySelector("i")||sc,ri=ic.getBoundingClientRect(),x0=ri.left+ri.width/2,y0=ri.top+ri.height/2,cx=innerWidth/2,cy=innerHeight/2;
 const FA={f0:"sway",f1:"bounce",f2:"nod",f3:"bounce",f4:"wiggle",f10:"pulse",f11:"tilt",f12:"shiver",f13:"shake",f14:"pulse",e0:"bounce",e1:"nod",e2:"pulse",e3:"bounce",e4:"shake",e5:"shiver"};
 const mk=(z,an)=>{const d=document.createElement("div");d.className="chE";if(an)d.dataset.a=FA[k+i]||"bounce";d.style.cssText=`width:${z}px;height:${z}px;margin:${-z/2}px 0 0 ${-z/2}px`;d.innerHTML=FVG(k,i,z);document.body.appendChild(d);return d};
 const hz=190,rz=120,tm=2400,fx=(cls,sz)=>{const h=document.createElement("div");h.className="chH "+cls;h.style.cssText=`--c:${col||"#ffd54a"};width:${sz}px;height:${sz}px;margin:${-sz/2}px 0 0 ${-sz/2}px;transform:translate(${cx}px,${cy}px)`;document.body.appendChild(h);return h};
 const gl=fx("g",hz);gl.animate([{transform:`translate(${cx}px,${cy}px) scale(.2)`,opacity:0},{transform:`translate(${cx}px,${cy}px) scale(1)`,opacity:.9,offset:.25},{transform:`translate(${cx}px,${cy}px) scale(1.08)`,opacity:.75,offset:.8},{transform:`translate(${cx}px,${cy}px) scale(1.2)`,opacity:0}],{duration:tm,easing:"ease-out",fill:"forwards"}).onfinish=()=>gl.remove();
 for(let q=0;q<2;q++){const rg=fx("r",rz);rg.animate([{transform:`translate(${cx}px,${cy}px) scale(.3)`,opacity:.9},{transform:`translate(${cx}px,${cy}px) scale(1.9)`,opacity:0}],{duration:1100,delay:260+q*320,easing:"ease-out",fill:"both"}).onfinish=()=>rg.remove()}
 const nt=document.createElement("div");nt.className="chN";nt.style.setProperty("--c",col||"#ffd54a");nt.textContent=nm;document.body.appendChild(nt);const nw=nt.offsetWidth;
 nt.animate([{transform:`translate(${cx-nw/2}px,${cy+86}px) scale(.6)`,opacity:0},{transform:`translate(${cx-nw/2}px,${cy+78}px) scale(1)`,opacity:1,offset:.2},{transform:`translate(${cx-nw/2}px,${cy+78}px) scale(1)`,opacity:1,offset:.8},{transform:`translate(${cx-nw/2}px,${cy+70}px) scale(.95)`,opacity:0}],{duration:tm,easing:"ease-out",fill:"forwards"}).onfinish=()=>nt.remove();
 const mn=mk(96,1);mn.animate([{transform:`translate(${x0}px,${y0}px) scale(.25) rotate(-14deg)`,opacity:0},{transform:`translate(${x0+(cx-x0)*.3}px,${y0+(cy-y0)*.3}px) scale(.8) rotate(-6deg)`,opacity:1,offset:.2},{transform:`translate(${cx}px,${cy}px) scale(1.45) rotate(4deg)`,opacity:1,offset:.38},{transform:`translate(${cx}px,${cy}px) scale(1.25) rotate(-2deg)`,opacity:1,offset:.5},{transform:`translate(${cx}px,${cy}px) scale(1.34) rotate(0deg)`,opacity:1,offset:.8},{transform:`translate(${cx}px,${cy-34}px) scale(1.5)`,opacity:0}],{duration:tm,easing:"cubic-bezier(.22,.8,.3,1)",fill:"forwards"}).onfinish=()=>mn.remove();
 const N=document.body.classList.contains("low")?3:7;
 for(let j=0;j<N;j++){const a=-Math.PI/2+(j/(N-1||1)-.5)*Math.PI*1.7+(Math.random()-.5)*.3,d=85+Math.random()*75,z=26+Math.random()*14,m=mk(z),ex=cx+Math.cos(a)*d*1.5,ey=cy+Math.sin(a)*d*.9;
  m.animate([{transform:`translate(${x0}px,${y0}px) scale(.3)`,opacity:0},{transform:`translate(${x0+(ex-x0)*.5}px,${y0+(ey-y0)*.5}px) scale(.9)`,opacity:1,offset:.35},{transform:`translate(${ex}px,${ey}px) scale(1)`,opacity:1,offset:.7},{transform:`translate(${ex}px,${ey-26}px) scale(.8)`,opacity:0}],{duration:1900,delay:140+j*70,easing:"cubic-bezier(.2,.8,.3,1)",fill:"both"}).onfinish=()=>m.remove()}
 sfx("isaret")}catch(e){__ce(e)}};
let CHS=null;const posB=()=>{try{if(!CHS||!CHS.isConnected)return;const r=CHS.getBoundingClientRect(),x=Math.round(Math.max(4,r.right-42)),y=Math.round(r.top+r.height/2-17);b.style.left=x+"px";b.style.top=y+"px";if(p.classList.contains("on"))place()}catch(e){__ce(e)}};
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
 b.classList.toggle("on",vok);if(!vok)close()};
vis();LOOP(vis,250);{let until=0,run=false;const f=()=>{if(b.classList.contains("on"))posB();if(performance.now()<until)window.requestAnimationFrame(f);else run=false};window.__chTrack=ms=>{until=Math.max(until,performance.now()+ms);if(!run){run=true;window.requestAnimationFrame(f)}}}
})();
(()=>{const q=document.getElementById("q");if(!q)return;let bz=0;const fix=()=>{if(bz)return;bz=1;try{q.querySelectorAll(".qa button").forEach(b=>{const ws=[...b.children].filter(c=>c.matches&&c.matches("small.who"));if(!ws.length)return;let g=b.querySelector(":scope>.wg");if(!g){g=document.createElement("span");g.className="wg";b.appendChild(g)}ws.forEach(w=>g.appendChild(w));b.style.paddingRight=(g.offsetWidth+18)+"px"})}catch(e){__ce(e)}bz=0};new MutationObserver(fix).observe(q,{childList:true,subtree:true})})();
function migrate(){
 if(MIG)return;MIG=true;clearInterval(hello);hostPeer=null;
 if(M4ON){const G=OL.G,o0=(4-G)%4,oldNick=String(M4P[o0]||"Oyuncu").replace(/ \(Bot\)$/,"");RNK[o0]=oldNick;OLH.m4bot(o0,oldNick);renderOrd();barNm();note("📡",oldNick.toUpperCase()+" AYRILDI","Oyun devrediliyor","#8a8f98",2400);
  const al=[1,2,3].filter(i=>i!=o0&&GU[i]&&!B4[i]);if(!al.length||al.every(i=>(i+G)%4>G)){window.setTimeout(()=>{if(OL.g&&!hostPeer)becomeHost()},900);return}
  let t=0;hello=setInterval(()=>{if(hostPeer){clearInterval(hello);return}if(!room||++t>9){clearInterval(hello);if(room&&OL.g)becomeHost();return}room.emit("m",{t:"hello",pw:SESS?SESS.pw:"",sn:seenEnc(),v:VER,s:++seq}).catch(()=>{})},1500);return}
 const G=OL.G,o0=(3-G)%3,ot=3-o0,otG=(ot+G)%3,alive=!!GU[ot]&&!BOT[ot],oldNick=String(NM[o0]||"Oyuncu").replace(/ \(Bot\)$/,"");
 RNK[o0]=oldNick;NM[o0]=bnm(o0);BOT[o0]=true;renderOrd();barNm();note("📡",oldNick.toUpperCase()+" AYRILDI","Oyun devrediliyor","#8a8f98",2400);
 if(!alive||G<otG){window.setTimeout(()=>{if(OL.g&&!hostPeer)becomeHost()},900);return}
 let t=0;hello=setInterval(()=>{if(hostPeer){clearInterval(hello);return}if(!room||++t>9){clearInterval(hello);if(room&&OL.g)becomeHost();return}room.emit("m",{t:"hello",pw:SESS?SESS.pw:"",sn:seenEnc(),v:VER,s:++seq}).catch(()=>{})},1500)}
function becomeHost(){
 if(!room||!OL.g||hostPeer)return;clearInterval(hello);
 if(M4ON){const G=OL.G,o0=(4-G)%4;subs.forEach(u=>{try{u()}catch(e){__ce(e)}});
  OL.g=false;OL.G=0;OL.on=true;OL.st=false;OL.rem=[null,null,null,null];MIG=false;
  H={code:SESS?SESS.c:"",mode:4,pw:SESS?SESS.pw:"",need:3,slots:{1:null,2:null,3:null},started:true,auto:OL.auto,gone:{},ep:HEP+1,pm:GPM?GPM.slice():[0,1]};
  [1,2,3].forEach(i=>{if(GU[i]){H.gone[GU[i]]={s:i,nick:i==o0?(RNK[o0]||"Oyuncu"):String(M4P[i]).replace(/ \(Bot\)$/,"")};if(i!=o0&&!B4[i])OLH.m4bot(i,M4P[i])}});
  subs=[room.on("m",hostMsg),room.onPeers(ch=>ch.left.forEach(p=>peerLeft(p.peer)))];
  stR();GID++;if(!jkRest()){JK=JK0();JK[0]=jkArr(JLD())}TRP=trpRest();DBL2=[null,null,null];KUMA=[0,0,0];DBX=null;KUM=null;CJ=0;ARM=[0,0,0];GCJ=1;BT=[0,0,0];SHD=[0,0,0];EXPP=null;asked=[];nasked=[];busy=false;stopSel();clearInterval(window.QI);stopTick();
  document.querySelectorAll(".ovl,.atm,.atr,#pst,.fly").forEach(e=>e.remove());$("q").style.display="none";clr();showBn(null);
  SH=[0,1,2].map(SC);prevSc=SH.slice();renderOrd();draw();startResync();note("📡","OYUN SENDE","Oyuna devam ediyorsun","#3fb950",2600);gt(()=>step(),2200);return}
 const G=OL.G,o0=(3-G)%3,ot=3-o0,mode=GMODE||2;
 subs.forEach(u=>{try{u()}catch(e){__ce(e)}});
 OL.g=false;OL.G=0;OL.on=true;OL.st=false;OL.rem=[null,null,null];MIG=false;
 H={code:SESS?SESS.c:"",mode,pw:SESS?SESS.pw:"",need:mode==2?1:2,slots:{1:null,2:null},started:true,auto:OL.auto,gone:{},ep:HEP+1,pm:GPM?[0,1,2].map(i=>GPM[(i+G)%3]):[0,1,2]};
 if(GU[o0])H.gone[GU[o0]]={s:o0,nick:RNK[o0]||String(NM[o0]).replace(/ \(Bot\)$/,"")};
 if(GU[ot]&&!BOT[ot]){const nk=String(NM[ot]).replace(/ \(Bot\)$/,"");H.gone[GU[ot]]={s:ot,nick:nk};BOT[ot]=true;RNK[ot]=nk;NM[ot]=bnm(ot);barNm()}
 subs=[room.on("m",hostMsg),room.onPeers(ch=>ch.left.forEach(p=>peerLeft(p.peer)))];
 stR();try{if(window.STG&&window.STG.length==3)STS=[0,1,2].map(i=>Object.assign({ok:0,q:0,rg:0,fast:0,dw:0},window.STG[i]))}catch(e){__ce(e)}GID++;if(!jkRest()){JK=JK0();JK[0]=jkArr(JLD());RS().forEach(p=>{if((BJ||M4)&&!(OL.on&&OL.rem&&OL.rem[p]))JK[p]=jkArr({mc:rnd([0,2,4]).slice(0,3),num:rnd(JNM.filter(k=>k!=18)).slice(0,2),map:[11]})})}TRP=trpRest();DBL2=[null,null,null];KUMA=[0,0,0];DBX=null;KUM=null;CJ=0;ARM=[0,0,0];GCJ=1;BT=[0,0,0];SHD=[0,0,0];EXPP=null;asked=[];nasked=[];busy=false;stopSel();clearInterval(window.QI);stopTick();
 document.querySelectorAll(".ovl,.atm,.atr,#pst,.fly").forEach(e=>e.remove());$("q").style.display="none";clr();showBn(null);
 SH=[0,1,2].map(SC);prevSc=SH.slice();renderOrd();draw();startResync();
 note("📡","OYUN SENDE","Oda sahibi olarak devam ediyorsun","#3fb950",2600);
 gt(()=>step(),2200)}
function hostGone(){if(OL.g&&OL.st&&ME.id&&GU&&GU.some(Boolean)&&room)return migrate();const rq=OL.auto&&!OL.st;sessSet(null);dropRoom();abortGame();OL.auto=false;OL.st=false;if(rq&&ME.id)return quickMatch(QM4);const b=shell("Bağlantı Koptu","Ev sahibi oyundan ayrıldı",btn("‹","Menüye Dön"));wire(b,[back])}
const ans=(id,v,ms)=>{if(room)room.emit("m",{t:"a",id,v,ms,s:++seq}).catch(()=>{})};
let GV={df:1,bj:0};
let GTM=null;
function waitScreen(names,mode){if(mode==4&&GTM&&!OL.auto)return waitTeams(names);const vt=mode==2&&!OL.auto,L=(names||[]).slice(0,mode==3?3:mode==4?4:2),nf=L.filter(Boolean).length,pl=`<div class="pl">${L.map((x,i)=>x?rSlot(x,(i==0?["Ev sahibi"]:[]).concat(i==OL.G?["Sen"]:[])):OL.auto?rSlot(""):rSlot(null)).join("")}${mode==2?rBot():""}</div>`,b=rshell(OL.auto?"Oyuncular Bağlanıyor":"Odadaki Oyuncular",OL.auto?"Oyun otomatik başlayacak":"Ev sahibi oyunu başlatacak",(OL.auto||!SESS?`${pl}`:`<div class="rg"><div>${rCode(SESS.c,SESS.pw,"Arkadaşlarını bu kodla çağırabilirsin")}</div><div><div class="rl2">Oyuncular<em>${nf} / ${L.length}</em></div>${pl}`)+`${vt?`<div class="sr"><span>Bot zorluğu</span><div class="seg" id="gdf">${["Kolay","Orta","Zor"].map((n,i)=>`<button data-i="${i}" class="${i==GV.df?"on":""}">${n}</button>`).join("")}</div></div><div class="sr"><span>Bot joker kullansın</span><div class="seg" id="gbj">${["Hayır","Evet"].map((n,i)=>`<button data-j="${i}" class="${i==GV.bj?"on":""}">${n}</button>`).join("")}</div></div>`:""}${OL.auto?"":`<div class="rwt"><i class="rsp"></i><span>Ev sahibinin oyunu başlatması bekleniyor</span></div>`}${OL.auto||!SESS?"":"</div></div>"}${btn("‹",OL.auto?"Ayrıl":"Odadan Ayrıl")}`);
 const sv=()=>{try{room&&room.emit("m",{t:"vote",df:GV.df,bj:GV.bj,s:++seq}).catch(()=>{})}catch(e){__ce(e)}};
 b.querySelectorAll("#gdf button,#gbj button").forEach(x=>x.onclick=()=>{sfx("tikla");if(x.dataset.j!=null)GV.bj=+x.dataset.j;else GV.df=+x.dataset.i;b.querySelectorAll("#gdf button").forEach(y=>y.classList.toggle("on",+y.dataset.i===GV.df));b.querySelectorAll("#gbj button").forEach(y=>y.classList.toggle("on",+y.dataset.j===GV.bj));sv()});
 wire(b,[back])}
function waitTeams(names){const P=[],G=OL.G;[0,1,2,3].forEach(i=>{if(names[i]&&GTM[i]!=null)P.push([names[i],GTM[i],i==G])});const mine=GTM[G],tm=`<div class="rl2">Takımını Seç<em>${P.length} / 4 oyuncu</em></div>${tmHtml(P,mine,false)}<div class="rwt"><i class="rsp"></i><span>Ev sahibinin oyunu başlatması bekleniyor</span></div>`,b=rshell("Odadaki Oyuncular","Takım Savaşı",(SESS?`<div class="rg"><div>${rCode(SESS.c,SESS.pw,"Arkadaşlarını bu kodla çağırabilirsin")}</div><div>${tm}</div></div>`:tm)+btn("‹","Odadan Ayrıl"));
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
let MKU=0,GU=[null,null,null],GPM=null,GMODE=2,MIG=false,HEP=0,RJT=0;
function jkRest(){const g=window.GJK;if(!Array.isArray(g))return false;JK=JK0();g.forEach((a,i)=>{if(Array.isArray(a)&&JK[i])JK[i]=a.slice(0,19)});return true}
function trpRest(){const t={};(window.GTP||[]).forEach(x=>{if(Array.isArray(x))t[x[0]]=x[1]});return t}
function rejoin(c,pw){if(!c||Date.now()-RJT<15000)return;RJT=Date.now();Object.keys(PEND).forEach(id=>{clearTimeout(PEND[id].tm);delete PEND[id]});dropRoom();abortGame();joinRoom(c,pw||"",1)}
const SW4=f=>{if(!M4)return f();const c=COL,n=NM,b=BOT;COL=[c[0],c[1],c[0],c[1]];NM=M4P.slice();BOT=B4.slice();try{f()}finally{COL=c;NM=n;BOT=b}};
function guestMsg(m){
 const d=m.data;if(!d)return;
 if(m.isMe&&m.sameTab){if(d.t=="hello")myPeer=m.peer;return}
 if(d.t=="hb"){if(OL.g&&OL.st&&SESS&&m.by!==ME.id){if(m.peer===hostPeer){HEP=d.ep|0;if(Array.isArray(d.hu)&&ME.id&&!d.hu.includes(ME.id))rejoin(SESS.c,SESS.pw)}else if((d.ep|0)>HEP)rejoin(SESS.c,SESS.pw)}return}
 if(d.to!==mine())return;
 if(d.t=="welcome"){if(hostPeer)return;if(d.v!==VER){clearInterval(hello);sessSet(null);dropRoom();return joinScreen("Sürümler eşleşmiyor (oda: v"+(d.v||"?")+", sen: v"+VER+"). Odaya katılan tüm oyuncuların oyunu güncel sürümde olduğundan emin olun.")}QJ=false;MIG=false;GMODE=d.mode||2;M4ON=GMODE==4;hostPeer=m.peer;clearInterval(hello);OL.G=d.slot;OL.g=true;OL.on=true;if(SESS)sessSet({c:SESS.c,pw:SESS.pw,t:Date.now()});waitScreen([]);return}
 if(d.t=="deny"){const w=d.why;clearInterval(hello);sessSet(null);dropRoom();return joinScreen(w||"Katılamadın.")}
 if(m.peer!==hostPeer)return;
 const a=d.a||[];
 {const w=MKU-performance.now();if(w>0&&!d.__d&&["ask","sq","watch","duel","sqn","sj"].includes(d.t)){d.__d=1;window.setTimeout(()=>guestMsg(m),w+30);return}}
 switch(d.t){
  case"lobby":OL.auto=!!d.auto;if(d.pc)TMP=d.pc;GTM=d.tm||null;if(menu().style.display!="none")waitScreen(d.names,d.mode);break;case"vfx":voteFx(a[0],1);break;
  case"hbye":sessSet(null);hostGone();break;
  case"chat":if(window.CHATSHOW&&/^[peqf]$/.test(a[1]))CHATSHOW(+a[0],a[1],+a[2]);break;
  case"mres":kupaReport(a[0],a[1],a[2]);break;
  case"msum":SUMD=a[0];try{const m=SUMD[0];if(m)dlRecord(m,m.sc>=Math.max(SUMD[0].sc,SUMD[1].sc,SUMD[2].sc)),dlToast()}catch(e){__ce(e)}break;
  case"init":mirrorInit(a[0]);break;
  case"snap":applySnap(a[0]);break;
  case"nm":NM=a[0];BOT=a[1];renderOrd();lastJ="";break;
  case"nm4":B4=a[1].slice();M4P=FNM(a[0],B4);M4P[0]="Sen";if(a[2]&&a[2].length==4)GU=a[2].slice();M4N=[M4P[0]+" & "+M4P[2],M4P[1]+" & "+M4P[3]];renderOrd();barNm();lastJ="";break;
  case"note":note(a[0],a[1],a[2],a[3],a[4]);break;
  case"atkAnim":atkAnim(a[0],a[1],()=>{});break;
  case"atkMark":MKU=performance.now()+1750;atkMark(a[0],a[1],()=>{},a[2]);break;
  case"selw":if(a[0]==null){if(SPECSEL)stopSel()}else{selTimer(a[1],m4n(a[0]),a[0]);specHl(a[2],a[0],a[3])}break;
  case"spl":specHl(a[1],a[0],a[2]);break;
  case"sqn":specN(a[0],a[1]);break;
  case"sx":specExt();break;
  case"castleFall":castleFall(a[0],a[1],a[2],a[3],()=>{});break;
  case"timeUp":timeUp();break;
  case"warStart":warStart();break;
  case"showEnd":sessSet(null);sfx(a[0]==0&&!a[2]?"win":"lose");showEnd(a[0],a[1],a[2]);break;
  case"elim":elimScreen(()=>{});break;
  case"sfx":sfx(a[0]);break;
  case"watch":watchMC(a[0],a[1],a[2],a[3],a[4],a[5],()=>{});break;
  case"exq":exqDraw(a[0]);break;
  case"rank":SW4(()=>showRank(a[0],a[1],()=>{}));break;
  case"duel":showDuel(a[0],a[1],a[2],a[3],a[4],a[5],a[6],()=>{},a[7]);break;
  case"bn":showBn(a[0]);break;
  case"ps":psShow(a[0]);break;
  case"sq":specQ(a[0],a[1],a[2],a[3]);break;
  case"jkBadge":jkBadge(a[0],a[1]);break;
  case"goldAnim":goldAnim(a[0]);break;
  case"duelCue":SW4(()=>duelCue(a[0]));break;
  case"sj":specJ(a[0],a[1]);break;case"qsw":window.QSWAP&&QSWAP(a[0]);break;case"spy":window.SPYF&&SPYF(a[0],a[1]);break;case"sab":window.NUMSAB&&NUMSAB();break;case"jsel":jsOpen({T:a[0]||60000,t0:Date.now(),onReady:jl=>{OLH.jlSend(jl);GCJ=jl.map.includes(7)?1:0;GMJ={10:+jl.map.includes(10),11:+jl.map.includes(11),12:+jl.map.includes(12)}}});break;case"jrd":jsPaintRd(a[0]);break;case"jgo":jsClose();break;
  case"sqe":specE(a[0],a[1]);break;
  case"rv":window.RVL&&window.RVL(a[0]);break;
  case"ask":onAsk(d);break}}
function onAsk(d){
 if(d.k=="sel"){turn=0;busy=false;SELID=d.id;SELM=d.mode||"";CJQ=d.mode!="exp"?1:0;CURSEL=d.list;GBR=d.br||[];if(d.mode=="atk")GMJ[17]=GBR.length?1:0;hl(d.list);selTimer()}
 else if(d.k=="cat"){busy=true;CURSEL=null;GCJ=0;CJ=0;cjHide();catPick(c=>ans(d.id,c),10000)}
 else if(d.k=="mc"){busy=true;CURSEL=null;askMC(d.tt,d.q,ok=>ans(d.id,ok),d.opp||null,(ok,c)=>{if(room)room.emit("m",{t:"pk",id:d.id,ok,c,s:++seq}).catch(()=>{})},!!d.dfr,{av:d.jk||[0,0,0,0,0,0,0],def:!!d.df,send:(k,x)=>{if(room)room.emit("m",{t:"jk",id:d.id,k,x,s:++seq}).catch(()=>{})}},d.vs||null)}
 else if(d.k=="num"){busy=true;CURSEL=null;askNum(d.tt,(v,ms)=>ans(d.id,v,ms),{av:d.jk||[0,0,0,0,0,0,0],a:d.a,send:k=>{if(room)room.emit("m",{t:"jk",id:d.id,k,s:++seq}).catch(()=>{})}})}}
function mirrorInit4(d){M4=true;M4ON=true;if(d.G!=null)OL.G=d.G;setMap(22);m4Img(true);GCJ=0;GMJ={};if(d.jk){GCJ=d.jk[7]?1:0;GMJ={10:+!!d.jk[10],11:+!!d.jk[11],12:+!!d.jk[12],16:+!!d.jk[16],17:+!!d.jk[17]}}window.GJK=null;window.GTP=null;GTRP=new Set(d.trp||[]);JMODE=null;KARM=0;DSEL=null;jsClose();CJ=0;OL.st=true;SUMD=null;GU=d.u||[null,null,null,null];if(d.mid){OL.mid=d.mid;mjoin(d.mid,GU)}GPM=d.pm;RPQ.length=0;GID++;showBn(null);$("bar").innerHTML="";document.body.classList.remove("endd");document.querySelectorAll(".ovl,.atm,.atr,#pst").forEach(e=>e.remove());
 const LP_=(window.PMN&&window.PMN.length>=3)?window.PMN.slice():(window.__LPM||[0,1,2]);window.__LPM=LP_;window.PMN=null;COL=[CL[LP_[0]],CL[LP_[1]]];CK=["brg"[LP_[0]],"brg"[LP_[1]]];window.rcApply&&rcApply();NM=["Takımın","Rakip Takım"];BOT=[false,true];B4=d.B.slice();M4P=FNM(d.P,B4);M4P[0]="Sen";M4N=[M4P[0]+" & "+M4P[2],M4P[1]+" & "+M4P[3]];
 stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll(".fly").forEach(e=>e.remove());music("game");$("menu").style.display="none";
 prevSc=[0,0,0];lr=-1;SH=[0,0,0];TK=[];RG.forEach(r=>{r.o=-1;r.cap=false;r.v=0;r.hp=0;r.ruin=-1;r.km=0;r.sh=0});elim=[false,false,false];bonus=[0,0,0];GOLD=0;sg="";
 ord=d.ord;renderOrd();oi=0;ph="setup";round=1;busy=true;asked=[];nasked=[];$("q").style.display="none";CURSEL=null;lastJ="";draw0()}
function mirrorInit(d){if(d.m4)return mirrorInit4(d);{const l=JLD();GCJ=l.map.includes(7)?1:0;GMJ={10:+l.map.includes(10),11:+l.map.includes(11),12:+l.map.includes(12),16:+l.map.includes(16),17:+l.map.includes(17)}}if(d.jk){GCJ=d.jk[7]?1:0;GMJ={10:+!!d.jk[10],11:+!!d.jk[11],12:+!!d.jk[12],16:+!!d.jk[16],17:+!!d.jk[17]}}window.GJK=null;window.GTP=null;GTRP=new Set(d.trp||[]);JMODE=null;KARM=0;DSEL=null;jsClose();CJ=0;OL.st=true;SUMD=null;GU=d.u||[null,null,null];if(d.mid){OL.mid=d.mid;mjoin(d.mid,GU)}GPM=d.pm;RPQ.length=0;const G=OL.G,g=i=>(i+G)%3;GID++;showBn(null);$("bar").innerHTML="";document.body.classList.remove("endd");document.querySelectorAll(".ovl,.atm,.atr,#pst").forEach(e=>e.remove());
 const LP_=(window.PMN&&window.PMN.length>=3)?window.PMN.slice():(window.__LPM||[0,1,2]);window.__LPM=LP_;window.PMN=null;COL=[0,1,2].map(i=>CL[LP_[i]]);CK=[0,1,2].map(i=>"brg"[LP_[i]]);window.rcApply&&rcApply();NM=[0,1,2].map(i=>i==0?"Sen":(/^Bot (Mavi|Kırmızı|Yeşil)(\s|$)/.test(d.nm[g(i)]||"")?"Bot "+CN[LP_[i]]:d.nm[g(i)]));BOT=[0,1,2].map(i=>d.bot[g(i)]);NM=NM.map((n,i)=>BOT[i]&&/^Bot (Mavi|Kırmızı|Yeşil)\b/.test(String(n))?"Bot "+CN[LP_[i]]:n);
 stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll(".fly").forEach(e=>e.remove());music("game");$("menu").style.display="none";
 prevSc=[0,0,0];lr=-1;SH=[0,0,0];TK=[];RG.forEach(r=>{r.o=-1;r.cap=false;r.v=0;r.hp=0;r.ruin=-1;r.km=0;r.sh=0});elim=[false,false,false];bonus=[0,0,0];GOLD=0;sg="";
 ord=d.ord;renderOrd();oi=0;ph="setup";round=1;busy=true;asked=[];nasked=[];$("q").style.display="none";CURSEL=null;lastJ="";draw0()}
function applySnap(d){const j=JSON.stringify(d);if(j===lastJ)return;lastJ=j;try{if(d.st&&d.st.length==3)window.STG=d.st}catch(e){__ce(e)}const old=RG.map(r=>r.o);
 if(d.turn!=0)cjHide();ph=d.ph;round=d.round;oi=d.oi;turn=d.turn;ord=d.ord;elim=d.elim;bonus=d.bonus;lr=d.lr;if(d.jk)window.GJK=d.jk;if(d.trp)window.GTP=d.trp;
 RG.forEach((r,k)=>{const x=d.R[k];r.o=x[0];r.cap=!!x[1];r.hp=x[2];r.v=x[3];r.ruin=x[4];r.km=x[5]?1:0;r.sh=x[6]?1:0});
 draw();RG.forEach((r,k)=>{if(r.o!=old[k]&&r.o>=0)P.filter(p=>p.rg==k).forEach(p=>{p.g.classList.remove("pop");void p.g.getBoundingClientRect();p.g.classList.add("pop")})});
 if(CURSEL&&!busy)hl(CURSEL)}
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
  catch(e){const m=String(e&&e.message||e);const t=m.includes("cok_fazla")?"Çok sık gönderdin. Biraz sonra tekrar dene.":m.includes("feedback")&&m.includes("not exist")||m.includes("schema cache")?"Geri bildirim henüz kurulmamış (supabase-v79.sql çalıştırılmamış).":"Gönderilemedi: "+m;const e2=$("er");if(e2)e2.textContent=t}},bk])}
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
 const b=shell("Oyuncu Listesi","Ayrıntı için oyuncuya dokun",`<input class="in" id="ps" placeholder="Ara: takma ad veya e-posta" autocomplete="off"><div class="pl" id="pl" style="overflow-y:auto;-webkit-overflow-scrolling:touch;touch-action:pan-y"><div class="pr2"><b>Yükleniyor…</b></div></div>${btn("‹","Geri")}`);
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
const wrap=(n,fn)=>{const o=window[n];window[n]=function(...a){if(OL.on&&!OL.g&&H&&H.started)fn(a);return o.apply(this,a)}};
["note","atkAnim","atkMark","castleFall","warStart","showEnd","jkBadge","goldAnim","duelCue"].forEach(n=>wrap(n,a=>ev(n,a)));wrap("timeUp",()=>RS().forEach(x=>{if(!OL.rem[x]||Object.values(PEND).some(p=>p&&p.slot===x))return;send(x,{t:"timeUp",a:[]})}));
{const o=window.sfx,SB=new Set(["take","baskent","savunma","elim","sira"]);window.sfx=function(t){if(OL.on&&!OL.g&&H&&H.started&&SB.has(t))ev("sfx",[t]);return o.apply(this,arguments)}}
return api})();

