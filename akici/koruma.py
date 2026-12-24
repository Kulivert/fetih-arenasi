# otomatik koruma denemesi: ekran 30 kareye düşürülür, oyun kendini hafifletiyor mu?  python3 -I koruma.py PORT KÖK
import sys,re,subprocess,time
from playwright.sync_api import sync_playwright
P,K=sys.argv[1:3]
src=open('/tmp/claude-0/s/974029130000/scratchpad/akici/surum/628/tests/oyun-testi.py',encoding='utf-8').read()
ns={};exec(src[src.index('INIT = ('):src.index('def game_test(')],ns)
YAV="{const A=window.requestAnimationFrame.bind(window);let n=0;window.__yav=%d;window.requestAnimationFrame=f=>window.__yav?setTimeout(()=>f(performance.now()),window.__yav):A(f)}"
s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        def ac(yav,gqs):
            c=b.new_context(viewport={'width':932,'height':430},has_touch=True,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.abort())
            g=c.new_page();i=ns['INIT']+"localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');"
            if not gqs:i=i.replace("localStorage.setItem('fa_gqs','1');","")
            g.add_init_script(YAV%yav+i);g.goto('http://127.0.0.1:%s/index.html'%P);return g
        D="()=>[document.body.className,localStorage.getItem('fa_gqs'),JSON.parse(localStorage.getItem('fa_set')||'{}').g]"
        g1=ac(38,0);g2=ac(0,0);g3=ac(0,1);g1.wait_for_timeout(9000);print('ilk açılış, yavaş telefon:',g1.evaluate(D));print('ilk açılış, hızlı telefon:',g2.evaluate(D));g1.close();g2.close()
        # açılışta hızlı olan telefon maç sırasında yavaşlarsa
        g3.wait_for_timeout(500);g3.evaluate(ns['start_js'](False));g3.wait_for_timeout(8000);print('maç, hızlıyken:',g3.evaluate(D));g3.evaluate("()=>{window.__yav=38}");t=time.time()
        try:g3.wait_for_function("()=>/lite2|eco/.test(document.body.className)",timeout=62000);print('yavaşlayınca %.0f sn içinde:'%(time.time()-t),g3.evaluate(D))
        except Exception:print('KORUMA DEVREYE GİRMEDİ',g3.evaluate(D))
        b.close()
finally:s.kill()
