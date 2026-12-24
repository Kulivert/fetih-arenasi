// ===== GİRİŞ EKRANI (v6.21) =====
// Oturumu olmayan oyuncu arayüze ulaşamaz: showMenu() oturum yoksa girAc()'ı çağırır. Sahne data/giris.js'te (üretimi tools/giris/).
// Adımlar (data-s): sec = Google / misafir, ad = misafir adı, yuk = bekleme. Ölçü birimi --m, stiller css/oyun.css sonunda.
const GR={e:null,r:[],b:0,oyn:0,z:null},
 GRK=RIC('<circle cx="12" cy="8" r="3.600"/><path d="M4.800 20c.4-4 3.300-6.200 7.200-6.200s6.800 2.200 7.200 6.200"/>'),
 GRH=t=>[...t].map((c,i)=>`<span style="--i:${i}">${c}</span>`).join(""),
 grLi=()=>`<p class="gr-t">Devam ederek <a href="${PRIVU}" target="_blank" rel="noopener">Gizlilik Politikası</a>’nı okuduğunu kabul edersin.</p>`,
 grEr=t=>{const x=$("er");if(x)x.textContent=t||""},
 grHe=()=>GR.e&&GR.e.querySelector(".gr-a");
const GRS={
 sec(){const G=gOn(),n=window.FA_SRV.__supa.guestSaved();return`<div class="gr-b">${G?`<button class="gr-g" id="gsb" type="button">${GLOGO}<span>Google ile Devam Et</span><i>${GC(15)}+100 altın</i></button>`:`<button class="gr-m gr-e" id="grp" type="button"><span>E-posta ile Giriş Yap</span></button>`}<button class="gr-m" id="grm" type="button"><u>${GRK}</u><span>${n?`${esc(n)} ile Devam Et`:"Misafir Olarak Oyna"}</span></button></div><div class="err" id="er" role="alert"></div>${grLi()}`},
 ad(){return`<form class="gr-f"><button class="gr-x" id="grx" type="button" aria-label="Geri">${RIC('<path d="m15 5-7 7 7 7"/>')}</button><b>Kullanıcı Adını Seç</b><div class="gr-r"><input class="in" id="nk" data-na="1" maxlength="14" autocomplete="off" placeholder="3-14 karakter" aria-label="Kullanıcı adı"><button class="gr-o" id="gro" type="submit"><span>Başla</span></button></div><div class="err" id="er" role="alert"></div><p>Misafir hesabı yalnızca bu cihazda açılır. Google'a bağlarsan her cihazdan girebilirsin.</p></form>`},
 yuk(){return`<div class="gr-w"><i></i><span>Giriş yapılıyor</span></div>`}};
function grAdim(s,msg){const a=grHe();if(!a)return;const SB=window.FA_SRV.__supa,e=GR.e;closeKb();e.dataset.s=s;e.classList.remove("kb");if(a.firstChild)a.classList.add("ac");a.innerHTML=`<div class="gr-i">${GRS[s]()}</div>`;if(msg)grEr(msg);bindKb(a);
 const on=(id,f)=>{const b=$(id);if(b)b.onclick=ev=>{ev.preventDefault();sfx("tikla");f()}},mes=v=>{a.classList.toggle("mes",!!v)};
 on("grx",()=>grAdim("sec"));
 on("gsb",async()=>{if(offNow())return grEr(NETMSG);const er=$("er");mes(1);try{sessionStorage.setItem("fa_gd",String(Date.now()))}catch(x){__ce(x)}try{await gGo(er,ok=>{if(ok)girTamam()})}finally{mes(0)}});
 on("grp",()=>{e.classList.add("gizli");supaLogin0(0).then(ok=>{e.classList.remove("gizli");if(ok)girTamam();else $("menu").style.display="none"})});
 on("grm",async()=>{if(offNow())return grEr(NETMSG);if(!SB.guestSaved())return grAdim("ad");mes(1);grEr("Bağlanıyor…");try{window.faSetRem(true);if(await SB.guestResume())return girTamam();grAdim("ad")}catch(x){__ce(x);grAdim(SB.guestSaved()?"sec":"ad",String(x&&x.message||x))}finally{mes(0)}});
 const f=a.querySelector("form");if(f)f.onsubmit=async ev=>{ev.preventDefault();if(a.classList.contains("mes"))return;const v=$("nk").value.trim();if(nkMsg(v))return grEr(nkMsg(v));if(window.nkBad(v))return grEr("Bu kullanıcı adı kullanılamaz.");
  if(offNow())return grEr(NETMSG);sfx("tikla");mes(1);try{document.activeElement.blur()}catch(x){__ce(x)}grEr("Hesabın hazırlanıyor…");window.faSetRem(true);
  try{egtIste(1);await SB.guestNew(v);girTamam()}catch(x){egtIste(0);mes(0);grEr(String(x&&x.message||x))}};
 if(f&&matchMedia("(pointer:fine)").matches)setTimeout(()=>{const x=$("nk");x&&x.focus()},60)}
