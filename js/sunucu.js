(function(){
/* Ağ kapısı. Arka plan yoklamaları (LOOP ve zamanlayıcılar) agAcik() ile sorar: sayfa gizliyken, internet yokken ve art arda hatadan sonra (15 sn'den 5 dk'ya katlanan bekleme) istek gitmez.
   Kullanıcının başlattığı istekler kapıya takılmaz. tek(): aynı anda istenen aynı okuma tek istek olur; 8 sn'dir yanıt gelmediyse yenisi açılır, bir yazma bitince süren okumalar paylaşılmaz (eski veri dönmesin). */
const AG={n:0,t:0};
const agSon=iyi=>{if(iyi){AG.n=0;AG.t=0}else{AG.n++;AG.t=Date.now()+Math.min(3e5,15e3*Math.pow(2,AG.n-1))}};
window.agAcik=()=>!document.hidden&&navigator.onLine!==false&&Date.now()>=AG.t;
window.addEventListener("online",()=>{AG.n=0;AG.t=0});
if(window.FA_SRV)return;
const URL_="https://qggjowbuskkzjghblkwh.supabase.co",KEY="sb_publishable_1b_MbIV0D2BtF6WMCRyMGw_mDVtu81R";
const remOn=()=>{try{return localStorage.getItem("fa_rem")!=="0"}catch(e){return true}};
const FAST={getItem:k=>{try{const a=localStorage.getItem(k),c=sessionStorage.getItem(k);return remOn()?(a!=null?a:c):(c!=null?c:a)}catch(e){return null}},setItem:(k,v)=>{try{if(remOn()){localStorage.setItem(k,v);sessionStorage.removeItem(k)}else{sessionStorage.setItem(k,v);localStorage.removeItem(k)}}catch(e){__ce(e)}},removeItem:k=>{try{localStorage.removeItem(k)}catch(e){__ce(e)}try{sessionStorage.removeItem(k)}catch(e){__ce(e)}}};
const GCID="627548957052-g89p14r7ols6kq17o1gmecfobnbme9cr.apps.googleusercontent.com";
/* Google'dan dönüşte kendiliğinden güncelleme araya girmesin (updZaman) */
if(/[?&#](code|access_token|error|error_code)=/.test(location.href))window.__gdn=1;
let OAE=(()=>{try{const h=new URLSearchParams(location.hash.slice(1)),q=new URLSearchParams(location.search),g=q.get("gg");if(g==="1")localStorage.setItem("fa_gg","1");else if(g==="0")localStorage.removeItem("fa_gg");const c=h.get("error_code")||q.get("error_code")||h.get("error")||q.get("error");if(!c&&g==null)return null;history.replaceState(null,"",location.pathname+(c?"":location.hash));return c?{c,d:h.get("error_description")||q.get("error_description")||""}:null}catch(e){return null}})();
window.__faST=FAST;window.faSetRem=v=>{try{localStorage.setItem("fa_rem",v?"1":"0")}catch(e){__ce(e)}};
let sb=null;
let TEK={};const OKUR=/\/rpc\/(my_(stats|pid|friends|blocks|wallet|xp)|get_(looks|levels)|shop_state|friend_board|is_admin|touch_seen|nick_free|season_board|player_(info|card)|oda_nabiz|es_ara)\b/;
const agFetch=async(u,o)=>{const yaz=!!(o&&o.method&&o.method!=="GET"&&o.method!=="HEAD")&&!OKUR.test(String(u&&u.url||u));try{const r=await fetch(u,o);agSon(r.status<500&&r.status!==429);if((r.status===429||r.status>=500)&&/\/token\?grant_type=refresh_token/.test(String(u&&u.url||u)))throw new TypeError("Failed to fetch");/* geçici sunucu hatası oturumu kapatmasın: kitaplık bunu ağ hatası sayıp yeniden dener */return r}catch(e){if(!(o&&o.signal&&o.signal.aborted))agSon(false);throw e}finally{if(yaz)TEK={}}};
const tek=(k,f)=>{const o=TEK[k],z=Date.now();if(o&&z-o.z<8000)return o.p;const n={z,p:f()};TEK[k]=n;const s=()=>{if(TEK[k]===n)delete TEK[k]};n.p.then(s,s);return n.p};
// oturum işleri sırayla yürür (kitaplık 2.121 bunu kendiliğinden yapmıyor): çıkış sırasında yarım kalan bir kayıt, kapatılan oturumu geri yazmasın
const OKL=(n,t,f)=>navigator.locks&&window.supabase.navigatorLock?window.supabase.navigatorLock(n,t,f):f();
// yenilenemeyen oturumu kitaplık 60 sn boyunca yeniden denemez; 1 sn sonra denensin, bağlantı gelince oyuncu beklemesin
const OYB=a=>{const h=a.lastRefreshFailure;if(h&&h.expiresAt-Date.now()<59e3)a.lastRefreshFailure=null};
const cli=()=>{if(sb){OYB(sb.auth);return sb}if(!window.supabase||!window.supabase.createClient)throw new Error("Sunucu kitaplığı yüklenemedi. İnternet bağlantını kontrol edip tekrar dene.");sb=window.supabase.createClient(URL_,KEY,{auth:{storage:FAST,persistSession:true,autoRefreshToken:true,detectSessionInUrl:true,lock:OKL,lockAcquireTimeout:-1},realtime:{heartbeatIntervalMs:15000,timeout:15000},db:{retry:false},global:{fetch:agFetch}});try{sb.auth.onAuthStateChange((ev,ses)=>{if(ev==="SIGNED_OUT")dustu();const u=ses&&ses.user?ses.user.id:null;if(window.__au!==undefined&&window.__au!==u){try{window.walReset&&window.walReset()}catch(e){__ce(e)}}const nw=u&&window.__au!==u;window.__au=u;if(nw)window.setTimeout(()=>window.lkPre&&window.lkPre(u),0)})}catch(e){__ce(e)}return sb};
const ok=r=>{if(r&&r.error)throw netErr(r.error)?new Error(NETMSG):r.error;return r?r.data:null};
const sess=async()=>{const r=await cli().auth.getSession();return r&&r.data&&r.data.session||null};
window.setTimeout(async()=>{try{if(localStorage.getItem("fa_rem")==="0"){const s=await sess();if(!s){localStorage.removeItem("fa_nick");localStorage.setItem("fa_adm","");window.acctDraw&&acctDraw()}}}catch(e){__ce(e)}},900);
const uid=async()=>{const s=await sess();if(!s)throw new Error("Giriş yapılmamış");return s.user.id};
const tr=m=>{m=String(m||"");if(netErr(m))return NETMSG;const t={"Invalid login credentials":"E-posta veya şifre yanlış.","Email not confirmed":"E-postanı doğrulaman gerekiyor. Gelen kutundaki bağlantıya tıkla.","User already registered":"Bu e-posta zaten kayıtlı. Giriş yapmayı dene.","Password should be at least 6 characters":"Şifre en az 6 karakter olmalı.","New password should be different":"Yeni şifre eskisinden farklı olmalı.","Unable to validate email address: invalid format":"E-posta adresi geçersiz.","Token has expired or is invalid":"Kod yanlış veya süresi dolmuş.","Failed to fetch":NETMSG,"Token has expired":"Kodun süresi dolmuş. Yeni kod iste.","Signups not allowed":"Yeni kayıtlar şu an kapalı.","Email address":"E-posta adresi geçersiz veya kullanılamıyor.","Error sending":"E-posta gönderilemedi. Biraz sonra tekrar dene."};for(const k in t)if(m.includes(k))return t[k];const w=m.match(/after (\d+) seconds?/i);if(w)return"Güvenlik nedeniyle yeni istek için "+w[1]+" saniye beklemelisin.";
 if(/email rate limit|rate limit|too many requests|over_.*rate/i.test(m))return"Kısa sürede çok fazla e-posta istedin. Birkaç dakika bekleyip tekrar dene.";return m};
const FE={misafir_yasak:"Misafir hesabıyla arkadaş eklenemez. Önce hesabını Google'a bağla.",bulunamadi:"Bu kullanıcı adıyla oyuncu bulunamadı.",kendin:"Kendini ekleyemezsin.",zaten:"Zaten arkadaşsınız.",bekliyor:"İstek zaten gönderilmiş, yanıt bekleniyor.",cok_fazla:"Çok fazla istek gönderdin. Biraz sonra tekrar dene.",engelli:"Bu oyuncuyu engelledin. İstek göndermek için önce Ayarlar > Engellenenler bölümünden engeli kaldır.",giris:"Giriş yapman gerekir.",nick_alinmis:"Bu kullanıcı adı alınmış. Başka bir ad dene.",nick_kisa:"Kullanıcı adı en az 3 karakter olmalı.",nick_uzun:"Kullanıcı adı en fazla 14 karakter olmalı.",nick_ayni:"Bu zaten senin kullanıcı adın.",nick_gecersiz:"Bu kullanıcı adı alınamaz.",nick_fiyat:"Fiyat güncellendi. Tekrar dene.",misafir_ad:"Misafir hesabında kullanıcı adı değiştirilemez. Google'a bağlarsan değiştirebilirsin."};
const fe=e=>{if(netErr(e))return new Error(NETMSG);const m=String(e&&e.message||e||"");for(const k in FE)if(m.indexOf(k)>=0)return new Error(FE[k]);if(/function|schema cache|not find|404/i.test(m)){console.error("sunucu:",m);return new Error("Bu özellik şu an kullanılamıyor. Biraz sonra tekrar dene.")};return new Error(m)};
const nk=u=>{try{const v=(u.user_metadata&&u.user_metadata.nick)||(gHas(u)?"":String(u.email||"").split("@")[0]);if(v)localStorage.setItem("fa_nick",v);else localStorage.removeItem("fa_nick")}catch(e){__ce(e)}};
// oyuncunun isteğiyle kapanan oturum; bunun dışında kapanan oturum sunucudan düşmüştür (misafir kendiliğinden yeniden girer, diğerleri giriş ekranında nedenini görür)
const cikti=()=>{try{localStorage.setItem("fa_cik",String(Date.now()));sessionStorage.removeItem("fa_gd")}catch(e){__ce(e)}},dustu=()=>{try{if(Date.now()-(+localStorage.getItem("fa_cik")||0)<15e3)return}catch(e){__ce(e)}__ce(new Error("oturum sunucuda kapandı"));window.__otk=1;if(gSv())window.setTimeout(()=>SB.guestResume().then(()=>{window.__otk=0}).catch(e=>__ce(e)),0)};
const wipe=()=>{try{["fa_nick","fa_sess","fa_look","fa_wal"].forEach(k=>localStorage.removeItem(k));localStorage.setItem("fa_adm","")}catch(e){__ce(e)}try{window.walReset&&window.walReset()}catch(e){__ce(e)}try{window.meReset&&window.meReset()}catch(e){__ce(e)}};
const GDOM="@misafir.fetiharenasi.app",gEm=n=>"m-"+[...new TextEncoder().encode(String(n).trim().toLocaleLowerCase("tr"))].map(b=>b.toString(16).padStart(2,"0")).join("")+GDOM;
const GK="fa_guest",gSv=()=>{try{const o=JSON.parse(localStorage.getItem(GK)||"null");return o&&typeof o.n==="string"&&typeof o.p==="string"?o:null}catch(e){return null}},gSvSet=o=>{try{o?localStorage.setItem(GK,JSON.stringify(o)):localStorage.removeItem(GK)}catch(e){__ce(e)}},gRnd=()=>{const a=new Uint8Array(24);crypto.getRandomValues(a);return[...a].map(b=>b.toString(16).padStart(2,"0")).join("")};
const gId=u=>(u&&Array.isArray(u.identities)&&u.identities.find(i=>i.provider==="google"))||null;
const gHas=u=>!!u&&(!!gId(u)||!!(u.app_metadata&&Array.isArray(u.app_metadata.providers)&&u.app_metadata.providers.includes("google")));
const gNat=()=>!!(window.FetihNative&&typeof window.FetihNative.gsi==="function");
const gMode=()=>{if(!GCID)return false;try{return localStorage.getItem("fa_gg")==="1"||(localStorage.getItem("fa_gm")??"1")==="1"}catch(e){return false}};
// fetiharenasi.com/oyna sayfası oyunu çerçevede gösterir; Google çerçeve içinde açılmadığı için yönlendirme üst pencerede yapılır
const gTop=()=>{try{return window.top!==window&&window.top.__faZ?window.top.location:null}catch(e){return null}};
const gRet=()=>{const t=gTop()||location;return t.origin+t.pathname};
const gNonce=()=>btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(24)))).replace(/[^A-Za-z0-9]/g,"");
let GW=null;window.faGsi=(st,v)=>{const w=GW;GW=null;if(w)w(st,v)};
let GL=null;const gStand=()=>{try{return navigator.standalone===true||matchMedia("(display-mode: standalone)").matches}catch(e){return false}};
const gLoad=()=>GL||(GL=new Promise(res=>{if(window.google&&window.google.accounts&&window.google.accounts.id)return res(true);const sc=document.createElement("script"),tm=setTimeout(()=>{GL=null;res(false)},8000);sc.src="https://accounts.google.com/gsi/client";sc.async=true;sc.onload=()=>{clearTimeout(tm);res(!!(window.google&&window.google.accounts&&window.google.accounts.id))};sc.onerror=()=>{clearTimeout(tm);GL=null;sc.remove();res(false)};document.head.appendChild(sc)}));
const gWebOk=async()=>!window.FetihNative&&await gLoad();
const gHex=async n=>{const d=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(n));return Array.from(new Uint8Array(d)).map(b=>b.toString(16).padStart(2,"0")).join("")};
let GP=null,GWN="";
const gCard='<div class="cfb"><b>Google ile Devam Et</b><p>Hesabını seçmek için aşağıdaki düğmeye bas.</p><div id="gwbox" style="display:flex;justify-content:center;min-height:44px;margin:6px 0 10px"></div><div class="tbn"><button class="sk" type="button">Vazgeç</button></div>'+'<button class="gyd" type="button" style="display:none;margin:12px auto 0;padding:8px 12px;background:none;border:0;color:#9db6d3;font:inherit;font-size:12px;text-decoration:underline;opacity:0;pointer-events:none;transition:opacity .4s">Açılmadı mı? Başka yolla devam et</button></div>';
const gPrep=async()=>{if(GP||!gMode()||window.FetihNative||!(await gLoad())||GP)return;
 const n=gNonce(),h=await gHex(n);if(GP)return;
 const e=document.createElement("div");e.className="gwc";e.style.cssText="position:fixed;left:-9999px;top:0;width:320px;visibility:hidden;pointer-events:none";e.innerHTML=gCard;document.body.appendChild(e);
 const P={e,n,cb:null};GP=P;
 try{window.google.accounts.id.initialize({client_id:GCID,nonce:h,ux_mode:"popup",auto_select:false,cancel_on_tap_outside:false,callback:r=>{const f=P.cb;if(f)f(r&&r.credential||null)}});window.google.accounts.id.renderButton(e.querySelector("#gwbox"),{type:"standard",theme:"outline",size:"large",text:"continue_with",shape:"pill",width:260,locale:"tr"})}catch(x){e.remove();if(GP===P)GP=null}};
