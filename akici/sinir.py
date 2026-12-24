# iki haritada komşu ama aralarında çizgi olmayan bölgeler: python3 -I sinir.py KÖK
import sys,json,http.server,threading,functools,re
from playwright.sync_api import sync_playwright
K=sys.argv[1];O=sys.argv[2]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=h.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':1280,'height':720},device_scale_factor=1.5,service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort())
    c.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1')")
    pg=c.new_page();pg.goto('http://127.0.0.1:%d/index.html'%h.server_address[1]);pg.wait_for_timeout(3500)
    for n in(18,22):
        r=pg.evaluate("""n=>{setMap(n);document.querySelectorAll('.updo,.cfm,.gwc,#gir,.nwb,.lkp,.shq,.dlgw,.wlc,body>.ov').forEach(e=>e.remove());document.body.classList.add('ing');document.getElementById('menu').style.display='none';draw();
         const B={};RBS.K.forEach(([a,b,m])=>{const k=[a,b].sort((x,y)=>x-y).join();const v=m.match(/-?[\\d.]+/g).map(Number);B[k]=(B[k]||0)+Math.hypot(v[2]-v[0],v[3]-v[1])});
         const A=[];RG.forEach((r,i)=>r.n&&RN[i].forEach(j=>{if(j>i)A.push([r.n,RG[j].n,Math.round(B[[i,j].join()]||0)])}));
         return{az:A.filter(x=>x[2]<25),brd:BRD.getAttribute('d').length,k01:RBS.K.filter(k=>k[0]==0&&k[1]==1||k[0]==1&&k[1]==0).map(k=>k[2]).join(' ').slice(0,900),ad:[RG[0].n,RG[1].n]}}""",n)
        print(n,json.dumps(r,ensure_ascii=False)[:1900]);pg.evaluate("()=>{[...document.body.children].forEach(e=>{const m=document.getElementById('map');if(!e.contains(m)&&e.id!='bar'&&getComputedStyle(e).position=='fixed')e.style.display='none'})}");pg.wait_for_timeout(500);pg.screenshot(path=O+'%d.png'%n,clip={'x':0,'y':80,'width':560,'height':420})
    b.close()
