# 2v2 ortak soruda casus: python3 -I casus.py KÖK çıktı
import sys,json,http.server,threading,functools,re
from playwright.sync_api import sync_playwright
K,O=sys.argv[1:3]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=h.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430},service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort())
    c.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1')")
    pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:300]));pg.goto('http://127.0.0.1:%d/index.html'%h.server_address[1]);pg.wait_for_timeout(3500)
    for i,(a,bb,d) in enumerate([(1,2,3),(2,2,3),(2,2,2)]):
        r=pg.evaluate("""([a,b,d])=>{document.querySelectorAll('.updo,.cfm,.gwc,#gir').forEach(e=>e.remove());document.body.classList.add('ing');if(typeof hideMenu=='function')hideMenu();const m=document.getElementById('menu');m&&(m.style.display='none');
          M4=true;M4P=['Semih','Ayça','Mert','Kaan'];COL=['b','r','b','r'];NM=M4P.slice();BOT=[0,1,1,1];window.__o=null;
          const L=Q.filter(q=>q.slice(1,5).every(x=>x.length>24)),q=a==1?Q[40]:L[a+b+d];askMC('Bölge Yarışı<br><span class="qq">'+q[0]+'</span>',q,()=>{},{m:[{c:2,pk:q[a]},{c:1,pk:q[b]},{c:3,pk:q[d]}]},null,false,{av:Array(20).fill(1),def:false},{r:'g',l:[0,2,1,3]});return q}""",[a,bb,d]);pg.wait_for_timeout(1500)
        t=pg.evaluate("""()=>{const j=[...document.querySelectorAll('#q button')].map(x=>[x.id,x.className,x.dataset.j||x.dataset.k||'',x.getAttribute('aria-label')||x.title||x.textContent.slice(0,14)]);return j}""")
        k=pg.evaluate("""()=>{const x=[...document.querySelectorAll('#q button')].find(x=>/Casus/.test((x.getAttribute('aria-label')||'')+x.title+x.textContent));if(!x)return 0;x.click();return 1}""")
        pg.wait_for_timeout(900)
        n=pg.evaluate("()=>[...document.querySelectorAll('#q .spyg')].map(e=>{const r=e.getBoundingClientRect();return[Math.round(r.x),Math.round(r.y),Math.round(r.width),e.parentNode.dataset.a]})")
        print(i,'casus düğmesi',k,n,'' if k else t);pg.evaluate("()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.shq,.dlgw,.ov').forEach(e=>e.id!='q'&&e.remove())");pg.evaluate("()=>{const e=document.elementFromPoint(460,215).closest('body>*');if(e&&e.id!='q'&&e.id!='map'&&!e.querySelector('#q'))e.remove()}");pg.wait_for_timeout(200);pg.screenshot(path=O+'%d.png'%i)
        pg.evaluate("()=>{clr()}")
    print('hata',er[:3]);b.close()
