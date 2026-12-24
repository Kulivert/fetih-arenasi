# "Yeni sürüm var" düğmesi gerçekten tıklanıyor mu: python3 -I dene.py KÖK etiket [en boy]...
import sys,re,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
K,ET=sys.argv[1:3];EB=[tuple(map(int,x.split('x'))) for x in sys.argv[3:]] or [(932,430),(1280,720),(1920,950),(667,375)]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if 'version.json' in s.path:
            b=json.dumps({'v':'9.99','apk':6,'google':1}).encode();s.send_response(200);s.send_header('content-type','application/json');s.send_header('content-length',str(len(b)));s.end_headers();s.wfile.write(b);return
        return super().do_GET()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
INI="try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1')}catch(e){}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in EB:
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.add_init_script(INI);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:160]))
        g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(2500)
        g.evaluate("()=>{const m=document.getElementById('gir');if(m){m.remove();localStorage.setItem('fa_guest','x')}window.girVar=()=>true;window.FA_SRV=window.FA_SRV||{};if(!FA_SRV.__supa)FA_SRV.__supa={};showMenu()}");g.wait_for_timeout(1500);g.evaluate("()=>{document.querySelectorAll('.ovl').forEach(e=>e.remove());UPD=0;chkUpd()}");g.wait_for_timeout(1200)
        z=g.evaluate("""()=>{const b=document.getElementById('updb');if(!b)return{yok:1,UPV:typeof UPV!='undefined'?UPV:null,mb:!!document.querySelector('#menu .anm-o')};const r=b.getBoundingClientRect(),P=[[.5,.5],[.1,.5],[.9,.5],[.5,.15],[.5,.85]].map(([x,y])=>{const X=r.left+r.width*x,Y=r.top+r.height*y,e=document.elementFromPoint(X,Y);return e?(b.contains(e)?'DÜĞME':e.tagName+'.'+(e.className.baseVal??e.className)+'#'+e.id):'dışarıda'});return{r:[r.left,r.top,r.width,r.height].map(Math.round),P,pe:getComputedStyle(b).pointerEvents,zi:getComputedStyle(b).zIndex}}""")
        print(ET,w,h,json.dumps(z,ensure_ascii=False),er);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/gnc/%s_%d.png'%(ET,w));c.close()
    b.close()