function girAc(o){o=o||{};const m=$("menu");if(GR.e){if(o.msg)grEr(o.msg);return}GR.b=0;closeKb();gOff();if(m){m.style.display="none";m.className="";m.innerHTML=""}
 let bk=0;try{bk=/access_token=|[?&]code=/.test(location.hash+location.search)||Date.now()-(+sessionStorage.getItem("fa_gd")||0)<9e4;sessionStorage.removeItem("fa_gd")}catch(x){__ce(x)}
 const e=document.createElement("div"),W=k=>"data:image/webp;base64,"+IM3[k][0].split(",").pop();e.id="gir";if(GR.oyn||window.__gqo)e.className="hiz";GR.oyn=1;
 e.innerHTML=`<div class="gr-n" aria-hidden="true"><div class="gr-s"><img class="gr-z" alt=""><i class="gr-h"></i>${[["g",50,57.2,8.6],["b",13.09,64.62,12],["r",85.99,63.2,12]].map(([k,x,y,w],i)=>`<i class="gr-k k${i}" style="--x:${x}%;--y:${y}%;--w:${w}%"><u></u><img alt="" src="${W(k)}"></i>`).join("")}</div><img class="gr-c c1" alt="" src="${ANZ.b0}"><img class="gr-c c2" alt="" src="${ANZ.b1}"><div class="gr-p">${"<i></i>".repeat(9)}</div><div class="gr-d"></div></div>
<div class="gr-l"><svg viewBox="-34 -34 68 68" aria-hidden="true">${GCD}${GCI.kilic}</svg><h1 aria-label="Fetih Arenası"><b aria-hidden="true">${GRH("FETİH")}</b> <b aria-hidden="true">${GRH("ARENASI")}</b></h1><hr></div><div class="gr-a"></div><div class="mver">${document.title.replace(/^.*[–-]\s*/,"")}</div>`;
 const kb=v=>{if(matchMedia("(pointer:coarse)").matches)e.classList.toggle("kb",v)};let kt=0;e.addEventListener("focusin",ev=>{if(ev.target.matches("input")){clearTimeout(kt);kb(true)}});e.addEventListener("focusout",()=>{clearTimeout(kt);kt=setTimeout(()=>kb(false),180)});
 document.body.appendChild(e);GR.e=e;const z=e.querySelector(".gr-z"),koy=u=>{z.onload=()=>e.classList.add("hz");z.src=u};if(GR.z)koy(GR.z);else window.FA_get("giris",D=>{GR.z=GR.z||anB(D.z);if(GR.e===e)koy(GR.z)});
 girFilm();grAdim(bk?"yuk":"sec",o.msg);if(bk)setTimeout(()=>{if(GR.e===e&&e.dataset.s=="yuk"&&!GR.b&&!$("gacv"))grAdim("sec")},9000);
 document.documentElement.classList.add("rdy");music("menu");setTimeout(chkUpd,300);setTimeout(()=>{if(GR.e===e)try{gqOto()}catch(x){__ce(x)}},4200)}
window.girAc=girAc;
// oturum açıldı ve ad tamam: hazırlıkları bitir, ilk hesapta eğitime, değilse menüye geç
async function girTamam(){const e=GR.e;if(!e||GR.b)return;GR.b=1;grAdim("yuk");const bek=(p,t)=>Promise.race([p,new Promise(r=>setTimeout(r,t))]);
 try{await bek((async()=>{const us=await window.FA_SRV.use("user"),v=await us.me();localStorage.setItem("fa_adm",v&&v.isOwner?"1":"");localStorage.setItem("fa_bkok",v&&v.isOwner?"1":"")})(),4000);await bek(window.lkPre(window.__au),1500)}catch(x){__ce(x)}
 const q=GR.r;GR.r=[];const v=q.length?null:await girHaz();GR.e=null;if(q.length)q.forEach(f=>f(true));else if(egtLazim())egtAc(1);else showMenu();
 if(v&&girUc(e,v))return;e.classList.add("son");setTimeout(()=>e.remove(),750)}
