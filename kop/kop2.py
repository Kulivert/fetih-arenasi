# kısa kopma denemesi: python3 -I kop.py KÖK m4(0/1) mis|ev TEKRAR
import sys,re,threading,functools,json,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K,M4,KP,N=sys.argv[1],sys.argv[2]=='1',sys.argv[3],int(sys.argv[4])
T=open(K+'/tests/online-testi.py',encoding='utf-8').read();MOCK=re.search(r'MOCK = r"""(.*?)"""',T,re.S)[1];OYNA=re.search(r'OYNA = r"""(.*?)"""',T,re.S)[1]
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1]
TIK="t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')));if(x)x.click();return !!x}"
LG="()=>{window.__L=[];window.__T0=Date.now();window.__lg=(n,x)=>{if(n=='hb'){const k=x;if(window.__hbk===k)return;window.__hbk=k}__L.push([Date.now()-__T0,n,String(x).slice(0,300)])}}"
DURUM="()=>({on:OL.on,g:OL.g,ph,ad:(M4?M4P:NM).map(String),bot:(M4?B4:BOT).slice(),G:OL.G})"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);iyi=0
    for t in range(N):
        x=b.new_context(viewport={'width':900,'height':700});US={'u-ev':'Ali','u-mis':'Emre'};P=[]
        for u,a in US.items():
            p=x.new_page();p.goto(U);p.wait_for_timeout(1500);p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove())");p.evaluate(MOCK,[u,a,US]);p.evaluate(LG);p.evaluate('()=>OLH.open()');p.wait_for_timeout(600);P.append(p)
        h,g=P
        for m in('Oda Kur','Takım Savaşı' if M4 else '3 Kişilik','Odayı Aç'):
            assert h.evaluate(TIK,m),m
            h.wait_for_timeout(700)
        k=h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()");g.evaluate("c=>OLH.join(c,'')",k);g.wait_for_timeout(2500);h.evaluate(TIK,'Oyunu Başlat');h.wait_for_timeout(400);h.evaluate("()=>{const b=document.querySelector('#tmbq button');b&&b.click()}");h.wait_for_timeout(2500)
        for p in P:p.evaluate(OYNA)
        h.wait_for_timeout(9000+t%4*1300)
        ke,o=(h,g) if KP=='ev' else (g,h);ke.evaluate("()=>{__lg('KESİLDİ','');window.__cut=true}");o.evaluate("()=>{__lg('KESİLDİ','');__left()}");ke.wait_for_timeout(7000);ke.evaluate("()=>{__lg('GERİ','');window.__cut=false}");o.evaluate("()=>__lg('GERİ','')");h.wait_for_timeout(16000)
        d=[p.evaluate(DURUM) for p in P];ev=[y for y in d if y['on'] and not y['g']];ms=[y for y in d if y['on'] and y['g']]
        ok=len(ev)==1 and len(ms)==1 and all(di in y['ad'] and not y['bot'][y['ad'].index(di)] for y,di in zip(d,('Emre','Ali')))
        iyi+=ok
        if not ok:
            print('SORUN tekrar',t,json.dumps(d,ensure_ascii=False))
            for p,a in zip(P,('Ali','Emre')):
                print('  --',a)
                for z in p.evaluate('()=>__L')[-45:]:print('    ',z)
        for p,a in zip(P,('Ali','Emre')):
            for z in p.evaluate('()=>window.__cak||[]'):print('ÇAKIŞMA tekrar',t,'iyi' if ok else 'KÖTÜ',a,json.dumps(z,ensure_ascii=False)[:520],flush=True)
        x.close()
    print('SONUÇ',iyi,'/',N,flush=True);b.close()
s.shutdown()
