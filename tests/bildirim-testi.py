#!/usr/bin/env python3
"""Telefon bildirimleri testi: sahte uygulama köprüsü (FetihNative.bld) ve sahte sunucuyla izin kartı, ayar, çıkış, duyuru ekranı ve davete dokununca odaya giriş.

Gerçek telefon, Firebase ve Supabase kullanılmaz.
Kullanım: python3 -I tests/bildirim-testi.py [1 2 3 4 5 boy]   (verilmezse hepsi)
"""
import os,sys,re,functools,http.server,threading,importlib.util
from playwright.sync_api import sync_playwright
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/'%srv.server_address[1]
HATA=[]
def sayfa(b,en=932,boy=430,dpr=1,zor=1,ek=''):
    g=b.new_page(viewport={'width':en,'height':boy},device_scale_factor=dpr)
    g.on('pageerror',lambda e:HATA.append('sayfa: '+str(e)[:300]) if 'supabase' not in str(e) else 0)
    g.on('console',lambda m:HATA.append('konsol: '+m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else 0)
    g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g.add_init_script("%slocalStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1');%s"%('window.__gkZor=1;' if zor else '',ek))
    g.goto(U);g.wait_for_function("()=>document.querySelector('#menu.mm .mi[data-k=new]')",timeout=30000);return g
SAH="""localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_yil27','u1');if(!sessionStorage.sn){sessionStorage.sn=1;ON}
setInterval(()=>{const e=[...document.querySelectorAll('.cfm .sk')].find(x=>x.textContent=='Sonra');e&&e.click()},400);
window.__N=[];window.__S=[];window.__izin=IZIN;window.__ac=AC;
window.FetihNative={lv:()=>1000000,pv:()=>'',playUpdate(){},install(){},gsi(){},gsOut(){},bld(x){__N.push(x);const d=(a,b)=>setTimeout(()=>faBld(a,b||''),60);
 if(x=='sor'&&__izin=='sorulmadi')__izin=window.__cevap||'var';if(x=='sor'||x=='al')d(__izin=='var'?'ok':'red',__izin=='var'?'TOKEN_1234567890123456789':'');if(x=='sil')d('sil');if(x=='ac'&&__ac){d('ac',JSON.stringify(__ac));__ac=null}}};
if(KAP)delete window.FetihNative;
addEventListener('DOMContentLoaded',()=>{const S={friends:{},friendBoard:async()=>({rows:[]}),msgMine:async()=>[],
 session:async()=>({user:{id:'u1',app_metadata:{provider:'google',providers:['google']},identities:[{provider:'google'}],user_metadata:{nick:'Semih'}}}),wallet:async()=>({gold:50,owned:[],equipped:{}}),dailyLogin:async()=>({claimed:false,gold:50}),
 yilHediye:async()=>({var:false}),bildirimKayit:async(k,h)=>{__S.push(['kayit',k,h]);if(window.__hata)throw new Error('x')},bildirimSil:async k=>{__S.push(['sil',k])},bildirimDuyuru:async(b,m,d)=>{__S.push(['duyuru',b,m,d]);if(!d&&window.__az)throw new Error('az_once');return d?1:42}};
 window.FA_SRV=Object.assign(window.FA_SRV||{},{__supa:new Proxy(S,{get:(o,k)=>k in o?o[k]:typeof k=='string'&&k!='then'?async()=>null:undefined})})});"""
hata=0
def ol(ad,k,x=''):
    global hata;hata+=not k;print('TAMAM' if k else 'HATA ',ad,'' if k else x)
def ac_(b,en=932,boy=430,on='',izin='sorulmadi',ac='null',kap='0',dpr=1):
    return sayfa(b,en,boy,dpr,ek=SAH.replace('ON}',on+'}').replace('IZIN','"%s"'%izin).replace('=AC;','=%s;'%ac).replace('KAP)',kap+')'))
M="localStorage.setItem('fa_blm','1');"
def kart(g,ms=9000):
    try:g.wait_for_selector('.bldk',timeout=ms);return True
    except Exception:return False
LS="k=>localStorage.getItem(k)"
def t1(b):
    g=ac_(b);ol('maç oynamadan sorulmaz',not kart(g,7000));g.evaluate("()=>localStorage.setItem('fa_blm','1')");ol('ilk maçtan sonra sorulur',kart(g))
    g.click('.bldk .nw1');g.wait_for_timeout(1500);ol('Aç: izin istenir, telefon kaydedilir',g.evaluate("()=>__N.includes('sor')&&JSON.stringify(__S)")=='[["kayit","TOKEN_1234567890123456789",true]]',g.evaluate("()=>[__N,__S]"))
    g.wait_for_timeout(6000);ol('kayıt tekrarlanmaz, kart yeniden çıkmaz',g.evaluate("()=>__S.length")==1 and not g.query_selector('.bldk'))
    g.evaluate("()=>showSettings()");ol("Ayarlar'da Tümü seçili",g.evaluate("()=>document.querySelector('#bld .on').textContent")=='Tümü')
    g.click('#bld button[data-i="1"]');g.wait_for_timeout(500);ol('Davetler: hatırlatma kapatılır',g.evaluate("()=>__S.at(-1)[2]")==False,g.evaluate("()=>__S"))
    g.click('#bld button[data-i="0"]');g.wait_for_timeout(500);ol('Kapalı: kayıt silinir',g.evaluate("()=>__S.at(-1)[0]+__N.at(-1)")=='silsil',g.evaluate("()=>[__S,__N]"))
    g.click('#bld button[data-i="2"]');g.wait_for_timeout(600);ol('yeniden açılır',g.evaluate("()=>__S.at(-1)[2]")==True)
def t2(b):
    g=ac_(b,on=M);kart(g);g.click('.bldk .nw2');g.wait_for_timeout(6000);ol('Şimdi Değil: hemen yeniden sorulmaz',not g.query_selector('.bldk') and g.evaluate("()=>__N.includes('sor')")==False)
    g.evaluate("()=>localStorage.setItem('fa_blz',JSON.stringify({n:1,z:Date.now()-7*864e5-1}))");ol('bir hafta sonra bir kez daha',kart(g));g.click('.bldk .nw2');g.evaluate("()=>{const z=JSON.parse(localStorage.fa_blz);z.z=0;localStorage.fa_blz=JSON.stringify(z)}");ol('üçüncü kez sorulmaz',not kart(g,6000))
def t3(b):
    g=ac_(b,on=M);g.evaluate("()=>{window.__cevap='red'}");kart(g);g.click('.bldk .nw1');g.wait_for_timeout(900);ol('Android izni reddedilirse Kapalı olur',g.evaluate(LS,'fa_bld')=='0' and g.evaluate("()=>__S.length")==0 and 'ayar' not in g.evaluate("()=>__N"))
    g.evaluate("()=>showSettings()");g.click('#bld button[data-i="2"]');g.wait_for_timeout(700);ol("reddedilmişken Ayarlar'dan açınca telefon ayarı açılır",'ayar' in g.evaluate("()=>__N") and g.evaluate("()=>document.querySelector('#bld .on').textContent")=='Kapalı')
def t4(b):
    sp=importlib.util.spec_from_file_location('o',os.path.join(KOK,'tests/online-testi.py'));o=importlib.util.module_from_spec(sp);sp.loader.exec_module(o)
    c=b.new_context(viewport={'width':932,'height':430});UU={'u-ev':'Ali','u-mis':'Emre'};P=[]
    for i,n in UU.items():
        p=c.new_page();p.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());p.add_init_script("localStorage.setItem('fa_nick','"+n+"');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_yil27','"+i+"');localStorage.setItem('sb-test-auth-token','0123456789');window.__N=[];window.FetihNative={lv:()=>1000000,pv:()=>'',playUpdate(){},install(){},gsi(){},gsOut(){},bld(x){__N.push(x)}};")
        p.goto(U);p.wait_for_function("()=>document.querySelector('#menu.mm .mi[data-k=new]')",timeout=30000);p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo,.cfm,#gir').forEach(e=>e.remove())");p.evaluate(o.MOCK,[i,n,UU]);P.append(p)
    h,g=P;h.evaluate("()=>OLH.open()");h.wait_for_timeout(1500)
    for m in('Oda Kur','3 Kişilik','Odayı Aç'):o.menu_tikla(h,m)
    k=h.evaluate("()=>{const e=document.querySelector('#menu .code');return e?e.textContent.trim().toLowerCase():''}");ol('oda kuruldu',bool(re.fullmatch('[a-z0-9]{5}',k)),k)
    g.evaluate("()=>{const S=FA_SRV.__supa;S.wallet=async()=>({gold:5,owned:[],equipped:{}});S.dailyLogin=async()=>({claimed:false,gold:5});lkPre('u-mis');window.__sor=setInterval(()=>{const e=[...document.querySelectorAll('.cfm .sk')].find(x=>x.textContent=='Sonra');e&&e.click()},300)}");g.wait_for_timeout(1500)
    g.evaluate("()=>faBld('ac',JSON.stringify({tur:'davet',kod:'<img>'}))");g.wait_for_timeout(3500);ol('bozuk davet yok sayılır',g.evaluate("()=>document.querySelector('#menu').classList.contains('mm')"))
    g.evaluate("()=>faBld('yeni','')");ol('uygulama açıkken dokununca veri istenir',g.evaluate("()=>__N.at(-1)")=='ac')
    g.evaluate("k=>faBld('ac',JSON.stringify({tur:'davet',oda:'x',kod:k}))",k)
    try:h.wait_for_function("()=>document.querySelector('#menu').textContent.includes('Emre')",timeout=15000);ok=True
    except Exception:ok=False
    ol('davete dokunan odaya girer',ok,g.evaluate("()=>document.querySelector('#menu').textContent.slice(0,200)"));c.close()