// Girişten menüye uçuş (GRU=0 kapatır): gün doğumundaki sahneden öğlendeki menü sahnesine giden kısa film. Filmin ilk ve son karesi iki sahneyle birebir aynıdır (üretimi tools/gecis/).
// Yalnızca giriş yapınca oynar. Film inmediyse, oynatılamıyorsa ya da düşük grafikte yumuşak solma kullanılır.
const GRU=1;
function girFilm(){if(!GRU||GR.f||document.body.matches(".low,.eco,.lite")||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
 GR.f=new Promise(r=>{setTimeout(()=>window.FA_get("gecis",D=>{const v=document.createElement("video");v.muted=v.defaultMuted=v.playsInline=true;["muted","playsinline","disablepictureinpicture","disableremoteplayback"].forEach(k=>v.setAttribute(k,""));v.preload="auto";v.onerror=()=>r(null);v.onloadeddata=()=>r(v);v.className="gr-v";
  v.src=URL.createObjectURL(new Blob([Uint8Array.from(atob(D.m),c=>c.charCodeAt(0))],{type:"video/mp4"}));v.load();setTimeout(()=>r(v),2500)}),900)})}
// filmi başlatmayı dener; gerçekten oynamaya başlarsa öğeyi, olmazsa null verir
async function girHaz(){if(!GR.f||document.body.matches(".low,.eco,.lite"))return null;const v=await Promise.race([GR.f,new Promise(r=>setTimeout(()=>r(null),1600))]);if(!v)return null;
 try{v.currentTime=0;await Promise.race([v.play(),new Promise((_,r)=>setTimeout(()=>r(0),900))]);v.pause();v.currentTime=0;return v}catch(x){return null}}
// uçuş: film #gir içinde oynar, menü onun üstünde durur (body.gruc); menünün sahnesi gizlidir, düğmeleri iniş sırasında yerine oturur (body.gru2)
function girUc(e,v){const B=document.body.classList,m=$("menu"),s=m.querySelector(".anm-s"),g=e.querySelector(".gr-s"),t=m.querySelector(".mtt"),l=e.querySelector(".gr-l"),h=l&&l.querySelector("h1");if(!s||!g||!g.offsetWidth)return false;
 g.appendChild(v);let bit=0;const S=Math.max(1.5,v.duration||3),son=()=>{if(bit)return;bit=1;clearInterval(z);$("menu").classList.add("noan");B.add("gru2","gru3");setTimeout(()=>{e.remove();B.remove("gruc","gru2","gru3");B.add("gruw");setTimeout(()=>B.remove("gruw"),900);try{URL.revokeObjectURL(v.src)}catch(x){__ce(x)}GR.f=null},480)};
 B.add("gruc");e.style.setProperty("--ucs",S+"s");const k=s.offsetWidth/g.offsetWidth;
 const git=()=>{if(git.b)return;git.b=1;e.classList.add("uc");g.style.transform=`translate(${s.offsetLeft-g.offsetLeft}px,${s.offsetTop-g.offsetTop}px) scale(${k})`;setTimeout(()=>B.contains("gruc")&&B.add("gru2"),(S-1.05)*1000);
  if(h&&t&&t.offsetWidth){const q=parseFloat(getComputedStyle(t).fontSize)/parseFloat(getComputedStyle(h).fontSize),y=t.offsetParent.offsetTop+t.offsetTop+t.offsetHeight/2,b=h.offsetTop+h.offsetHeight/2;l.style.transform=`translateY(${y-l.offsetTop-q*b}px) scale(${q})`}else l.style.opacity=0};
 // ilk film karesi ekrana geldiğinde görünür olsun: önce sahne, sonra uçuş (yanıp sönme olmaz)
 v.onended=son;v.onerror=son;const z=setInterval(()=>{if(!git.b&&v.currentTime>0)git();if(v.currentTime>S-.06)son()},40);setTimeout(son,S*1000+1500);e.addEventListener("click",()=>{if(git.b)son()});
 v.play().then(()=>{if(v.requestVideoFrameCallback)v.requestVideoFrameCallback(git)}).catch(son);return true}
// eski çağrılar: giriş isteyen her yer aynı ekranı açar
function supaLogin(){return new Promise(r=>{GR.r.push(r);girAc()})}
function needLogin0(){if(window.girVar()){tstShow(NETMSG,2600);return Promise.resolve(false)}return supaLogin()}
