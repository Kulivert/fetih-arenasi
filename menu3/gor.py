# yeni ekranların görüntüsü: python3 -I gor.py KÖK ad js [boylar]
import sys,threading,functools,json
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K,AD,JS=sys.argv[1:4];B=(sys.argv[4] if len(sys.argv)>4 else '844x390,568x320,1280x720').split(',');SC=float(sys.argv[5]) if len(sys.argv)>5 else 1
class H(SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start();url='http://127.0.0.1:%d/index.html'%sv.server_address[1]
ON="""localStorage.setItem('fa_set',JSON.stringify({s:1,m:1,d:1,l:0,g:0,b:0}));localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_nick','Dr.Joehn');"""
TEM="""()=>{document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.cfb').forEach(e=>e.remove())}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    for r in B:
        w,h=map(int,r.split('x'));c=b.new_context(viewport={"width":w,"height":h},device_scale_factor=SC,has_touch=w<1000);p=c.new_page();p.add_init_script(ON)
        p.on('pageerror',lambda e:print('HATA',str(e)[:300]))
        p.goto(url);p.wait_for_timeout(2600);p.evaluate(TEM)
        x=p.evaluate(JS) if JS!='-' else None
        p.wait_for_timeout(2300);p.evaluate(TEM);p.screenshot(path=f'g/{AD}_{w}.png');print(r,json.dumps(x,ensure_ascii=False)[:900] if x is not None else '')
        c.close()
    b.close()
