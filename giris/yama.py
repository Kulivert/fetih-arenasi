# giriş ekranı yaması (menu3/yama.py'den sonra): python3 -I yama.py KÖK
import sys,shutil
K=sys.argv[1]+'/';D='/tmp/claude-0/s/974029130000/scratchpad/giris/';A=lambda p:open(p,encoding='utf-8').read()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
class S:
    def __init__(z,p):z.p=K+p;z.s=A(z.p)
    def deg(z,a,b):
        assert z.s.count(a)==1,(z.p,z.s.count(a),a[:90]);z.s=z.s.replace(a,b)
    def kes(z,a,b,n):
        assert z.s.count(a)==1,(z.p,z.s.count(a),a[:90]);i=z.s.index(a);j=z.s.index(b,i);z.s=z.s[:i]+n+z.s[j:]
    def yaz(z):yaz(z.p,z.s)
shutil.copy(D+'giris_veri.js',K+'data/giris.js')
# --- index.html: sahne yalnızca gerekince iner
shutil.copy(D+'gecis_veri.js',K+'data/gecis.js')
h=S('index.html');h.deg('"gir":"data/gir.js?v=','"giris":"data/giris.js?v=0000000000","gecis":"data/gecis.js?v=0000000000","gir":"data/gir.js?v=');h.yaz()
# --- sunucu.js
u=S('js/sunucu.js')
u.deg('localStorage.getItem("fa_gg")==="1"||localStorage.getItem("fa_gm")==="1"}','localStorage.getItem("fa_gg")==="1"||(localStorage.getItem("fa_gm")??"1")==="1"}')
u.deg('if(n!==(localStorage.getItem("fa_gm")||""))','if(n!==localStorage.getItem("fa_gm"))')
# internet yokken oturum okunamasa da anahtar duruyorsa ad silinmez
u.deg('}else{localStorage.removeItem("fa_nick");localStorage.setItem("fa_adm","")}}catch(e){__ce(e)}try{if(typeof acctDraw==="function")acctDraw()}','}else if(!window.girVar()){localStorage.removeItem("fa_nick");localStorage.setItem("fa_adm","")}}catch(e){__ce(e)}try{if(typeof acctDraw==="function")acctDraw()}')
u.yaz()
# --- cevrimici.js
c=S('js/cevrimici.js')
c.kes('function needLogin0(fb){','function supaLogin(m0){',A(D+'giris.js'))
# eski şifreli misafir girişi tamamen kalktı: e-posta ekranı yalnızca e-posta hesapları için, misafir şifresi hiçbir ekranda yok
c.kes('function supaLogin(m0){return new Promise(async res=>{','function forgot(e0,msg){',A(D+'eposta.js'))
c.deg('if(SB.isGuestEmail&&SB.isGuestEmail(e0)){e0="";msg="Misafir hesaplarında e-posta olmadığı için şifre sıfırlanamaz."}\n','if(SB.isGuestEmail&&SB.isGuestEmail(e0))e0="";\n')
c.deg('<p>Kullanıcı adını ve şifreni bilmeden bu hesaba geri giremezsin. Hesabını Google\'a bağlarsan her cihazdan girebilirsin.</p>','<p>Çıkış yaparsan bu misafir hesabına bir daha giremezsin. Hesabını Google\'a bağlarsan her cihazdan girebilirsin.</p>')
c.deg('()=>api.delAcc(em,"",G,gu&&SB.guestOwn(s.user))','()=>api.delAcc(em,"",G,gu)')
c.deg('shell("Hesabı Sil",esc(SB.isGuestEmail&&SB.isGuestEmail(em)?"Misafir hesabı":em),','shell("Hesabı Sil",esc(em),')
c.deg('changePw(em,msg,ok){const SB=window.FA_SRV.__supa;const gst=!!(SB.isGuestEmail&&SB.isGuestEmail(em));','changePw(em,msg,ok){const SB=window.FA_SRV.__supa;')
c.deg('shell("Şifre Değiştir",gst?"Misafir hesabı":esc(em),','shell("Şifre Değiştir",esc(em),')
c.deg('${gst?\'<div class="pvn">Misafir hesabında e-posta olmadığı için şifre sıfırlanamaz. Şifreni değiştirmek için mevcut şifreni bilmen gerekir.</div>\':""}','')
c.deg('${gst?"":btn("✉","Şifremi Unuttum","E-postana kod gönderilir")}','${btn("✉","Şifremi Unuttum","E-postana kod gönderilir")}')
c.deg('...(gst?[]:[()=>forgot(em)]),()=>api.account()])},','()=>forgot(em),()=>api.account()])},')
c.deg(' login(m){supaLogin(m).then(',' login0(m){supaLogin(m).then(')
i=c.s.index(' login0(m){');j=c.s.index('\n',i);c.s=c.s[:i]+' login(){needLogin0()},/* oturum anahtarı duruyor ama okunamadıysa (ağ yok) giriş ekranı değil uyarı */'+c.s[j:]
c.deg('ACN[u.id]=1;try{localStorage.setItem("fa_nick",v)}catch(x){__ce(x)}ME.nick=v;SB.metaSet','ACN[u.id]=1;egtIste(1);try{localStorage.setItem("fa_nick",v)}catch(x){__ce(x)}ME.nick=v;SB.metaSet')
c.kes('function gNickOv(u,msg){gOv(','$("gok").onclick','function gNickOv(u,msg){if(!GR.e)girAc();grAdim("yuk");GR.e.classList.add("adk");gOv("ad",`<div class="gr-f"><b>Kullanıcı Adını Seç</b><div class="gr-r"><input class="in" id="gnk" data-na="1" maxlength="14" autocomplete="off" placeholder="3-14 karakter" aria-label="Kullanıcı adı"><button class="gr-o" id="gok" type="button"><span>Başla</span></button></div><div class="err" id="gerr" role="alert">${esc(msg||"")}</div><p>Diğer oyuncular seni bu adla görür.</p><button class="gr-y" id="glo" type="button">Çıkış Yap</button></div>`);\n ')
c.deg('if(!need){if(cur)gOff();acDone(true);if(om)toast(om);if(G)gPhoto(u);return true}','if(!need){if(cur)gOff();acDone(true);if(om)toast(om);if(G)gPhoto(u);girTamam();return true}')
c.deg('if(!s||!s.user){gOff();acDone(false);if(om)toast(om);return true}','if(!s||!s.user){gOff();acDone(false);if(GR.e){if(GR.e.dataset.s=="yuk"&&!GR.b||GR.e.dataset.s=="sec"&&!!$("gsb")!==gOn())grAdim("sec",om);else if(om)grEr(om)}else if(!window.girVar()&&$("menu").style.display!="none")showMenu();else if(om)toast(om);return true}')
# açılışta menü yerine giriş istendiyse
c.deg('function gBonusShow(n){try{','function gBonusShow(n){if(!($("menu").classList.contains("mm")&&$("menu").style.display=="flex"))return setTimeout(()=>gBonusShow(n),2500);try{')
k='window.gAsk=gAsk;';c.deg(k,k+'\nif(window.__girB)setTimeout(()=>{if(!window.girVar())girAc();else showMenu()},0);')
c.yaz()
# --- oyun.js
o=S('js/oyun.js')
o.deg('function showMenu(){window.jsRet=null;','// Oturum anahtarı bu cihazda duruyor mu (internet yokken de doğru bilinir). Depolama kapalıysa giriş ekranı döngüye girmesin diye var sayılır.\nwindow.girVar=()=>{try{for(const S of[localStorage,sessionStorage])for(let i=0;i<S.length;i++){const k=S.key(i);if(/^sb-.+-auth-token$/.test(k)&&(S.getItem(k)||"").length>9)return true}}catch(e){__ce(e);return true}return false};\nfunction showMenu(){window.jsRet=null;')
i=o.s.index('if(!window.__tw){window.__tw=1;');j=o.s.index('typeof OLH!="undefined"&&OLH.closeKb();',i);o.s=o.s[:i]+o.s[j:]
o.deg('music("menu");const m=$("menu");m.style.display="flex";','music("menu");if(!window.girVar()){window.__girB=1;if(window.girAc)girAc();return}if(typeof egtLazim=="function"&&egtLazim())return egtAc(1);if(!window.__gqo){window.__gqo=1;setTimeout(gqOto,3200)}const m=$("menu");m.style.display="flex";')
# grafik kalitesi sorulmaz, cihaz ölçülüp seçilir
i=o.s.index('function gqAsk(cb){');j=o.s.index('{const RGL=document.createElement("div");RGL.id="rgl"',i)
o.s=o.s[:i]+'function gqOto(){try{if(localStorage.getItem("fa_gqs"))return}catch(e){__ce(e);return}if(gqOto.p||document.body.classList.contains("ing"))return;gqOto.p=1;gqBench(b=>{gqOto.p=0;if(gqWeak()||b){GQ=1;saveSet();document.body.classList.add("low","lite")}try{localStorage.setItem("fa_gqs","1")}catch(e){__ce(e)}})}\n'+o.s[j:]
i=o.s.index('function welcomeTut(){');j=o.s.index('\n',i);print('welcomeTut:',o.s[i:j][-160:]);o.s=o.s[:i]+o.s[j+1:]
# ilk hesapta zorunlu eğitim işareti: "0" bekliyor, "1" bitti
o.deg('const TUT={on:0,','const egtIste=v=>{try{v?localStorage.setItem("fa_egt","0"):localStorage.removeItem("fa_egt")}catch(e){__ce(e)}},egtLazim=()=>{try{return localStorage.getItem("fa_egt")==="0"}catch(e){return false}};\nfunction egtAc(){try{localStorage.setItem("fa_egt","1")}catch(e){__ce(e)}showMenu()}\nconst TUT={on:0,')
o.yaz()
s=A(K+'css/oyun.css');yaz(K+'css/oyun.css',s.rstrip('\n')+'\n'+A(D+'giris.css'))
print('giriş yaması tamam')
