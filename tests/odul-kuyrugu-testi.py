# Gönderilemeyen maç sonuçlarının sırası (fa_bt) ve arka planda susan geç sonuç sorgusu (gecBak). ~1 dk, sahte sunucuyla.
# Kullanım: python3 -I tests/odul-kuyrugu-testi.py
import sys,json
P0=__file__.replace('odul-kuyrugu-testi','isi-testi');t=open(P0,encoding='utf-8').read();sys.argv=[P0];g={'__name__':'x','__file__':P0};exec(compile(t[:t.index('class Mac:')],'t','exec'),g)
from playwright.sync_api import sync_playwright
HT=0
def bak(ad,ok,ek=''):
    global HT
    if ok:print('TAMAM',ad)
    else:HT+=1;print('HATA ',ad,str(ek)[:600])
# sahte sunucu: __A sıradaki biletler, __M bilete göre yanıt ('ag' ağ hatası: null, 'red' sunucu reddi: hata fırlatır), __K gelen kapatma istekleri, __L geç sonuç istekleri
# 15 saniyelik gerçek zamanlayıcı 300 ms'ye indirilir, gecBak'ı oyunun kendisi çağırır; __gizli sayfayı arka planda gösterir
ON="""if(self===top){const si=window.setInterval.bind(window);window.setInterval=(f,t,...a)=>si(f,t===15000?300:t,...a);
 window.__gizli=false;Object.defineProperty(document,'hidden',{configurable:true,get:()=>window.__gizli});
 window.__A=['b1','b2','b3','b4'];window.__M={};window.__K=[];window.__L=[];window.__uid='u1';
 addEventListener('DOMContentLoaded',()=>{const S={friends:{},msgMine:async()=>[],friendBoard:async()=>({rows:[]}),session:async()=>({user:{id:window.__uid}}),goldEarn:async()=>null,matchOpen:async()=>window.__A.shift(),
  matchClose:async(t,o)=>{const m=window.__M[t]||(navigator.onLine?'ok':'ag');window.__K.push([t,m,o&&o.place]);if(m==='red')throw new Error('Geçersiz istek');return m==='ag'?null:{gold:500,added:+t.slice(1)*11,xp:300,xm:300,xadd:0}},
  matchLate:async t=>{window.__L.push(t);return{wait:true}},wallet:async()=>({gold:458,owned:[],equipped:{}})};
  window.FA_SRV=Object.assign(window.FA_SRV||{},{__supa:new Proxy(S,{get:(o,k)=>k in o?o[k]:typeof k=='string'&&k!='then'?async()=>null:undefined})});
  window.__tst=[];new MutationObserver(l=>l.forEach(m=>{const x=(m.target.textContent||'').match(/Maç ödülün geldi: \\+\\d+/g);if(x)x.forEach(y=>{if(!window.__tst.includes(y))window.__tst.push(y)})})).observe(document.body,{childList:true,subtree:true,characterData:true})})}"""
SIRA="()=>{const x=JSON.parse(localStorage.getItem('fa_bt')||'[]');return Array.isArray(x)?x.map(o=>o.t):['tek:'+x.t]}"
def sayfa(b,ek=''):
    c=b.new_context(viewport={'width':932,'height':430},has_touch=True,service_workers='block');p=c.new_page();p.er=[];p.on('pageerror',lambda e:p.er.append(str(e)[:300]))
    c.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6,"google":1}',content_type='application/json') if 'version.json' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    p.add_init_script(g['INIT']+"try{localStorage.setItem('fa_tk7','1')}catch(e){};"+ON+ek);p.goto(g['U']);p.wait_for_timeout(3700);return c,p
