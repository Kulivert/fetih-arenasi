# oyundan bölge çizgileri: python3 -I veri.py KÖK
import sys,json,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=sys.argv[1]));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':932,'height':430});pg.goto('http://127.0.0.1:%d/index.html'%s.server_address[1]);pg.wait_for_timeout(2500)
    d=pg.evaluate("()=>{const pt=x=>x.d||(x.p&&x.p.getAttribute&&x.p.getAttribute('d'))||'';return{k:Object.keys(P[0]),rg:P.map(p=>p.rg),d:P.map(pt),n:P.map(p=>p.n),R:RG.map(r=>({n:r.n,x:r.x,y:r.y,k:Object.keys(r)})).slice(0,18),im:Object.keys(IM3),vb:document.getElementById('svg').getAttribute('viewBox')}}")
    json.dump(d,open('bolge.json','w'));print(d['k'],d['rg'][:10],[len(x) for x in d['d'][:4]],d['R'][:2],d['im'],d['vb'])
    pg.evaluate("()=>0")
    im=pg.evaluate("()=>IM3");json.dump(im,open('im3.json','w'));b.close()
