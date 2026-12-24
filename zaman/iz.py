# 6 oyunu yan yana oynatır, yanlış silinen zamanlayıcıları sayar: python3 -I iz.py KÖK SANİYE SAYFA
import sys,threading,functools,json,re
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K,SN,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
T=open(K+'/tests/online-testi.py',encoding='utf-8').read();OYNA=re.search(r'OYNA = r"""(.*?)"""',T,re.S)[1]
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);P=[]
    for i in range(N):
        c=b.new_context(viewport={'width':932,'height':430});c.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1')")
        c.route(re.compile('^https://'),lambda r:r.abort());p=c.new_page();p.goto('http://127.0.0.1:%d/index.html'%s.server_address[1]);P.append(p)
    P[0].wait_for_timeout(2500)
    for i,p in enumerate(P):
        p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove())")
        p.evaluate("()=>{document.getElementById('menu').style.display='none';start()}");p.evaluate(OYNA)
    P[0].wait_for_timeout(SN*1000)
    top=0;say=0
    for i,p in enumerate(P):
        r=p.evaluate("()=>({c:__cak,s:__say,ph,round})");say+=r['s']['bos'];top+=len(r['c'])
        print('sayfa',i,r['ph'],r['round'],'silme',r['s']['tm'],'boş numara silme',r['s']['bos'],'YANLIŞ SİLİNEN',len(r['c']))
        for x in r['c'][:4]:print('    ',json.dumps(x,ensure_ascii=False)[:620])
    print('TOPLAM yanlış silinen',top,'boş silme',say);b.close()
s.shutdown()