def mac(p):  # gerçek maç sonu yolu: bilet alınır, maç biter, showEnd sonucu gönderir
    n=p.evaluate("()=>{window.__n0=__K.length;const a=__A.length;document.querySelectorAll('.ovl,.jsel,.cfm').forEach(e=>e.remove());M4REQ=false;M4ON=false;$('menu').style.display='none';TUT.on=false;DF=1;BJ=1;start();return a}")
    p.wait_for_function("a=>__A.length<a",arg=n,timeout=8000);p.wait_for_selector('.jsel .jtl',timeout=8000)
    p.evaluate("()=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());ph='war';round=ROUNDS;const v=[3600,3500,1200];elim=[false,false,false];RG.forEach((r,i)=>{r.cap=false;r.hp=0;r.v=0;r.o=i<3?i:0});bonus=[0,0,0];v.forEach((x,i)=>RG[i].v=x);draw();MAC.q=19;MAC.ok=10;showEnd(0,SC(0),false)}")
    p.wait_for_function("()=>__K.length>=__n0+1",timeout=8000)
# saklanan sonuçlar 15 saniyeden eski görünsün (beklemeden), bağlantı geri gelsin
def bagla(c,p):
    p.evaluate("()=>{let x=JSON.parse(localStorage.getItem('fa_bt')||'[]');(Array.isArray(x)?x:[x]).forEach(o=>o.z-=20000);localStorage.setItem('fa_bt',JSON.stringify(x));__K.length=0;__tst.length=0}")
    c.set_offline(False);p.wait_for_timeout(3200)
