// E-postayla giriş yalnızca Google girişi uzaktan kapatılırsa (version.json google:0) sunulur. Misafir girişi giriş ekranındadır, burada yoktur.
function supaLogin0(){return new Promise(async res=>{
 const SB=window.FA_SRV.__supa;let s=null;try{s=await SB.session()}catch(e){__ce(e)}
 if(s)return res(true);
 let mode=0,em="",nk="";
 const draw=msg=>{
  const b=shell(mode?"Kayıt Ol":"Giriş Yap","Hesabınla online oyna",`<div class="seg"><button data-m="0" class="${mode?"":"on"}">Giriş Yap</button><button data-m="1" class="${mode?"on":""}">Kayıt Ol</button></div><input class="in" id="em" data-paste="1" data-sym="1" data-na="1" maxlength="60" placeholder="E-posta" value="${esc(em)}"><input class="in" id="pw1" data-paste="1" type="password" data-sym="1" data-na="1" maxlength="40" placeholder="Şifre (en az 6 karakter)">${mode?`<input class="in" id="nk" maxlength="14" placeholder="Kullanıcı adı (3-14 karakter)" value="${esc(nk)}"><div class="pvn">Devam ederek <a href="${PRIVU}" target="_blank" rel="noopener">Gizlilik Politikası</a>’nı okuduğunu kabul edersin.</div>`:""}<label class="rem"><input type="checkbox" id="rem" checked><span>Bu cihazda hatırla</span></label><div class="err" id="er">${esc(msg||"")}</div>${btn("✔",mode?"Hesap Oluştur":"Giriş Yap","","main")}${mode?"":btn("✉","Şifremi unuttum")}${btn("‹","Geri")}`);
  b.classList.add("ath");b.querySelectorAll(".seg button").forEach(x=>x.onclick=()=>{if(+x.dataset.m===mode)return;sfx("tikla");em=($("em")||{}).value||em;nk=($("nk")||{}).value||nk;mode=+x.dataset.m;draw()});
  wire(b,[async()=>{em=$("em").value.trim().toLowerCase();const pw=$("pw1").value;nk=mode?$("nk").value.trim():"";const er=$("er");
   if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return er.textContent="Geçerli bir e-posta yaz.";
   if(pw.length<6)return er.textContent="Şifre en az 6 karakter olmalı.";
   if(mode&&nkMsg(nk))return er.textContent=nkMsg(nk);if(mode&&window.nkBad(nk))return er.textContent="Bu kullanıcı adı kullanılamaz.";
   window.faSetRem(($("rem")||{}).checked!==false);er.textContent="Bağlanıyor…";
   try{if(mode){const has=await SB.signUp(em,pw,nk);if(!has){mode=0;return draw("Kayıt alındı. E-postana gelen doğrulama bağlantısına tıkla, sonra giriş yap.")}}else await SB.signIn(em,pw);res(true)}catch(e){er.textContent=String(e&&e.message||e)}},
   ...(mode?[]:[()=>{const e0=$("em").value.trim().toLowerCase();res(false);forgot(e0)}]),()=>{res(false);lback()}])};
 draw()})}