const gWebTok=async()=>{if(GP&&GP.cb)GP.cb(null);if(!GP)await gPrep();const P=GP;if(!P)throw new Error("Google penceresi hazırlanamadı.");GP=null;
 return new Promise(res=>{const e=P.e;let dn=0;const end=v=>{if(dn)return;dn=1;P.cb=null;e.remove();GWN=P.n;setTimeout(gPrep,400);res(v)};P.cb=end;
  e.querySelector(".sk").onclick=()=>end(null);
  const x=e.querySelector("#gwbox");x.style.pointerEvents="none";setTimeout(()=>{if(!dn)x.style.pointerEvents=""},700);
  const yd=e.querySelector(".gyd");if(gStand()){yd.style.display="block";yd.onclick=()=>end("yedek");const sh=setTimeout(()=>{if(!dn){yd.style.opacity=".85";yd.style.pointerEvents="auto"}},5000),hd=()=>{clearTimeout(sh);yd.style.opacity="0";yd.style.pointerEvents="none"};window.addEventListener("blur",hd,{once:true});document.addEventListener("visibilitychange",()=>{if(document.hidden)hd()},{once:true})}
  e.className="cfm gwc";e.style.cssText=""})};
const gTok0=n=>new Promise((res,rej)=>{if(GW)GW("iptal","");GW=(st,v)=>st==="ok"?res(v):st==="iptal"?res(null):rej(new Error(st==="yok"?"Bu telefonda Google hesabı yok. Telefonun ayarlarından bir Google hesabı ekleyip tekrar dene.":"Google ile giriş yapılamadı ("+v+")."));try{window.FetihNative.gsi(GCID,n)}catch(e){GW=null;rej(e)}});
const gRedir=async l=>{const o={provider:"google",options:{redirectTo:gRet(),queryParams:{prompt:"select_account"}}},t=gTop();if(t)o.options.skipBrowserRedirect=true;const r=l?await cli().auth.linkIdentity(o):await cli().auth.signInWithOAuth(o);if(r.error)throw new Error(gErr(r.error));if(t)t.assign(r.data.url);return"git"};
const gTok=n=>gNat()?gTok0(n):gWebTok(n);
const gErr=e=>{const m=String((e&&(e.msg||e.message||e.error_description||e.error))||e||""),c=String(e&&(e.error_code||e.code)||"")+" "+m;
 if(/identity_already_exists|already linked/i.test(c))return"Bu Google hesabı başka bir oyun hesabına bağlı. O hesapla girmek için çıkış yapıp Google ile devam et.";
 if(/manual_linking_disabled|manual linking/i.test(c))return"Google'a bağlama sunucuda henüz açılmadı.";
 if(/provider_disabled|not enabled|unsupported provider/i.test(c))return"Google ile giriş sunucuda henüz açılmadı.";
 if(/email_exists|email address already|already registered/i.test(c))return"Bu Google e-postası başka bir oyun hesabında kayıtlı. Destek için Geri Bildirim ekranını kullan.";
 if(/access_denied/i.test(c))return"";
 if(/audience|client_id|nonce/i.test(c))return"Google doğrulaması tutmadı. Tekrar dene.";
 return tr(m)||"Google ile işlem tamamlanamadı."};
