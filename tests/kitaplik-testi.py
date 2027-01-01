#!/usr/bin/env python3
"""Supabase kitaplığının kendisiyle (vendor/supabase/supabase.js) oturum, istek ve kanal denemesi (~1 dk).
Öteki testler kitaplığın yerine taklidini koyar; burada gerçek dosya çalışır, yalnızca sunucu yereldir. İnternete bağlanmaz.
Kitaplık güncellenince çalıştır: python3 -I tests/kitaplik-testi.py [çıkış kanal kesinti istek] [--kok=KLASÖR]"""
import sys,os,re,json,time,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from playwright.sync_api import sync_playwright
A=[a for a in sys.argv[1:] if not a.startswith('--')];KOK=next((a[6:] for a in sys.argv if a.startswith('--kok=')),os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HATA=[]
def bak(ad,ok,ek=''):
    print('  %s %s%s'%('TAMAM' if ok else 'HATA ',ad,'' if ek=='' else '  [%s]'%str(ek)[:300]),flush=True)
    if not ok:HATA.append(ad)
class H(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),partial(H,directory=KOK));threading.Thread(target=sv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%sv.server_port
REF=re.search(r'URL_="https://([a-z0-9]+)\.supabase\.co"',open(KOK+'/js/sunucu.js',encoding='utf-8').read()).group(1);AK='sb-%s-auth-token'%REF
ID='11111111-2222-4333-8444-555555555555'
def kul(nick='Deneme'):return {'id':ID,'aud':'authenticated','role':'authenticated','email':'d@ornek.test','app_metadata':{'provider':'google','providers':['google']},'user_metadata':{'nick':nick},'identities':[{'id':'1','provider':'google','user_id':ID,'identity_data':{}}],'created_at':'2026-01-01T00:00:00Z'}
def oturum(n,sure=3600):return {'access_token':'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0.j%d'%n,'refresh_token':'y%d'%n,'token_type':'bearer','expires_in':sure,'expires_at':int(time.time())+sure,'user':kul()}
class Sahte:
    """Sunucu: d = o anki davranış (yenile: 0 normal, 1 bağlantı kopar, başka sayı o durum kodu)"""
    def __init__(s):s.istek=[];s.yenile=0;s.rpc=0;s.kulgec=0;s.n=1;s.konu={};s.ayril=0;s.dis=[];s.bekle=[]
    def http(s,r):
        q=r.request;u=q.url;B={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
        if q.method=='OPTIONS':return r.fulfill(status=204,headers=B)
        yol=u.split('.supabase.co',1)[1].split('?')[0];s.istek.append((q.method,yol,dict(q.headers),time.time()))
        ver=lambda k,b:r.fulfill(status=k,headers=dict(B,**{'content-type':'application/json'}),body=json.dumps(b))
        if yol=='/auth/v1/token':
            if s.yenile==1:return r.abort()
            if s.yenile:return ver(s.yenile,{'code':s.yenile,'error_code':'refresh_token_not_found' if s.yenile==400 else 'x','msg':'deneme'})
            s.n+=1;return ver(200,oturum(s.n))
        if yol=='/auth/v1/logout':return r.fulfill(status=204,headers=B)
        if yol=='/auth/v1/user':
            if q.method=='PUT' and s.kulgec:s.bekle.append(r);return
            return ver(200,kul())
        if yol.startswith('/rest/v1/'):
            if s.rpc and ('deneme_' in yol or 'dev_msgs' in yol):return r.abort() if s.rpc==1 else ver(s.rpc,{'message':'deneme'})
            return ver(200,[] if '/rpc/' not in yol else None) if 'deneme_' in yol or '/rpc/' not in yol else ver(404,{'code':'PGRST202','message':'Could not find the function'})
        return ver(404,{})
    def soket(s,w):
        def al(m):
            if isinstance(m,bytes):return
            jr,ref,konu,ol,ic=json.loads(m);y=lambda:w.send(json.dumps([jr,ref,konu,'phx_reply',{'status':'ok','response':{}}]))
            if ol=='phx_join':s.konu[konu]=s.konu.get(konu,0)+1
            if ol=='phx_leave' and s.ayril:return
            if ol in('phx_join','phx_leave','heartbeat','access_token','presence'):y()
        w.on_message(al)
def sayfa(b,T,ot=None):
    c=b.new_context(viewport={'width':900,'height':430},service_workers='block')
    c.route(re.compile(r'^https?://(?!127\.0\.0\.1)'),lambda r:(T.dis.append(r.request.url),r.abort()))
    c.route('https://%s.supabase.co/**'%REF,T.http);c.route_web_socket(re.compile(r'^wss://%s\.supabase\.co/'%REF),T.soket)
    c.route('**/version.json*',lambda r:r.fulfill(body='{"v":"1","apk":6}',content_type='application/json'))
    o=ot or oturum(1);c.add_init_script("if(!localStorage.getItem('kur')){localStorage.setItem('kur','1');for(const[k,v]of Object.entries(%s))localStorage.setItem(k,v)}"%json.dumps({AK:json.dumps(o),'fa_nick':'Deneme','fa_tk7':'1','fa_tut':'1','fa_egt':'1','fa_rn':'9999','fa_gqs':'1'}))
    p=c.new_page();p.hata=[];p.on('pageerror',lambda e:p.hata.append(str(e)[:200]));p.goto(U);p.wait_for_function("()=>window.FA_SRV&&FA_SRV.__supa",timeout=30000);p.wait_for_timeout(1500);return p
J=lambda p,f:p.evaluate("async()=>{const t=performance.now();try{const r=await("+f+")();return{ok:r===undefined?null:r,ms:performance.now()-t}}catch(e){return{hata:String(e&&e.message||e),ms:performance.now()-t}}}")
def b_cikis(b):
    "Çıkışta yarım kalan kayıt oturumu geri getirmez"
    T=Sahte();p=sayfa(b,T);T.kulgec=1;say=0
    for i in range(4):
        p.evaluate("([k,o])=>{localStorage.setItem(k,o);FA_SRV.__supa.syncSet({d:1}).catch(()=>{})}",[AK,json.dumps(oturum(50+i))])
        for _ in range(40):
            if T.bekle:break
            p.wait_for_timeout(50)
        p.evaluate("()=>{window.__c=FA_SRV.__supa.signOut().then(()=>FA_SRV.__supa.session()).then(x=>!!x)}");p.wait_for_timeout(250)
        for r in T.bekle:r.fulfill(status=200,headers={'access-control-allow-origin':'*','content-type':'application/json'},body=json.dumps(kul()))
        T.bekle.clear();r=p.evaluate("()=>window.__c");p.wait_for_timeout(300);say+=r is False and not p.evaluate("k=>!!localStorage.getItem(k)",AK)
    bak('profil kaydı sürerken çıkınca oturum kapalı kalıyor (4 deneme)',say==4,say);bak('kayıt isteği gerçekten yolda idi',sum(x[0]=='PUT' for x in T.istek)>=4);bak('sayfa hatası yok',not p.hata,p.hata);p.context.close()
def b_kanal(b):
    "Aynı adlı kanal kapatılıp yeniden açılır"
    T=Sahte();p=sayfa(b,T);p.evaluate("()=>{window.ac=()=>FA_SRV.__oda.kanal('kisi:deneme',{al(){}})}")
    r=J(p,"async()=>{window.k=await ac();return k.hazir()}");bak('kanal açılıyor',r.get('ok') is True,r)
    r=J(p,"async()=>{k.kapat();window.k=await ac();return k.hazir()}");bak('kapatıp hemen açmak',r.get('ok') is True and r['ms']<1500,r)
    r=J(p,"async()=>{window.k2=await ac();return k2.hazir()}");bak('açıkken yenisi istenince yenisi geçerli oluyor',r.get('ok') is True and r['ms']<1500,r)
    r=J(p,"async()=>{const c=FA_SRV.__oda;for(let i=0;i<4;i++){k2.kapat();window.k2=await ac()}return k2.hazir()}");bak('art arda dört kez',r.get('ok') is True and r['ms']<2500,r)
    T.ayril=1;r=J(p,"async()=>{k2.kapat();window.k2=await ac();return k2.hazir()}");bak('kapanma onayı hiç gelmese de en çok 3 sn sonra açılıyor',r.get('ok') is True and r['ms']<3000,r)
    bak('sayfa hatası yok',not p.hata,p.hata);p.context.close()
def b_kesinti(b):
    "Oturumun süresi bağlantı yokken dolarsa"
    T=Sahte();p=sayfa(b,T);eski=lambda:p.evaluate("k=>{const o=JSON.parse(localStorage.getItem(k));o.expires_at=Math.floor(Date.now()/1e3)-10;localStorage.setItem(k,JSON.stringify(o))}",AK)
    T.yenile=503;eski();r=J(p,"async()=>!!(await FA_SRV.__supa.session())");bak('sunucu arızasında oturum kaydı silinmiyor',r.get('ok') is False and p.evaluate("k=>!!localStorage.getItem(k)",AK),r)
    T.yenile=0;t=time.time();ok=False
    while time.time()-t<12 and not ok:
        ok=J(p,"async()=>!!(await FA_SRV.__supa.session())").get('ok') is True
        if not ok:p.wait_for_timeout(300)
    bak('sunucu düzelince oturum 3 sn içinde geri geliyor',ok and time.time()-t<3,'%.1f sn'%(time.time()-t))
    T.yenile=400;eski();r=J(p,"async()=>!!(await FA_SRV.__supa.session())");p.wait_for_timeout(300);bak('sunucunun kapattığı oturum kapanıyor',r.get('ok') is False and not p.evaluate("k=>!!localStorage.getItem(k)",AK),r);bak('sayfa hatası yok',not p.hata,p.hata);p.context.close()
def b_istek(b):
    "İstekler bir kez gider, dış adrese bağlanılmaz"
    T=Sahte();p=sayfa(b,T)
    for d,ad in((1,'bağlantı koparsa'),(503,'sunucu 503 dönerse')):
        T.rpc=d;T.istek.clear();r=J(p,"()=>FA_SRV.__oda.rpc('deneme_yaz',{a:1})");p.wait_for_timeout(200);n=sum('deneme_yaz' in x[1] for x in T.istek);bak(ad+' yazan istek yinelenmiyor',n==1 and bool(r.get('hata')),(n,r))
        T.istek.clear();r=J(p,"()=>FA_SRV.__supa.msgMine()");p.wait_for_timeout(1500);n=sum('dev_msgs' in x[1] for x in T.istek);bak(ad+' okuma isteği kendiliğinden yinelenmiyor',n==1,(n,r))
    T.rpc=0;T.istek.clear();J(p,"()=>FA_SRV.__oda.rpc('deneme_yaz',{a:1})");h=next((x[2] for x in T.istek if 'deneme_yaz' in x[1]),{});bak('istek oturumun kimliğiyle gidiyor',h.get('authorization','').startswith('Bearer eyJ') and h.get('apikey','').startswith('sb_publishable_'))
    s=re.search(r'supabase-js/([\d.]+)',h.get('x-client-info',''));v=re.search(r'Supabase kitaplığı ([\d.]+)',open(KOK+'/CLAUDE.md',encoding='utf-8').read());bak('çalışan sürüm belgedekiyle aynı',bool(s and v) and s.group(1)==v.group(1),s and s.group(1))
    dis=[x for x in T.dis if 'accounts.google.com' not in x];bak('bilinmeyen dış adrese istek yok',not dis,dis);bak('sayfa hatası yok',not p.hata,p.hata);p.context.close()
B={'çıkış':b_cikis,'kanal':b_kanal,'kesinti':b_kesinti,'istek':b_istek}
with sync_playwright() as pw:
    yol='/opt/pw-browsers/chromium';b=pw.chromium.launch(**({'executable_path':yol} if os.path.exists(yol) else {'channel':'chrome'}),args=['--no-sandbox'])
    for n in(A or B):
        print('['+n+'] '+B[n].__doc__,flush=True)
        try:B[n](b)
        except Exception as e:bak(n+' durdu: '+str(e)[:300],False)
    b.close()
sv.shutdown();print('SONUÇ:','BAŞARILI' if not HATA else '%d HATA'%len(HATA));sys.exit(1 if HATA else 0)
