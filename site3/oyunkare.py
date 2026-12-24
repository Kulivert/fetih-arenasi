# site için oyun görüntüleri: python3 -I oyunkare.py KÖK
import sys,json,threading,functools,re
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
KOK=sys.argv[1];NE=sys.argv[2].split(',');O='/tmp/claude-0/s/974029130000/scratchpad/site3/g/'
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%srv.server_address[1]
SIL="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.shq,.dlgw,#updb,.nws').forEach(e=>e.remove())"
GIR="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_tut','1')"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def ac(w,h,s,g):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=s,service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());g and c.add_init_script(GIR)
        q=c.new_page();q.on('pageerror',lambda e:print('HATA',str(e)[:200]));q.goto(U);return q
    if 'sahne' in NE:
        for ad,w,h in(('genis',1920,1000),('dik',900,1100)):
            q=ac(w,h,1,False);q.wait_for_selector('#gir',timeout=15000);q.wait_for_timeout(4500);q.add_style_tag(content='.gr-l,.gr-a,.mver,#vsp,.gr-k>u{display:none!important}');q.wait_for_timeout(300);q.screenshot(path=O+ad+'.png');q.context.close()
    if 'menu' in NE:
        q=ac(932,430,2,True);q.wait_for_timeout(7000);q.evaluate(SIL);q.wait_for_timeout(900);q.evaluate(SIL);print(q.evaluate("()=>[...document.body.children].filter(e=>getComputedStyle(e).position=='fixed'&&e.offsetWidth>800).map(e=>e.id+'.'+e.className)"));q.wait_for_timeout(600);q.screenshot(path=O+'menu.png');q.context.close()
    if 'mac' in NE:
        q=ac(932,430,2,True);q.wait_for_timeout(3000);q.evaluate(SIL)
        q.evaluate("()=>{document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}");q.wait_for_timeout(5200)
        q.evaluate("""()=>{window.__d&&0;const O=[0,0,0,1,2,2,0,0,1,1,2,2,0,1,1,2,1,2];const cap=[0,0,0];const kat=[[],[],[]];RG.forEach((r,k)=>{r.cap=false;r.v=[200,200,400,200,300][k%5]});
          const G=(a,b)=>nb?0:0;RG.forEach((r,k)=>{const t=r.t.getBoundingClientRect();kat[0].push([t.x,k])});kat[0].sort((a,b)=>a[0]-b[0]).forEach(([x,k],i)=>{RG[k].o=i<6?0:i<12?1:2});}""") if False else None
        r=q.evaluate("""()=>{const L=RG.map((r,k)=>[LP[k]?LP[k][0]:0,k]).sort((a,b)=>a[0]-b[0]);L.forEach(([x,k],i)=>{RG[k].o=i<6?0:i<12?1:2;RG[k].cap=false;RG[k].v=[200,400,200,300][k%4]});[2,8,15].forEach((i,o)=>{const k=L[i][1];RG[k].cap=true;RG[k].v=1000;RG[k].hp=3;RG[k].o=o});GID++;ph='war';draw();return RG.map(r=>r.o)}""");print(r)
        q.evaluate(SIL);q.evaluate("()=>{document.querySelectorAll('.ovl,.atm,.atr,#pst').forEach(e=>e.remove())}");q.wait_for_timeout(3800);q.evaluate("()=>{document.querySelectorAll('.ovl,.atm,.atr,#pst').forEach(e=>e.remove());RG.forEach(r=>r.t.closest('svg')&&0);clr();draw()}");q.wait_for_timeout(900);q.screenshot(path=O+'mac.png')
        q.evaluate("""()=>{const q=Q.find(x=>/başkent/i.test(x[0]))||Q[40];askMC('Bölge Yarışı<br><span class="qq">'+q[0]+'</span>',q,()=>{},{m:[{c:2,pk:q[1]},{c:1,pk:q[2]}]},null,false,{av:Array(20).fill(1),def:false},null)}""");q.wait_for_timeout(4200);q.evaluate("()=>document.querySelectorAll('.ovl,.atm,.atr').forEach(e=>e.remove())");q.wait_for_timeout(200);q.screenshot(path=O+'soru.png');q.context.close()
    b.close()
srv.shutdown()
