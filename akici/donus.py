# maçtan menüye dönüşün kareleri: python3 -I donus.py PORT KÖK KLASÖR
import sys,re,subprocess,time,os,base64,shutil
from playwright.sync_api import sync_playwright
P,K,D=sys.argv[1:4];shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
src=open('/tmp/claude-0/s/974029130000/scratchpad/akici/surum/628/tests/oyun-testi.py',encoding='utf-8').read()
ns={};exec(src[src.index('INIT = ('):src.index('def game_test(')],ns)
s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=b.new_context(viewport={'width':932,'height':430},has_touch=True,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.abort())
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.add_init_script(ns['INIT']+"localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');");g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_timeout(4000)
        g.evaluate(ns['start_js'](False));g.wait_for_timeout(9000)
        cd=c.new_cdp_session(g);n=[0];t0=[None]
        def al(e):
            t=e['metadata']['timestamp'];t0[0]=t0[0] or t;open('%s/%03d_%04d.jpg'%(D,n[0],round((t-t0[0])*1000)),'wb').write(base64.b64decode(e['data']));n[0]+=1
            try:cd.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
            except Exception:pass
        cd.on('Page.screencastFrame',al);cd.send('Page.startScreencast',{'format':'jpeg','quality':80,'everyNthFrame':1});g.wait_for_timeout(300)
        g.evaluate("()=>showMenu()");g.wait_for_timeout(1500);print(n[0],'kare',er);b.close()
finally:s.kill()