def sakla(p,l):p.evaluate("l=>localStorage.setItem('fa_bt',JSON.stringify(l.map?l.map(o=>({...o,z:Date.now()-o.y*1000})):{...l,z:Date.now()-l.y*1000}))",l)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    # 1. iki maç bağlantı yokken biter
    c,p=sayfa(b);c.set_offline(True);mac(p);p.wait_for_timeout(300);bak('çevrimdışı biten ilk maç saklanır',p.evaluate(SIRA)==['b1'],p.evaluate(SIRA))
    mac(p);p.wait_for_timeout(300);bak('ikinci maç ilkini ezmez, sona eklenir',p.evaluate(SIRA)==['b1','b2'],p.evaluate(SIRA))
    p.wait_for_timeout(13000)  # iki maçın kendi denemeleri (0, 3, 9 sn) bitsin
    bak('kendi denemeleri ağ hatasıyla biter, ikisi de sırada kalır',p.evaluate(SIRA)==['b1','b2'] and p.evaluate("()=>__K.every(k=>k[1]==='ag')"),p.evaluate("()=>__K"))
    bagla(c,p);p.wait_for_timeout(2000);yz="()=>[...document.querySelectorAll('.tst')].map(e=>e.textContent).join()"
    bak('ilk ödülün yazısı okunacak kadar kalır, ikinci sonuç sırasını bekler','+11' in p.evaluate(yz) and p.evaluate(SIRA)==['b2'],[p.evaluate(yz),p.evaluate(SIRA)])
    p.wait_for_timeout(1700);bak('sonra ikinci ödülün yazısı çıkar','+22' in p.evaluate(yz),p.evaluate(yz));K=p.evaluate("()=>__K.map(k=>k[0])");bak('bağlantı gelince ikisi de sırayla, birer kez gönderilir',K==['b1','b2'],K)
    bak('sıra boşalır',p.evaluate("()=>localStorage.getItem('fa_bt')") is None);T=p.evaluate("()=>__tst");bak('iki maçın ödülü de gösterilir',T==['Maç ödülün geldi: +11','Maç ödülün geldi: +22'],T)
    p.evaluate("()=>dispatchEvent(new Event('online'))");p.wait_for_timeout(2600);bak('bağlantı yeniden gelince aynı sonuç ikinci kez gitmez',len(p.evaluate("()=>__K"))==2,p.evaluate("()=>__K"))
    # bekleyen sonuç varken yeni maç başarıyla biterse bekleyen silinmez
    sakla(p,[{'u':'u1','t':'b9','o':{},'y':60}]);mac(p);p.wait_for_timeout(500);bak('yeni maçın başarısı bekleyen eski sonucu silmez',p.evaluate(SIRA)==['b9'],p.evaluate(SIRA));bak('çevrimdışı maçlarda sayfa hatası yok',not p.er,p.er);c.close()
    # 2. ayrı ayrı sonuçlar: ağ hatası kalır, ret düşer, eskisi atılır, başka hesabınki ve yeni biten beklenir
    c,p=sayfa(b);p.evaluate("()=>{__M={b1:'ag',b2:'red'};__K.length=0}")
    sakla(p,[{'u':'u1','t':'b1','o':{},'y':60},{'u':'u1','t':'b2','o':{},'y':60},{'u':'u1','t':'b3','o':{},'y':60},{'u':'u1','t':'b5','o':{},'y':5*3600+5},{'u':'u2','t':'b6','o':{},'y':60},{'u':'u1','t':'b7','o':{},'y':0}])
    p.evaluate("()=>dispatchEvent(new Event('online'))");p.wait_for_timeout(2800);K=p.evaluate("()=>__K.map(k=>k[0])")
    bak('sıradaki her sonuç kendi başına denenir',K==['b1','b2','b3'],K);bak('ağ hatası sırada kalır; reddedilen, gönderilen ve 5 saatten eski olan düşer; başka hesabınki ve yeni biten bekler',p.evaluate(SIRA)==['b1','b6','b7'],p.evaluate(SIRA))
    p.evaluate("()=>{__M={};__K.length=0;localStorage.setItem('fa_bt',JSON.stringify({u:'u1',t:'b8',o:{place:1},z:Date.now()-60000}));dispatchEvent(new Event('online'))}");p.wait_for_timeout(5000)  # önceki gönderim sürerken gelen çağrı da unutulmaz
    bak('eski sürümün tek kaydı da gönderilir',p.evaluate("()=>__K.map(k=>k[0])")==['b8'] and p.evaluate("()=>localStorage.getItem('fa_bt')") is None,p.evaluate("()=>[__K,localStorage.getItem('fa_bt')]"));
    # iki gönderim arasında hesap değişirse kalan sonuç yeni hesapla gönderilmez
    sakla(p,[{'u':'u1','t':'b1','o':{},'y':60},{'u':'u1','t':'b2','o':{},'y':60}]);p.evaluate("()=>{__K.length=0;dispatchEvent(new Event('online'))}");p.wait_for_timeout(2800);p.evaluate("()=>{__uid='u2'}");p.wait_for_timeout(4000)
    bak('arada hesap değişirse kalan sonuç kendi hesabını bekler',p.evaluate("()=>__K.map(k=>k[0])")==['b1'] and p.evaluate(SIRA)==['b2'],p.evaluate("()=>[__K,localStorage.getItem('fa_bt')]"));bak('ayrı sonuçlarda sayfa hatası yok',not p.er,p.er);c.close()
    # 3. geç sonuç sorgusu: ekranda sorar, arka planda susar, dönünce yeniden sorar
    c,p=sayfa(b);p.evaluate("()=>{document.querySelectorAll('.ovl,.cfm,.jsel').forEach(e=>e.remove());localStorage.setItem('fa_gec',JSON.stringify([{t:'g1',u:'u1',mid:'m1',o:{},s:{},z:Date.now()}]));__L.length=0}")
    p.wait_for_timeout(1500);n=p.evaluate("()=>__L.length");bak('ekrandayken geç sonuç sorulur',n>=3,n)
    p.evaluate("()=>{__gizli=true}");p.wait_for_timeout(200);p.evaluate("()=>{__L.length=0}");p.wait_for_timeout(2000);p.evaluate("()=>gecBak()");n=p.evaluate("()=>__L.length");bak('arka plandayken hiç istek gitmez',n==0,n)
    bak('bekleyen maç arka planda silinmez',p.evaluate("()=>JSON.parse(localStorage.getItem('fa_gec')).length")==1)
    p.evaluate("()=>{__gizli=false}");p.wait_for_timeout(1500);n=p.evaluate("()=>__L.length");bak('geri dönünce yeniden sorulur',n>=3,n);bak('geç sonuçta sayfa hatası yok',not p.er,p.er);c.close();b.close()
print('SONUÇ:','TAMAM' if not HT else '%d HATA'%HT);sys.exit(1 if HT else 0)