def t5(b):
    g=ac_(b,on=M,kap='1');ol('tarayıcıda hiç sorulmaz',not kart(g,7000));g.evaluate("()=>showSettings()");ol('tarayıcıda ayar görünmez',not g.query_selector('#bld'))
    g=ac_(b,on="localStorage.setItem('fa_bld','2');localStorage.setItem('fa_blk','{\"u\":\"u1\",\"k\":\"T\",\"h\":true,\"z\":1}');",izin='red');g.wait_for_timeout(7000);ol('telefon ayarından kapatılmışsa kayıt silinir',g.evaluate("()=>JSON.stringify(__S)")=='[["sil","T"]]',g.evaluate("()=>[__S,__N]"))
def boy(b):
    for en,by in((667,375),(844,390),(932,430),(1180,820)):
        g=ac_(b,en,by,on=M);kart(g);r=g.evaluate("()=>{const a=document.querySelector('.bldk').getBoundingClientRect();return[a.left>=0&&a.top>=0&&a.right<=innerWidth&&a.bottom<=innerHeight,[...document.querySelectorAll('.bldk *')].every(x=>x.scrollWidth<=x.clientWidth+1||getComputedStyle(x).display=='inline')]}");ol('%dx%d kart sığıyor'%(en,by),r[0] and r[1],r);g.screenshot(path='bld_%d.png'%en);g.close()
        g=ac_(b,en,by);g.evaluate("()=>showSettings()");g.wait_for_timeout(300);r=g.evaluate("()=>{const s=document.querySelector('#bld');s.scrollIntoView();const a=s.getBoundingClientRect();return a.right<=innerWidth&&[...s.children].every(x=>x.scrollWidth<=x.clientWidth+1)}");ol('%d ayar satırı sığıyor'%en,r);g.close()