const gOut=()=>{try{if(window.FetihNative&&typeof window.FetihNative.gsOut==="function")window.FetihNative.gsOut()}catch(e){__ce(e)}};
const GUPD="Google ile giriş için uygulamayı güncellemen gerekiyor.";
const SB={
 session:sess,
 async syncGet(){const r=await cli().auth.getUser();const u=r&&r.data&&r.data.user;return(u&&u.user_metadata&&u.user_metadata.fa)||null},
 async syncSet(o){const r=await cli().auth.updateUser({data:{fa:o}});if(r.error)throw new Error(r.error.message)},
 isGuestEmail(e){return String(e||"").endsWith(GDOM)},
 guestSaved(){const o=gSv();return o?o.n:""},
 guestOwn(u){const o=gSv();return!!(u&&o&&String(u.email||"")===gEm(o.n))},
 guestForget(){gSvSet(null)},
 async guestNew(n){const p=gRnd(),old=gSv();gSvSet({n:String(n).trim(),p});try{await SB.guestSignUp(n,p)}catch(e){gSvSet(old);throw e}return true},
 async guestResume(){const o=gSv();if(!o)return false;try{await SB.guestSignIn(o.n,o.p);return true}catch(e){if(/yanlış/i.test(String(e&&e.message||e)))gSvSet(null);throw e}},
 gMode,gHas,gNat,gPrep,
 gPic(u){const i=gId(u),d=(i&&i.identity_data)||{},m=(u&&u.user_metadata)||{};const p=String(d.picture||d.avatar_url||m.picture||m.avatar_url||"");return/^https:\/\/[a-z0-9-]+\.googleusercontent\.com\//i.test(p)?p:""},
 gEmail(u){const i=gId(u);return String((i&&i.identity_data&&i.identity_data.email)||"")},
 oauthErr(){const o=OAE;OAE=null;return o?{c:o.c,m:o.c==="otp_expired"?"Bağlantının süresi dolmuş.":gErr({error_code:o.c,message:o.d})}:null},
 async metaSet(o){const r=await cli().auth.updateUser({data:o});if(r.error)throw new Error(r.error.message)},
 async googleIn(){if(!GCID)throw new Error("Google ile giriş henüz açılmadı.");
  if(!gNat()&&window.FetihNative)throw new Error(GUPD);
  if(!gNat()&&!(await gWebOk())){return await gRedir()}
  let n=gNonce();const t=await gTok(n);if(!t)return false;if(t==="yedek")return await gRedir();if(!gNat())n=GWN;
  const r=await cli().auth.signInWithIdToken({provider:"google",token:t,nonce:n});if(r.error)throw new Error(gErr(r.error));nk(r.data.user);return true},
 async googleLink(){const s=await sess();if(!s)throw new Error("Giriş yapılmamış");if(!GCID)throw new Error("Google ile giriş henüz açılmadı.");
  if(!gNat()&&window.FetihNative)throw new Error(GUPD);
  if(!gNat()&&!(await gWebOk())){return await gRedir(1)}
  let n=gNonce();const t=await gTok(n);if(!t)return false;if(t==="yedek")return await gRedir(1);if(!gNat())n=GWN;let f=null,j={};
  try{f=await fetch(URL_+"/auth/v1/token?grant_type=id_token",{method:"POST",headers:{apikey:KEY,Authorization:"Bearer "+s.access_token,"Content-Type":"application/json"},body:JSON.stringify({provider:"google",id_token:t,nonce:n,link_identity:true})});j=await f.json().catch(()=>({}))}catch(e){throw new Error(tr("Failed to fetch"))}
  if(!f.ok||!j.access_token)throw new Error(gErr(j)||"Google'a bağlanamadı.");
  const r=await cli().auth.setSession({access_token:j.access_token,refresh_token:j.refresh_token});if(r.error)throw new Error(gErr(r.error));return true},
 async googleCheck(){const s=await sess(),gi=gId(s&&s.user);if(!gi)throw new Error("Hesap Google'a bağlı değil.");const t=await gTok(gNonce());if(!t)return false;
  let p={};try{p=JSON.parse(decodeURIComponent(escape(atob(t.split(".")[1].replace(/-/g,"+").replace(/_/g,"/")))))}catch(e){__ce(e)}
  if(!p.sub||String(p.sub)!==String((gi.identity_data&&gi.identity_data.sub)||gi.provider_id||gi.id||""))throw new Error("Bu hesaba bağlı Google hesabını seçmelisin.");return true},
 async guestSignIn(n,p){try{return await SB.signIn(gEm(n),p)}catch(e){const m=String(e&&e.message||e);throw new Error(/yanlış/i.test(m)?"Kullanıcı adı veya şifre yanlış.":m)}},
 async guestSignUp(n,p){let r;try{r=await cli().functions.invoke("misafir-kayit",{body:{nick:String(n).trim(),password:p}})}catch(e){throw new Error("Misafir kaydı şu an yapılamıyor. İnternet bağlantını kontrol edip tekrar dene.")}
  if(r.error){let m="",st=0,raw="";try{st=r.error.context&&r.error.context.status||0;raw=await r.error.context.text();const j=JSON.parse(raw);m=j&&j.error}catch(e){__ce(e)}if(!m){if(st==401||/jwt/i.test(raw))m="Misafir kaydı yapılamadı (sunucu ayarı: fonksiyonda “Verify JWT” kapalı olmalı).";else if(st==404||/not found/i.test(raw))m="Misafir kaydı yapılamadı (sunucuda “misafir-kayit” fonksiyonu bulunamadı).";else if(/Failed to send|FunctionsFetchError|FunctionsRelayError/i.test(String(r.error.name)+" "+String(r.error.message)))m="Misafir kaydı yapılamadı (sunucuya ulaşılamadı).";else m="Misafir kaydı yapılamadı (hata kodu: "+(st||"?")+").";}throw new Error(m)}
  if(r.data&&r.data.error)throw new Error(r.data.error);return SB.guestSignIn(n,p)},
 async msgSend(uids,t){const rows=[...new Set(uids)].filter(Boolean).map(u=>({uid:u,msg:String(t).slice(0,500)}));if(!rows.length)return;ok(await cli().from("dev_msgs").insert(rows))},
 async msgMine(){const s=await sess();if(!s)return[];const r=await cli().from("dev_msgs").select("id,msg,created_at").eq("uid",s.user.id).order("created_at");return r.error?[]:(r.data||[])},
 async msgDone(ids){if(ids&&ids.length)await cli().from("dev_msgs").delete().in("id",ids)},
 async signIn(e,p){const r=await cli().auth.signInWithPassword({email:e,password:p});if(r.error)throw new Error(tr(r.error.message));try{nk(r.data.user);const i=await info(r.data.user.id);if(i&&i.nick)localStorage.setItem("fa_nick",i.nick)}catch(e){__ce(e)}return true},
 // ad değiştirme ücretlidir; ad ve altın sunucuda birlikte yazılır
 async nickChange(n,expect){const r=await cli().rpc("change_nick",{n:String(n||""),expect});if(r.error){if(/schema cache|could not find/i.test(r.error.message||""))throw new Error("Kullanıcı adı değiştirme kısa süreliğine kapalı. Biraz sonra tekrar dene.");throw fe(r.error)}return r.data},
 async nickFree(n){try{const r=await cli().rpc("nick_free",{n:String(n||"")});if(r.error)return true;return r.data!==false}catch(e){return true}},
 async reset(e){const r=await cli().auth.resetPasswordForEmail(e);if(r.error)throw new Error(tr(r.error.message));return true},
 async verifyCode(e,t){const r=await cli().auth.verifyOtp({email:e,token:String(t).trim(),type:"recovery"});if(r.error)throw new Error(tr(r.error.message));return true},
 async setPassword(pw){const r=await cli().auth.updateUser({password:pw});if(r.error)throw new Error(tr(r.error.message));return true},
 async deleteAccount(){cikti();const r=await cli().rpc("delete_my_account");if(r.error){const m=String(r.error.message||"");throw new Error(/function|schema cache|not find|404/i.test(m)?(console.error("hesap silme:",m),"Hesap şu an silinemiyor. Biraz sonra tekrar dene."):"Hesap silinemedi: "+m)}try{await cli().auth.signOut()}catch(e){__ce(e)}gSvSet(null);gOut();wipe();try{localStorage.removeItem("fa_lkc")}catch(e){__ce(e)}return true},
 async signOut(){cikti();try{const k=JSON.parse(localStorage.getItem("fa_blk")||"null");localStorage.removeItem("fa_blk");/* çıkılan hesabın bildirimi bu telefona gelmesin */if(k&&k.k)await Promise.race([SB.bildirimSil(k.k),new Promise(r=>window.setTimeout(r,2500))])}catch(e){__ce(e)}try{await cli().auth.signOut({scope:"local"})/* yalnızca bu cihaz: aynı hesabın öbür cihazdaki oyunu kapanmasın */}catch(e){__ce(e)}gOut();wipe()},
 friends(){return tek("friends",async()=>{const r=await cli().rpc("my_friends");if(r.error)throw fe(r.error);return(r.data||[]).map(x=>({id:x.id,nick:x.nick,rel:x.rel,last:x.last_seen?Date.parse(x.last_seen):0,srv:Date.parse(x.srv)||Date.now()}))})},
 async yilHediye(al){const r=await cli().rpc("yil_hediyesi",{al});if(r.error)throw fe(r.error);return r.data},
 async bildirimKayit(t,h){const r=await cli().rpc("bildirim_kayit",{p_token:t,p_hatir:h});if(r.error)throw fe(r.error);return r.data},
 async bildirimSil(t){try{await cli().rpc("bildirim_sil",{p_token:t})}catch(e){__ce(e)}},
 async googleBonus(){try{const r=await cli().rpc("claim_google_bonus");return r.error?null:r.data}catch(e){return null}},
 async myPid(){try{const r=await cli().rpc("my_pid");if(r.error)return"";return/^[A-Z0-9]{7}$/.test(String(r.data||""))?String(r.data):""}catch(e){return""}},
 async friendAdd(n){{const s=await sess();if(s&&s.user&&SB.isGuestEmail(s.user.email)&&!gHas(s.user))throw new Error(FE.misafir_yasak)}const r=await cli().rpc("friend_request",{n:String(n||"")});if(r.error)throw fe(r.error);return r.data},
 async friendRespond(u,okk){const r=await cli().rpc("friend_respond",{u,ok:!!okk});if(r.error)throw fe(r.error)},
 async reportMatch4(mid,ids,gone){const r=await cli().rpc("report_match4",{mid,ids,gone:gone||[]});if(r.error)throw fe(r.error);return r.data},
 async reportMatch(mid,ids,gone){const r=await cli().rpc("report_match",{mid,ids,gone:gone||[]});if(r.error)throw fe(r.error);return r.data},
 async matchResult(mid){const r=await cli().rpc("match_result",{mid});if(r.error)throw fe(r.error);return r.data},
 async matchJoin(mid,ids){const r=await cli().rpc("match_join",{mid,ids});if(r.error){if(/function|schema cache|not find|404/i.test(r.error.message||""))return false;throw fe(r.error)}return true},
 // maç bileti (supabase-v306.sql). Açma: false = sunucuda henüz yok. Kapatma: null = bağlantı yok, sonra yeniden denenir
 async matchOpen(mid){const r=await cli().rpc("match_open",{mid:mid||null});if(r.error){if(/function|schema cache|not find|404/i.test(r.error.message||""))return false;throw fe(r.error)}return r.data||null},
 async matchClose(t,o){const r=await cli().rpc("match_close",{t,r:o});if(r.error){if(netErr(r.error))return null;throw fe(r.error)}return r.data},
 // Takım Savaşı'nda kalesi düşüp çıkan oyuncunun ödülü (supabase-v308.sql). null = bağlantı yok, {wait:true} = maç sürüyor
 async matchLate(t,o){const r=await cli().rpc("match_late",{t,r:o});if(r.error){if(netErr(r.error)||/function|schema cache|not find|404/i.test(r.error.message||""))return null;throw fe(r.error)}return r.data},
 async myStats(){const r=await cli().rpc("my_stats");if(r.error)throw fe(r.error);return r.data},
 async playerCard(u){const r=await cli().rpc("player_card",{u});if(r.error)throw fe(r.error);return r.data},
 async seasonBoard(){const r=await cli().rpc("season_board");if(r.error)throw fe(r.error);return r.data},
 async friendBoard(){const r=await cli().rpc("friend_board");if(r.error)throw fe(r.error);return r.data},
 async looksGet(ids){const r=await cli().rpc("get_looks",{ids});if(r.error)throw fe(r.error);return r.data||[]},
 async lookSet(a,p,f){let r=await cli().rpc("set_my_look",{a:a==null?null:a,p:p||null,fr:f||null});if(r.error&&/function|schema cache|not find|404/i.test(String(r.error.message||""))){r=await cli().rpc("set_my_look",{a:a==null?null:a,p:p||null})}if(r.error)throw fe(r.error)},
 wallet(){return tek("wallet",async()=>{const r=await cli().rpc("my_wallet");if(r.error)throw fe(r.error);return r.data})},
 async adminMode(n){const r=await cli().rpc("set_admin_mode",{nm:!!n});if(r.error)throw fe(r.error);return r.data},
 async goldPenalty(amt){const r=await cli().rpc("gold_penalty",{amt});if(r.error)throw fe(r.error);return r.data},  async dailyLogin(){const r=await cli().rpc("daily_login");if(r.error)throw fe(r.error);return r.data},  async streakClaim(n){const r=await cli().rpc("streak_claim",{n});if(r.error)throw fe(r.error);return r.data},  async levelsGet(ids){const r=await cli().rpc("get_levels",{ids});if(r.error)throw fe(r.error);return r.data||[]},
 xpMe(){return tek("xp",async()=>{const r=await cli().rpc("my_xp");if(r.error)throw fe(r.error);return r.data})},
 async badgeRewards(){try{const r=await cli().rpc("badge_rewards");return r.error?null:r.data}catch(e){return null}},
 async claimBadges(c,s){const r=await cli().rpc("claim_badges",c?{c,s:s||0}:{});if(r.error)throw fe(r.error);return r.data},
 async xpEarn(kind,amt,k){const r=await cli().rpc("xp_earn",{kind,amt,k:k||null});if(r.error)throw fe(r.error);return r.data},
 async goldEarn(kind,amt,k){const r=await cli().rpc("gold_earn",{kind,amt,k:k||null});if(r.error)throw fe(r.error);return r.data},
 async setEquipped(slot,item){const r=await cli().rpc("set_equipped",{slot,item:item||""});if(r.error)throw fe(r.error)},
 shopState(){return tek("shop",async()=>{try{const r=await cli().rpc("shop_state");return r.error?null:r.data}catch(e){return null}})},
 async shopBuySet(sid,expect){const r=await cli().rpc("shop_buy_set",{sid,expect});if(r.error)throw fe(r.error);return r.data},
 async shopBuy(item,expect){const r=await cli().rpc("shop_buy",expect==null?{item}:{item,expect});if(r.error)throw fe(r.error);return r.data},
 async friendRemove(u){const r=await cli().rpc("friend_remove",{u});if(r.error)throw fe(r.error)},  async blkList(){const r=await cli().rpc("my_blocks");if(r.error)throw fe(r.error);return r.data||[]},  async blkAdd(t,n){const r=await cli().rpc("block_player",{t,n:String(n||"").slice(0,16)});if(r.error)throw fe(r.error)},  async blkDel(t){const r=await cli().rpc("unblock_player",{t});if(r.error)throw fe(r.error)},
 tr
};
// ---- db ----
const snap=(id,d)=>({id,exists:d!=null,data:()=>d});
const csnap=a=>({docs:a.map(x=>({id:x.id,data:()=>x.d}))});
const poll=(fn,cb,ms)=>{let last=null,stop=false,busy=false;const run=async()=>{if(stop||busy||document.hidden)return;busy=true;try{const v=await fn(),j=JSON.stringify(v);if(j!==last){last=j;if(!stop)cb(v)}}catch(e){__ce(e)}busy=false};run();const iv=setInterval(run,ms||3000);return()=>{stop=true;clearInterval(iv)}};
async function info(u){const r=await cli().rpc("player_info",{u});const a=ok(r);return a&&a[0]||null}
const docs={
 players:{
  async get(id){const p=await info(id);return p?{nick:p.nick}:null},
  async set(id,d){const r=await cli().rpc("set_my_nick",{n:String(d.nick||"")});if(r.error)throw fe(r.error)},
  async del(id){const r=await cli().rpc("admin_delete_user",{u:id});if(r.error)throw new Error("Hesap silinemedi: "+r.error.message)}
 },
 approved:{
  async get(id){const p=await info(id);if(!p)return null;return{ok:p.status!=="blocked",nick:p.nick}},
  async set(id,d){ok(await cli().from("profiles").update({status:d.ok?"approved":"blocked"}).eq("id",id))},
  async del(id){ok(await cli().from("profiles").update({status:"approved"}).eq("id",id))}
 },
 feedback:{
  async get(){return null},
  async set(id,d){const u=await uid();const r=await cli().from("feedback").insert({uid:u,nick:String(d.n||"").slice(0,16),kind:String(d.k||"oneri").slice(0,10),msg:String(d.t||"").slice(0,600)});if(r.error)throw new Error(r.error.message)},
  async del(id){ok(await cli().from("feedback").delete().eq("id",id))}
 },
 reports:{
  async get(){return null},
  async set(id,d){const u=await uid();ok(await cli().from("reports").upsert({qid:+d.i,uid:u,nick:String(d.n||"").slice(0,16),q:String(d.q||"").slice(0,300),note:String(d.note||"").slice(0,200)}))},
  async del(id){const k=String(id).split("_");ok(await cli().from("reports").delete().eq("qid",+k[0]).eq("uid",k.slice(1).join("_")))}
 }
};
// E-posta yalnızca yönetici panelinde istenir. Asıl koruma sunucudaki satır iznidir: kişi yalnızca kendi satırını, yönetici hepsini görür.
let YON=null;
const yonMu=async()=>{const u=await uid();if(!YON||YON.u!==u||Date.now()-YON.z>60000){let a=false;try{a=ok(await cli().rpc("is_admin"))===true}catch(e){__ce(e)}YON={u,a,z:Date.now()}}return YON.a};
const lists={
 players:async()=>{const T="id,nick,"+(await yonMu()?"email,":"")+"status,created_at";let r=await cli().from("profiles").select(T+",last_seen,play_secs");if(r.error)r=await cli().from("profiles").select(T+",last_seen");if(r.error)r=await cli().from("profiles").select(T);const a=ok(r)||[];return a.map(x=>({id:x.id,d:{nick:x.nick,email:x.email,status:x.status,created:Date.parse(x.created_at)||0,last:Date.parse(x.last_seen)||0,play:+x.play_secs||0}}))},
 approved:async()=>{const a=ok(await cli().from("profiles").select("id,nick,status"))||[];return a.map(x=>({id:x.id,d:{ok:x.status!=="blocked",nick:x.nick}}))},
 feedback:async()=>{const a=ok(await cli().from("feedback").select("id,nick,kind,msg,created_at").order("created_at",{ascending:false}))||[];return a.map(x=>({id:x.id,d:{n:x.nick,k:x.kind,t:x.msg,ts:Date.parse(x.created_at)||0}}))},
 reports:async()=>{const a=ok(await cli().from("reports").select("qid,uid,nick,q,note,created_at"))||[];return a.map(x=>({id:x.qid+"_"+x.uid,d:{i:x.qid,q:x.q,u:x.uid,n:x.nick,ts:Date.parse(x.created_at)||0,note:x.note||""}}))}
};
const db={
 doc(path){const [c,id]=path.split("/"),h=docs[c];if(!h)throw new Error("Bilinmeyen yol: "+path);
  return{
   async get(){const d=await h.get(id);return snap(id,d)},
   async set(d){await h.set(id,d)},
   async update(d){await h.set(id,d)},
   async delete(){await(h.del||h.set)(id)},
   onSnapshot(cb){return poll(async()=>await h.get(id),d=>cb(snap(id,d)),3000)}
  }},
 collection(c){const f=lists[c];if(!f)throw new Error("Bilinmeyen koleksiyon: "+c);
  return{async get(){return csnap(await f())},onSnapshot(cb){return poll(f,a=>cb(csnap(a)),4000)}}}
};
// ---- user ----
const user={
 async id(){return await uid()},
 async me(){const s=await sess();if(!s)return null;let adm=false;try{adm=ok(await cli().rpc("is_admin"))===true}catch(e){__ce(e)}return{name:(s.user.user_metadata&&s.user.user_metadata.nick)||(gHas(s.user)?"":s.user.email)||"",isOwner:adm}},
 async profiles(ids){const o={};try{const a=ok(await cli().from("profiles").select("id,nick").in("id",ids))||[];a.forEach(x=>o[x.id]={name:x.nick||""})}catch(e){__ce(e)}return o}
};
// ---- oda ----
/* Odalar, üyeler, oda sahibi, şifre, eşleşme sırası ve davetler sunucuda tutulur (supabase-v310.sql).
   Oda iletileri her gönderen-alıcı çifti için ayrı ve izinli bir kanaldan gider: oda:<oda>:<gönderen üye>:<alıcı üye>.
   Kanala yalnızca adındaki gönderen yazabilir; iletinin kimden geldiği kanalın adından okunur, içeriğinden değil.
   oda:<oda>:0:0 sunucu duyurusu, kisi:<hesap> kişiye özel bildirimdir; ikisine de yalnızca sunucu yazar.
   OD: sunucuya açılan iki yol (rpc, kanal). Testler bunların yerine sahtesini koyar. */
const rid=()=>Math.random().toString(36).slice(2,10),VER=(document.title.match(/v(\d+\.\d+)/)||[])[1]||"";
let OTK=null;const jeton=async()=>{const s=await sess();if(!s)throw new Error("Giriş yapılmamış");if(OTK!==s.access_token){OTK=s.access_token;cli().realtime.setAuth(OTK)}return s};
/* Kanal kapatma. Kitaplık (2.121) kapanmakta olan kanal varken aynı adla istenen yeni kanal yerine eskisini geri verir; bu yüzden
   yeni kanal, aynı adlı eskisi kapanınca açılır. Sunucudan yanıt gelmezse 2 sn sonra kapanmış sayılır. */
const KPN={},kanKap=(c,ch)=>{const t=ch.topic;if(!KPN[t]&&c.getChannels().includes(ch))KPN[t]=ch.unsubscribe(2000).then(()=>ch.teardown()).catch(e=>__ce(e)).then(()=>{delete KPN[t]});return KPN[t]};
const OD={bek:9000,uid,
 async rpc(f,a){const r=await cli().rpc(f,a||{});if(r.error)throw r.error;return r.data},
 // sayfa kapanırken: yanıt beklenmez, istek sayfadan sonra da sürer
 son(f,a){try{if(OTK)fetch(URL_+"/rest/v1/rpc/"+f,{method:"POST",keepalive:true,headers:{apikey:KEY,Authorization:"Bearer "+OTK,"Content-Type":"application/json"},body:JSON.stringify(a||{})}).catch(()=>{})}catch(e){__ce(e)}},
 /* o.al(olay,içerik): gelen ileti. o.iz: bu kanalda kendi varlığını bildirir. o.var(anahtar,1|-1): karşı tarafın varlığı. */
 async kanal(konu,o){await jeton();const c=cli();for(let i=0,x;i<5&&(x=c.getChannels().find(k=>k.topic==="realtime:"+konu));i++)await kanKap(c,x);
  const ch=c.channel(konu,{config:{private:true,broadcast:{self:false,ack:false},presence:{enabled:!!(o.iz||o.var),key:o.iz||""}}});
  if(o.al)ch.on("broadcast",{event:"*"},m=>o.al(m.event,m.payload));
  if(o.var){ch.on("presence",{event:"join"},x=>o.var(String(x.key),1));ch.on("presence",{event:"leave"},x=>{const k=String(x.key);if(!(ch.presenceState()[k]||[]).length)o.var(k,-1)})}
  const iz=()=>{if(o.iz)try{ch.track({n:o.iz})}catch(e){__ce(e)}};let acik=false;
  try{await new Promise((res,rej)=>{let bitti=false;const tm=setTimeout(()=>{if(!bitti){bitti=true;rej(new Error("zaman aşımı"))}},9000);
   ch.subscribe(st=>{if(st==="SUBSCRIBED"){acik=true;iz();o.ac&&o.ac()}else acik=false;if(bitti)return;if(st==="SUBSCRIBED"){bitti=true;clearTimeout(tm);res()}else if(st==="CHANNEL_ERROR"||st==="TIMED_OUT"||st==="CLOSED"){bitti=true;clearTimeout(tm);rej(new Error(st))}})})}catch(e){kanKap(c,ch);throw e}
  return{hazir:()=>acik&&c.realtime.isConnected()&&ch.state==="joined",yolla:(ev,pl)=>ch.send({type:"broadcast",event:ev,payload:pl}),kapat(){kanKap(c,ch)}}}};
/* Oda nesnesi. hal: sunucudaki son bilgi {id,kod,mod,oto,durum,sahip,ep,uye:[{n,u,ad,d}]}, ben: kendi üye numaram.
   emit: oda sahibi "to" ile bir üyeye, "to" yoksa bütün üyelere; üye yalnızca oda sahibine yollar.
   on: {data, peer (gönderenin üye numarası), by (gönderenin hesabı)}. onPeers: bağlantısı kopan üye. onHal: sunucudaki bilgi değişti ({hata} ise odada değilim). */
/* Oda iletileri (v7.17): her ileti karşıya bir kez ve gönderildiği sırayla ulaşır. Bağlantı kısa süre kopup dönünce arada kaybolan soru, cevap ya da bölge seçimi yeniden gönderilir.
   İletiye eklenenler: _g gönderenin dizisi, _n ileti sırası, _b hâlâ onay bekleyen en eski sıra, _a karşıdan sırayla alınan son ileti (_h dizisinde), _z çıkış saati, _e karşıdan son alınan _z ve bekletildiği süre (gidiş dönüş bununla ölçülür), _d: arada eksik ileti var, hemen yeniden gönder. Onay, giden bir sonraki iletiyle ya da ONB ms sonra kendi başına gider.
   SAYSIZ türler sayılmaz (kendileri zaten yinelenir). OMR ms'den eski ileti artık işe yaramaz, atılır. */
const SAYSIZ=["la","hi","hello","hb"],OMR=20000,ONB=900;
function odaAc(hal0){let S=hal0;const ben=S.ben,peer=String(ben),H=[],P=[],D=[],K={},pend={};let kapali=false,tes=0,taze=Date.now(),tz=0,basla=false,nt=0,dz=0,duy=null;
 const uye=n=>S.uye.find(u=>String(u.n)===String(n)),ev=()=>S.sahip===ben,cagir=(L,x)=>L.slice().forEach(f=>{try{f(x)}catch(e){console.error(e)}}),
  bekle=(m,a)=>{try{window.OLWAIT&&window.OLWAIT(m,a)}catch(e){__ce(e)}},sil=m=>{if(pend[m]){clearTimeout(pend[m]);delete pend[m];bekle(m,0)}},
  gitti=m=>{sil(m);if(!kapali&&K[m])cagir(P,{left:[{peer:m}],joined:[]})},
  varlik=(m,k,y,ms)=>{if(kapali||k!==m||!K[m])return;if(y>0){K[m].gor=1;sil(m);return}if(pend[m])return;if(ms===0)return gitti(m);bekle(m,1);const t0=Date.now();pend[m]=setTimeout(()=>{if((K[m]&&K[m].son||0)>t0)sil(m);else gitti(m)},OD.bek)},
  bosalt=k=>{const g=Date.now();while(k.q.length&&k.yaz&&k.yaz.hazir()){const x=k.q.shift();if(g-x[0]<8000)k.yaz.yolla("m",x[1])}k.gb.forEach(x=>x.s=0);akit(k)},
  // sayılı iletiyi yola çıkarır; giden her iletiye son alınanın onayı eklenir
  onay=k=>{const o={_a:k.an,_h:k.ag};if(k.ez){o._e=k.ez+Date.now()-k.eg;k.ez=0}if(k.ab.size)o._d=1;return o},cik=(k,x)=>{x.s=Date.now();clearTimeout(k.ot);k.ot=0;k.yaz.yolla("m",Object.assign({},x.d,{_g:k.gd,_n:x.n,_b:k.gb[0].n,_z:x.s},onay(k)))},
  akit=k=>{if(k.yaz&&k.yaz.hazir())k.gb.forEach(x=>x.s||cik(k,x))},
  onayla=(k,ms)=>{if(ms===0){clearTimeout(k.ot);k.ot=0}if(!k.ot)k.ot=setTimeout(()=>{k.ot=0;if(!kapali&&!k.bit&&k.yaz&&k.yaz.hazir())k.yaz.yolla("m",Object.assign({t:"_"},onay(k)))},ms)},
  // onayı gelmeyenler: bekleme, ölçülen gidiş dönüş süresine göre belirlenir ve her denemede uzar
  tekrar=()=>{const g=Date.now();Object.values(K).forEach(k=>{while(k.gb.length&&g-k.gb[0].t>OMR)k.gb.shift();if(!k.gb.length||!k.yaz||!k.yaz.hazir())return;const b=Math.max(1500,k.rt*2+ONB+300)*Math.min(2,1+k.dn);if(!k.gb[0].s||g-k.gb[0].s<b)return akit(k);k.dn++;k.gb.slice(0,20).forEach(x=>{if(!x.s||g-x.s>=b)cik(k,x)})})},
  dagit=(m,k,p)=>{const u=uye(m);["_g","_n","_b","_a","_h","_z","_e","_d"].forEach(x=>delete p[x]);cagir(H,{data:p,peer:m,by:u?u.u:null})},
  // gelen ileti: onayı işler, yineleneni atar, sırası gelmeyeni bekletir
  geldi=(m,k,p)=>{if(!p||typeof p!="object")return;const tam=x=>Number.isSafeInteger(x)&&x>=0;
   if(p._h===k.gd&&tam(p._a)){while(k.gb.length&&k.gb[0].n<=p._a){k.gb.shift();k.dn=0}if(tam(p._e)){const r=Math.min(6000,Math.max(0,Date.now()-p._e));k.rt=k.rt?k.rt*.7+r*.3:r}const x=k.gb[0];if(p._d&&x&&x.s&&Date.now()-x.s>Math.max(250,k.rt))cik(k,x)}
   if(p.t==="_")return;if(!tam(p._n)||!tam(p._b)||p._b>p._n||typeof p._g!="string")return dagit(m,k,p);
   if(tam(p._z)){k.ez=p._z;k.eg=Date.now()}if(p._g!==k.ag){k.ag=p._g;k.an=Math.max(0,p._b-1);k.ab.clear()}
   if(p._n<=k.an)return onayla(k,0);if(k.ab.size<200)k.ab.set(p._n,p);
   if(p._b-1>k.an){[...k.ab.keys()].filter(n=>n<p._b).sort((a,b)=>a-b).forEach(n=>{const x=k.ab.get(n);k.ab.delete(n);dagit(m,k,x)});k.an=p._b-1}
   while(k.ab.has(k.an+1)&&!k.bit){const x=k.ab.get(k.an+1);k.ab.delete(++k.an);dagit(m,k,x)}
   onayla(k,k.ab.size?0:ONB)},
  kapat=m=>{const k=K[m];if(!k)return;delete K[m];sil(m);k.bit=1;clearTimeout(k.ot);[k.yaz,k.oku].forEach(x=>x&&x.kapat())},
  // karşı üyeyle iki kanal açılır: biri yalnızca benim yazdığım, biri yalnızca onun yazdığı
  ac=m=>{if(K[m])return;const k=K[m]={q:[],son:0,gd:rid(),gn:0,gb:[],ag:"",an:0,ab:new Map(),ot:0,rt:0,dn:0,ez:0,eg:0};
   const dene=async(ad,konu,o)=>{for(let i=0;!kapali&&!k.bit;i++){try{const x=await OD.kanal(konu,o);if(kapali||k.bit)return x.kapat();k[ad]=x;return}catch(e){if(i>5)return __ce(e);await new Promise(r=>setTimeout(r,400+i*600))}}};
   Promise.all([dene("oku","oda:"+S.id+":"+m+":"+ben,{al:(o,p)=>{if(kapali||k.bit||o!=="m")return;k.son=Date.now();geldi(m,k,netSafe(p))},var:(x,y,ms)=>varlik(m,x,y,ms)}),dene("yaz","oda:"+S.id+":"+ben+":"+m,{iz:peer,ac:()=>setTimeout(()=>bosalt(k),0)})]).then(()=>{if(kapali||k.bit)return;bosalt(k);if(ev())gonder(m,{t:"hi"})})},
  gonder=(m,d)=>{const k=K[m];if(!k)return;if(!SAYSIZ.includes(d.t)){k.gb.push({n:++k.gn,t:Date.now(),s:0,d});return akit(k)}if(k.yaz&&k.yaz.hazir()&&!k.q.length)k.yaz.yolla("m",d);else{k.q.push([Date.now(),d]);if(k.q.length>80)k.q.shift()}},
  bagla=()=>{const L=ev()?S.uye.filter(u=>u.n!==ben&&u.d==="var").map(u=>String(u.n)):[String(S.sahip)];Object.keys(K).forEach(m=>L.includes(m)||kapat(m));L.forEach(ac)},
  uygula=y=>{if(kapali||!y)return S;y=netSafe(y);if(!y.hata)taze=Date.now();else{if(tes)return S;if(["yok","cikti","atildi"].includes(y.hata)){const e=S;S=Object.assign({},S,{durum:"bitti"});cagir(D,{hata:y.hata,eski:e})}return S}if(y.id!==S.id||y.ep<S.ep)return S;const e=S;S=y;bagla();if(JSON.stringify(e)!==JSON.stringify(y))cagir(D,{hal:y,eski:e});return S},
  nabiz=async()=>{if(kapali)return;try{const y=await OD.rpc("oda_nabiz",{p_oda:S.id});uygula(y);if(basla&&ev()&&S.durum==="lobi")await OD.rpc("oda_basla",{p_oda:S.id})}catch(e){__ce(e)}},
  dur=()=>{kapali=true;clearInterval(nt);clearInterval(tz);clearTimeout(dz);Object.keys(pend).forEach(sil);Object.keys(K).forEach(kapat);if(duy)duy.kapat()};
 nt=setInterval(nabiz,4000);tz=setInterval(tekrar,300);bagla();
 (async()=>{for(let i=0;!kapali&&i<6;i++){try{const x=await OD.kanal("oda:"+S.id+":0:0",{al:()=>{clearTimeout(dz);dz=setTimeout(nabiz,60)}});if(kapali)return x.kapat();duy=x;nabiz();return}catch(e){__ce(e);await new Promise(r=>setTimeout(r,800+i*800))}}})();
 return{id:S.id,kod:S.kod,peer,ot:rid(),get hal(){return S},ev,sahip:()=>String(S.sahip),uye,nabiz,
  async emit(t,d){if(kapali)return;if(ev()){const{to,...x}=d;if(to!=null)gonder(String(to),x);else Object.keys(K).forEach(m=>gonder(m,x))}else gonder(String(S.sahip),d)},
  on(t,f){H.push(f);return()=>{const i=H.indexOf(f);if(i>=0)H.splice(i,1)}},onPeers(f){P.push(f);return()=>{const i=P.indexOf(f);if(i>=0)P.splice(i,1)}},onHal(f){D.push(f);return()=>{const i=D.indexOf(f);if(i>=0)D.splice(i,1)}},
  basla(){basla=true;OD.rpc("oda_basla",{p_oda:S.id}).catch(__ce)},
  async devral(){const e=S.ep;try{uygula(await OD.rpc("oda_devral",{p_oda:S.id,p_ep:e}))}catch(x){__ce(x)}return S},
  // sunucu oda bilgisini son 9 saniyede yeniledi mi (bağlantısı kopan oda sahibi, rakibi çıktı sanmasın)
  taze:()=>Date.now()-taze<9000,
  // teslim ol: sunucu aynı maça dönüşü kapatır (supabase-v315.sql)
  async teslim(erken){if(kapali)return false;tes=1;try{if(await OD.rpc("oda_teslim",{p_oda:S.id,p_erken:!!erken})===true)return true}catch(e){__ce(e)}tes=0;return false},
  leave:dur,cik(son){if(kapali)return;dur();if(son)OD.son("oda_cik",{p_oda:S.id});else return OD.rpc("oda_cik",{p_oda:S.id}).catch(__ce)}}}
const odaS=y=>y&&y.id?odaAc(netSafe(y)):netSafe(y);
const room={
 async ac(mod,sifre){return odaS(await OD.rpc("oda_ac",{p_mod:mod,p_surum:VER,p_sifre:sifre||null}))},
 async gir(kod,sifre){return odaS(await OD.rpc("oda_gir",{p_kod:kod,p_surum:VER,p_sifre:sifre||null}))},
 // eşleşme sırası: {bekle:[{u,ad,ok,y}]} ya da kurulan oda
 async ara(mod,onay){return odaS(await OD.rpc("es_ara",{p_mod:mod,p_surum:VER,p_onay:!!onay}))},
 araCik(son){if(son)OD.son("es_cik");else OD.rpc("es_cik").catch(__ce)},
 davet:(oda,kim)=>OD.rpc("davet_gonder",{p_oda:oda,p_kime:kim}),
 yanit:(oda,ok,neden)=>OD.rpc("davet_yanit",{p_oda:oda,p_kabul:!!ok,p_neden:neden||null}),
 haber:kim=>OD.rpc("arkadas_haber",{p_kime:kim}),
 async kisi(f){const u=await OD.uid(),x=await OD.kanal("kisi:"+u,{al:(o,p)=>{if(o==="k")f(netSafe(p))}});return{id:u,leave:()=>x.kapat()}}};
const kick=async why=>{cikti();try{await cli().auth.signOut({scope:"local"})}catch(e){__ce(e)}wipe();try{showMenu();window.girSec&&window.girSec()}catch(e){__ce(e)}try{tstShow(why==="blocked"?"Hesabın engellendi.":"Hesabın silindi, oyundan çıkarıldın.",5000)}catch(e){__ce(e)}};
const blkUI=async(nick,uidv)=>{if(document.getElementById("blkov"))return;
 let sent=false;try{sent=localStorage.getItem("fa_blkmsg")===uidv}catch(e){__ce(e)}
 const e=document.createElement("div");e.id="blkov";
 e.style.cssText="position:fixed;inset:0;z-index:100000;background:linear-gradient(160deg,#2a0d12,#0b0608);color:#fff;display:flex;align-items:center;justify-content:center;padding:16px;box-sizing:border-box;pointer-events:auto;font-family:inherit;overflow:hidden;overscroll-behavior:none;touch-action:none";
 e.innerHTML=`<div id="blkc" style="width:min(440px,100%);max-height:100%;overflow-x:hidden;overflow-y:auto;overscroll-behavior:contain;text-align:center;box-sizing:border-box"><svg viewBox="0 0 64 64" width="64" height="64" fill="none" stroke="#e5484d" stroke-width="4.5" stroke-linecap="round"><circle cx="32" cy="32" r="24"/><path d="M15 49L49 15"/></svg><div style="font-size:22px;font-weight:900;margin:8px 0 4px;letter-spacing:.5px">Hesabın Engellendi</div><div style="font-size:13px;opacity:.8;line-height:1.4">Bu hesap oyuna erişimden çıkarıldı. Bir yanlışlık olduğunu düşünüyorsan bize mesaj gönderebilirsin. İtirazın haklı bulunursa erişimin açılacak.</div><div id="blkf" style="margin-top:14px">${sent?'<div style="padding:12px;border-radius:12px;background:#ffffff1a;font-size:13px;box-sizing:border-box;width:100%;word-break:break-word;line-height:1.4">Mesajın iletildi. Değerlendirme sonucu bu ekranda yer alacaktır. İtirazın haklı bulunursa erişimin açılacak.</div>':'<textarea id="blkt" maxlength="500" placeholder="Bize ulaşın: mesajını yaz" style="width:100%;box-sizing:border-box;height:84px;border-radius:12px;border:1px solid #ffffff44;background:#ffffff14;color:#fff;padding:10px;font-size:14px;font-family:inherit;resize:none"></textarea><button id="blks" style="margin-top:8px;width:100%;padding:11px;border-radius:12px;border:0;background:linear-gradient(180deg,#3fbf62,#1f8f43);color:#fff;font-weight:800;font-size:15px">Gönder</button><div id="blke" style="font-size:12px;margin-top:6px;color:#ffb3b3;min-height:14px"></div>'}</div><button id="blko" style="margin-top:12px;padding:9px 18px;border-radius:12px;border:1px solid #ffffff44;background:transparent;color:#fff;font-weight:700">Çıkış Yap</button></div>`;
 document.body.appendChild(e);
 {const cd=e.querySelector("#blkc");e.addEventListener("touchmove",ev=>{if(ev.target.closest&&ev.target.closest("textarea"))return;if(cd&&cd.contains(ev.target)&&cd.scrollHeight>cd.clientHeight+1)return;ev.preventDefault()},{passive:false});const fx=()=>{try{window.scrollTo(0,0);document.documentElement.scrollLeft=0;document.body.scrollLeft=0}catch(x){__ce(x)}};e.addEventListener("scroll",fx,true);window.addEventListener("scroll",fx);e.__fx=fx;fx()}
 const so=e.querySelector("#blko");so.onclick=async()=>{cikti();try{await cli().auth.signOut({scope:"local"})}catch(x){__ce(x)}wipe();blkOff();try{showMenu();window.girSec&&window.girSec()}catch(x){__ce(x)}};
 const sb=e.querySelector("#blks");if(sb)sb.onclick=async()=>{const t=String(e.querySelector("#blkt").value||"").trim(),er=e.querySelector("#blke");if(t.length<3){er.textContent="Lütfen mesajını yaz.";return}sb.disabled=true;er.textContent="";try{{const r=await cli().rpc("contact_blocked",{n:String(nick||"").slice(0,16),t:t.slice(0,600)});if(r.error&&!/Zaten/.test(r.error.message||""))throw r.error}try{localStorage.setItem("fa_blkmsg",uidv)}catch(x){__ce(x)}e.querySelector("#blkf").innerHTML='<div style="padding:12px;border-radius:12px;background:#ffffff1a;font-size:13px;box-sizing:border-box;width:100%;word-break:break-word;line-height:1.4">Mesajın iletildi. Değerlendirme sonucu bu ekranda yer alacaktır. İtirazın haklı bulunursa erişimin açılacak.</div>'}catch(x){sb.disabled=false;er.textContent="Mesaj gönderilemedi: "+String(x&&x.message||x).slice(0,160)}}};
const blkOff=()=>{const e=document.getElementById("blkov");if(e){if(e.__fx)window.removeEventListener("scroll",e.__fx);e.remove()}};
const blkChk=async()=>{try{const s=await sess();if(!s){blkOff();return}const r=await tek("blk"+s.user.id,()=>cli().from("profiles").select("status,nick").eq("id",s.user.id).then(x=>x));if(r.error)return;const a=r.data||[];if(a.length&&a[0].status==="blocked"){let nk="";try{nk=localStorage.getItem("fa_nick")||a[0].nick||""}catch(x){nk=a[0].nick||""}try{if(typeof showMenu==="function"&&!document.getElementById("blkov"))showMenu()}catch(x){__ce(x)}blkUI(nk,s.user.id)}else blkOff()}catch(e){__ce(e)}};
let miss=0,TSV=0;const stSeen=(gone,st)=>{if(gone){if(++miss<3)return;miss=0;kick("deleted")}else{miss=0;if(st==="blocked")blkChk();else blkOff()}};setInterval(async()=>{try{if(!agAcik())return;const s=await sess();if(!s){miss=0;blkOff();return}if(TSV)return;const r=await cli().from("profiles").select("status").eq("id",s.user.id);if(r.error)return;const a=r.data||[];stSeen(!a.length,a.length?a[0].status:null)}catch(e){__ce(e)}},60000);window.setTimeout(blkChk,0);
// "çevrimiçi" bilgisi: en sık dakikada bir (arkadaş listesi 150 sn içinde görüleni çevrimiçi sayar)
let TCH=0;const touch=async()=>{try{if(document.visibilityState!=="visible"||navigator.onLine===false)return;const s=await sess();if(!s||Date.now()-TCH<20000)return;TCH=Date.now();const r=await cli().rpc("touch_seen");const d=r&&r.data;if(d&&typeof d==="object"){TSV=1;stSeen(!!d.gone,d.s)}}catch(e){__ce(e)}};setInterval(()=>{if(agAcik())touch()},60000);document.addEventListener("visibilitychange",touch);document.addEventListener("pointerdown",()=>{if(Date.now()-TCH>60000)touch()},true);
const boot=()=>{touch();sess().then(async s=>{try{if(s){if(!localStorage.getItem("fa_nick"))nk(s.user);const v=await user.me();localStorage.setItem("fa_adm",v&&v.isOwner?"1":"");localStorage.setItem("fa_bkok",v&&v.isOwner?"1":"")}else if(!window.girVar()){localStorage.removeItem("fa_nick");localStorage.setItem("fa_adm","")}}catch(e){__ce(e)}try{if(typeof acctDraw==="function")acctDraw()}catch(e){__ce(e)}}).catch(()=>{});try{if(/type=recovery/.test(location.hash))window.__faRecovery=true;cli().auth.onAuthStateChange(ev=>{if(ev==="SIGNED_IN"||ev==="INITIAL_SESSION")window.setTimeout(blkChk,0);if(ev==="SIGNED_IN"||ev==="INITIAL_SESSION"||ev==="USER_UPDATED")window.setTimeout(()=>window.acChk&&window.acChk(),0);if(ev==="PASSWORD_RECOVERY"){window.__faRecovery=true;window.dispatchEvent(new Event("fa-recovery"))}})}catch(e){__ce(e)}};
if(document.readyState==="complete")boot();else addEventListener("load",boot);
window.gSeen=j=>{try{const n=j.google?"1":"";if(n!==localStorage.getItem("fa_gm")){localStorage.setItem("fa_gm",n);window.setTimeout(()=>{window.acChk&&window.acChk();window.acctDraw&&window.acctDraw()},0)}}catch(e){__ce(e)}};
window.FA_SRV={__supa:SB,__oda:OD,async use(n){if(n==="db")return db;if(n==="user")return user;if(n==="room")return room;return null}};
try{if(typeof acctDraw==="function")acctDraw()}catch(e){__ce(e)}
})();

/* E-posta doğrulama bağlantısı Android tarayıcıda açılırsa kurulu uygulamaya yönlendir (uygulama yoksa site açık kalır). */
(()=>{try{const ua=navigator.userAgent;if(!/Android/i.test(ua)||/FetihApp/.test(ua)||!/type=signup/.test(location.hash))return;
 const u="intent://giris#Intent;scheme=fetiharenasi;package=com.kulivert.fetiharenasi;S.browser_fallback_url="+encodeURIComponent(location.href.split("#")[0])+";end";
 const bar=()=>{const d=document.createElement("a");d.href=u;d.textContent="Uygulamada Aç";d.style.cssText="position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:99999;padding:12px 26px;border-radius:14px;border:1.5px solid #fff8;background:linear-gradient(180deg,#3fbf62,#1f8f43);color:#fff;font:800 16px system-ui,sans-serif;text-decoration:none;box-shadow:0 6px 22px #0009";document.body.appendChild(d)};
 if(document.body)bar();else addEventListener("DOMContentLoaded",bar);
 if(!sessionStorage.getItem("fa_app_try")){sessionStorage.setItem("fa_app_try","1");setTimeout(()=>{location.href=u},400)}}catch(e){__ce(e)}})();
