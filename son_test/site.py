# site kopyası: /oyna/ sayfasında oyun, içerik kuralı ihlali var mı, düğmeler çalışıyor mu. python3 -I site.py SİTE_KÖKÜ
import sys,re,threading,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K=sys.argv[1]
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/oyna/'%s.server_port
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw,vh,dok in((1536,730,False),(1920,969,False),(932,430,True)):
        c=b.new_context(viewport={'width':vw,'height':vh},has_touch=dok);g=c.new_page();V=[];E=[]
        c.add_init_script("try{localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_guest','')}catch(e){}window.__v=[];document.addEventListener('securitypolicyviolation',e=>__v.push(e.violatedDirective+' '+e.blockedURI+' '+e.lineNumber))")
        g.on('pageerror',lambda e:E.append(str(e)[:160]));g.on('console',lambda m:V.append(m.text[:200]) if 'Content Security' in m.text or 'Refused' in m.text else None)
        g.route(re.compile('^https://'),lambda r:r.abort());g.goto(U);g.wait_for_timeout(7000);f=[x for x in g.frames if '/oyun/' in x.url][0]
        q=f.evaluate("()=>({v:window.__v,gir:!!document.getElementById('gir'),menu:!!document.querySelector('#menu button'),ver:(document.body.innerText.match(/v[0-9.]+ Beta/)||[])[0],w:innerWidth,h:innerHeight,sw:!!navigator.serviceWorker.controller})")
        f.evaluate("()=>{const e=document.getElementById('gir');e&&e.remove();document.querySelectorAll('.ovl,.coach,#tut').forEach(e=>e.remove());showMenu()}");g.wait_for_timeout(2500);g.screenshot(path='site_%d.png'%vw)
        q2=f.evaluate("()=>({v:window.__v,dug:[...document.querySelectorAll('#menu button')].filter(x=>x.offsetParent).length})");print(vw,vh,q,q2,'konsol',V[:3],'hata',E[:3],flush=True);c.close()
    b.close()
s.shutdown()