def t6(b):
    g=ac_(b,on="localStorage.setItem('fa_bld','2');",izin='var');g.evaluate("()=>{localStorage.setItem('fa_adm','1');window.__az=0}")
    g.evaluate("()=>duyuruPanel()");g.fill('#dyb','Yeni sezon');g.fill('#dym','Haydi fethe');T=lambda m:(g.evaluate("m=>[...document.querySelectorAll('#menu .mi')].find(x=>x.textContent.includes(m)).click()",m),g.wait_for_timeout(300),g.evaluate("()=>document.querySelector('#er').textContent"))[2]
    D="()=>JSON.stringify(__S.filter(x=>x[0]=='duyuru'))"
    ol('deneme yalnızca kendine',T('Kendime Dene').startswith('Gönderildi') and g.evaluate(D)=='[["duyuru","Yeni sezon","Haydi fethe",true]]',g.evaluate(D))
    ol('herkese göndermeden önce onay ister','bir kez daha' in T('Herkese Gönder') and g.evaluate("()=>__S.filter(x=>x[0]=='duyuru').length")==1)
    g.fill('#dym','Haydi fethe!');ol('metin değişirse yeniden onay ister','bir kez daha' in T('Herkese Gönder'))
    ol('ikinci dokunuşta gider','42 oyuncuya' in T('Herkese Gönder'));g.evaluate("()=>{window.__az=1}");T('Herkese Gönder');ol('12 saat sınırı anlatılır','12 saat' in T('Herkese Gönder'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--mute-audio','--disable-gpu','--disable-webgl'])
    for f in sys.argv[1:] or['1','2','3','4','5','6','boy']:{'1':t1,'2':t2,'3':t3,'4':t4,'5':t5,'6':t6,'boy':boy}[f](b)
S=[h for h in HATA if '404' not in h]
if S:print('HATA  sayfa hatası',S[:5])
print('SONUÇ:','TAMAM' if not hata and not S else 'HATA');sys.exit(1 if hata or S else 0)
