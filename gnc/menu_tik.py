# ana menüdeki her düğme gerçekten dokunmayı alıyor mu (güncelleme ve oturuma devam düğmeleri dahil): python3 -I menu_tik.py KÖK
import sys,re,json,time,threading,http.server,functools
from playwright.sync_api import sync_playwright
K=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if 'version.json' in s.path:
            b=json.dumps({'v':'9.99','apk':6,'google':1}).encode();s.send_response(200);s.send_header('content-type','application/json');s.send_header('content-length',str(len(b)));s.end_headers();s.wfile.write(b);return
        return super().do_GET()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
INI="try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('sb-x-auth-token','{\"x\":\"0123456789\"}');localStorage.setItem('fa_sess',JSON.stringify({c:'abcd',pw:'',t:Date.now()}))}catch(e){}"
kt=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((932,430),(667,375),(1920,950),(1180,820)):
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.add_init_script(INI);g=c.new_page()
        g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(4200);g.evaluate("()=>{document.querySelectorAll('.ovl').forEach(e=>e.remove());showMenu()}");g.wait_for_timeout(1500)
        z=g.evaluate("""()=>[...document.querySelectorAll('#menu button')].filter(b=>b.offsetParent&&!b.disabled).map(b=>{const q=b.getBoundingClientRect(),e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return[(b.id||b.dataset.k||b.dataset.md||b.className)+' '+b.textContent.trim().slice(0,18),!!(e&&b.contains(e)),e?e.tagName+'.'+(e.className.baseVal??e.className):'yok']})""")
        kot=[x for x in z if not x[1]];kt+=len(kot);var=[x[0] for x in z];print(w,h,len(z),'düğme, tıklanmayan:',kot,'| güncelleme düğmesi',any('updb' in v for v in var),'| devam düğmesi',any(v.startswith('res') for v in var));g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/gnc/tik_%d.png'%w);c.close()
    b.close()
print('SONUÇ:','TAMAM' if not kt else 'HATA %d'%kt)
