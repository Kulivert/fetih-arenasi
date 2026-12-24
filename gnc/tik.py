# gerçek tıklama: "Yeni sürüm var" -> güncellenir; "Oturuma Devam Et" -> OLH.resume çağrılır. python3 -I tik.py ESKİ YENİ GxY
import sys,re,json,threading,http.server,time
from playwright.sync_api import sync_playwright
A,B=sys.argv[1:3];W,Hh=map(int,sys.argv[3].split('x'));ST={'kok':A};N=[0,0]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):s.directory=ST['kok'];return super().translate_path(p)
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%sv.server_address[1]
def ok(a,c,e=''):N[0 if c else 1]+=1;print(('TAMAM ' if c else 'HATA  ')+a+(' | '+str(e)[:300] if e!='' else ''),flush=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1']);c=b.new_context(viewport={'width':W,'height':Hh})
    c.add_init_script("try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('sb-x-auth-token','0123456789')}catch(e){}")
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));g.goto(U);g.wait_for_timeout(5000);v0=g.title();ST['kok']=B
    g.wait_for_selector('#updb',timeout=40000);r=g.evaluate("()=>{const r=document.getElementById('updb').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}");g.mouse.click(*r)
    try:g.wait_for_function("v=>document.title!==v",arg=v0,timeout=15000)
    except Exception:pass
    g.wait_for_timeout(2500);ok('"Yeni sürüm var" tıklanınca güncellendi',g.title()!=v0 and '6.95' in g.title(),[v0[-10:],g.title()[-10:]])
    g.evaluate("()=>{localStorage.setItem('fa_sess',JSON.stringify({c:'abcd',pw:'',t:Date.now()}));window.__r=0;const o=OLH.resume;OLH.resume=(...a)=>{window.__r++;return o.apply(OLH,a)};showMenu()}");g.wait_for_timeout(1200)
    r=g.evaluate("()=>{const r=document.querySelector('#menu.mm .mi[data-k=\"res\"]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}");g.mouse.click(*r);g.wait_for_timeout(600);ok('"Oturuma Devam Et" tıklanınca odaya dönüş başlar',g.evaluate("()=>window.__r")==1)
    ok('sayfa hatası yok',not er,er[:3]);b.close()
print('SONUÇ:',N[0],'tamam',N[1],'hata')
