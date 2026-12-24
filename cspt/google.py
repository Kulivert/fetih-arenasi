# gerçek Google giriş düğmesi yeni kuralla yükleniyor mu: python3 -I google.py KÖK
import sys,re,threading,http.server,functools
from playwright.sync_api import sync_playwright
K=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%sv.server_address[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_context(viewport={'width':932,'height':430},service_workers='block').new_page();L=[];E=[]
    g.on('response',lambda r:L.append((r.status,r.url.split('?')[0][:80])) if 'google' in r.url or 'gstatic' in r.url else None);g.on('requestfailed',lambda r:L.append(('KESİK',r.url.split('?')[0][:80],r.failure)) if 'google' in r.url or 'gstatic' in r.url else None);g.on('pageerror',lambda e:E.append((str(e)[:80],(e.stack or '')[:160])))
    g.add_init_script("window.__ih=[];document.addEventListener('securitypolicyviolation',e=>__ih.push([e.effectiveDirective,String(e.blockedURI).slice(0,90)]))")
    g.goto(U);g.wait_for_timeout(3500);print('gir:',g.evaluate("()=>!!document.getElementById('gir')"),g.evaluate("()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.id+':'+(b.innerText||'').slice(0,20))"))
    g.evaluate("()=>{const x=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/google/i.test(b.innerText||''));x&&x.click()}");g.wait_for_timeout(8000);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/cspt/google_%s.png'%('csp' if 'csp' in K else 'ana'))
    print('google hazır:',g.evaluate("()=>!!(window.google&&google.accounts&&google.accounts.id)"),'| kural var:',g.evaluate("()=>!!document.querySelector('meta[http-equiv=\"Content-Security-Policy\"]')"),'| ihlal:',g.evaluate("()=>window.__ih"))
    print('çerçeveler:',[f.url.split('?')[0] for f in g.frames if f!=g.main_frame]);print('istekler:',L);print('hatalar:',E);b.close()
