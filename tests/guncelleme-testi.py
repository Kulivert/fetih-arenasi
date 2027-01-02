#!/usr/bin/env python3
"""Kendiliğinden güncelleme testi: numara aynı kalsa da yeni yapı, oyun açılınca ya da arka plandan dönünce kurulur; kullanırken, odadayken ve davette kurulmaz.
Kullanım: python3 -I tests/guncelleme-testi.py"""
import os,re,sys,shutil,json,tempfile,threading
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=tempfile.mkdtemp();HATA=[]
for ad in('a','b'):
    d=T+'/'+ad;os.makedirs(d)
    for f in('css','js','data','vendor'):shutil.copytree(K+'/'+f,d+'/'+f)
    for f in('index.html','sw.js','version.json','manifest.webmanifest','icon-192.png','apple-touch-icon.png'):shutil.copy(K+'/'+f,d)
s=open(T+'/b/index.html',encoding='utf-8').read();y=re.search(r'data-y="(\w{10})"',s).group(1)
open(T+'/b/index.html','w',encoding='utf-8').write(s.replace(y,'yeniyapi01'))
j=json.load(open(T+'/b/version.json'));assert j['y']==y,'version.json ile data-y uyuşmuyor';j['y']='yeniyapi01';json.dump(j,open(T+'/b/version.json','w'))
s=open(T+'/b/sw.js',encoding='utf-8').read();open(T+'/b/sw.js','w',encoding='utf-8').write(s.replace(y,'yeniyapi01'))
for f in('index.html','sw.js','version.json'):os.utime(T+'/a/'+f,(1.7e9,1.7e9)) # sunucu 'değişmedi' (304) demesin
kok=['a']
class H(SimpleHTTPRequestHandler):
    def translate_path(s,p):p=p.split('?')[0].split('#')[0];return T+'/'+kok[0]+(p if p!='/' else '/index.html')
    def log_message(s,*a):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%sv.server_port
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA',ad,'' if ok else ek)
    if not ok:HATA.append(ad)
Y="()=>document.documentElement.dataset.y";GIT="()=>{window.__gz=1;Object.defineProperty(document,'hidden',{configurable:true,get:()=>!!window.__gz});document.dispatchEvent(new Event('visibilitychange'))}"
DON="()=>{window.__gz=0;VJT=0;document.dispatchEvent(new Event('visibilitychange'))}"
def don(g,sn=3400):g.evaluate(GIT);g.wait_for_timeout(sn);g.evaluate(DON)
def yeni(g,t=25000):
    try:g.wait_for_function("()=>document.documentElement.dataset.y=='yeniyapi01'&&document.readyState=='complete'",timeout=t);return True
    except Exception:return False
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else pw.chromium.launch(channel='chrome')
    def ac(ua=None):
        kok[0]='a';c=b.new_context(viewport={'width':844,'height':390},**({'user_agent':ua} if ua else {}));g=c.new_page();g.hh=[];g.on('pageerror',lambda e:g.hh.append(str(e)[:200]))
        g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        g.add_init_script("localStorage.setItem('sb-test-auth-token',JSON.stringify({user:{id:'x'}}));localStorage.setItem('fa_tk7','1')");g.goto(U)
        g.wait_for_function("()=>window.FA_SRV&&FA_SRV.__supa&&typeof chkUpd=='function'&&document.querySelector('#menu.mm')",timeout=40000);g.evaluate("()=>{document.body.classList.remove('egm');UPI=1}");return c,g
    for ad,ua in(('tarayıcı',None),('Android uygulaması','Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile FetihApp')):
        c,g=ac(ua);bak(ad+': yeni yapı yokken dönünce yenilenmez',(don(g),g.evaluate("()=>{window.__iz=1}"),g.wait_for_timeout(1500),g.evaluate("()=>window.__iz===1&&!window.__updR"))[-1])
        kok[0]='b';g.evaluate("()=>{UPN=0;UPD=0;VJT=0;return chkUpd()}");g.wait_for_timeout(900)
        bak(ad+': oyun açıkken araya girmez, düğme çıkmaz',g.evaluate("()=>window.__iz===1&&!window.__updR&&!document.getElementById('updb')&&!/Yeni sürüm/.test(document.getElementById('menu').innerText)"))
        g.evaluate("()=>{OL.on=1}");don(g);g.wait_for_timeout(1200);bak(ad+': odadayken kurulmaz',g.evaluate("()=>window.__iz===1&&!window.__updR"));g.evaluate("()=>{OL.on=0;UPN=0}")
        g.evaluate("()=>{window.__dvt=Date.now()}");don(g);g.wait_for_timeout(1200);bak(ad+': davete dokununca kurulmaz',g.evaluate("()=>window.__iz===1&&!window.__updR"));g.evaluate("()=>{window.__dvt=0;UPN=0}")
        g.evaluate("()=>{const e=document.createElement('div');e.className='cfm';e.id='dnm';document.body.appendChild(e)}");don(g);g.wait_for_timeout(1200);bak(ad+': pencere açıkken kurulmaz',g.evaluate("()=>window.__iz===1&&!window.__updR"));g.evaluate("()=>{document.getElementById('dnm').remove();UPN=0}")
        g.evaluate("()=>showSettings()");don(g);g.wait_for_timeout(1200);bak(ad+': ana menü dışındayken kurulmaz',g.evaluate("()=>window.__iz===1&&!window.__updR"));g.evaluate("()=>{UPN=0;showMenu()}");g.wait_for_timeout(700)
        don(g);bak(ad+': arka plandan dönünce kendiliğinden kurulur',yeni(g),g.evaluate(Y))
        g.wait_for_timeout(2500);g.evaluate("()=>{window.__iz=2}");don(g);g.wait_for_timeout(1500);bak(ad+': ikinci kez yenilenmez',g.evaluate("()=>window.__iz===2&&!window.__updR"));bak(ad+': sayfa hatası yok',not g.hh,g.hh[:3]);c.close()
    c,g=ac();g.evaluate("()=>navigator.serviceWorker.ready.then(()=>1)");g.wait_for_function("()=>navigator.serviceWorker.controller",timeout=30000);kok[0]='b';g.close();g=c.new_page();g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());g.goto(U);bak('kapatıp açınca yeni yapı gelir',yeni(g),g.evaluate(Y))
    g.wait_for_function("()=>navigator.serviceWorker&&navigator.serviceWorker.controller",timeout=20000);g.wait_for_function("async()=>{const k=await caches.keys();return k.length===1&&/yeniyapi01/.test(k[0])}",timeout=40000);c.set_offline(True);g.reload();g.wait_for_timeout(2500);bak('internetsiz de yeni yapı açılır',g.evaluate(Y)=='yeniyapi01',g.evaluate(Y));c.close()
    # site yeni, sayfa eski kalırsa (dağıtım gecikmesi) döngüye girmez
    c,g=ac();kok[0]='a';n=[];g.on('load',lambda p:n.append(1));g.route('**/version.json*',lambda r:r.fulfill(body=json.dumps(dict(j,y='baskayapi1')),content_type='application/json'));don(g);g.wait_for_timeout(9000);don(g);g.wait_for_timeout(4000);bak('dağıtım gecikirse en çok bir kez yenilenir',len(n)==1,n);c.close();b.close()
shutil.rmtree(T,ignore_errors=True)
print('SONUÇ:','TAMAM' if not HATA else 'HATA (%d)'%len(HATA));sys.stdout.flush();os._exit(1 if HATA else 0)
