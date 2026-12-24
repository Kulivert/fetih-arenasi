# iki sürümün ekranlarını donmuş animasyonla çeker: python3 -I ayni.py PORT KÖK KLASÖR
import sys,re,subprocess,time,os
from playwright.sync_api import sync_playwright
P,K,D=sys.argv[1:4];os.makedirs(D,exist_ok=True)
src=open('/tmp/claude-0/s/974029130000/scratchpad/akici/surum/628/tests/oyun-testi.py',encoding='utf-8').read()
ns={};exec(src[src.index('INIT = ('):src.index('def game_test(')],ns)
s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.shq,.tst,.dlgw,.drg,#updb,#bkm,.tmo,.nws,#gacv,#gask').forEach(e=>e.remove())"
DON="()=>{document.getAnimations().forEach(a=>{try{const t=a.effect.getComputedTiming();a.pause();a.currentTime=t.iterations===Infinity||t.endTime===Infinity?700:t.endTime}catch(e){}})}"
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        def ac(gir=1):
            c=b.new_context(viewport={'width':932,'height':430},has_touch=True,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.abort())
            g=c.new_page();g.add_init_script("{let q=42;Math.random=()=>(q=(q*16807)%2147483647)/2147483647}"+(ns['INIT'] if gir else '')+"localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');");g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_timeout(4200);return g
        def cek(g,ad):
            g.evaluate(TEM);g.evaluate(DON);g.wait_for_timeout(250);g.screenshot(path=f'{D}/{ad}.png')
        g=ac();cek(g,'menu')
        L=g.evaluate("()=>[...document.querySelectorAll('#menu button,#menu [data-k],#menu [role=button]')].map((e,i)=>[i,(e.dataset.k||e.id||e.className||'')+''])");print(L) if D.endswith('2') else 0
        for i,k in L:
            if any(q in k for q in('new','oyna','m4','4p','onl')):continue
            try:
                g.evaluate("i=>{showMenu();const e=[...document.querySelectorAll('#menu button,#menu [data-k],#menu [role=button]')][i];e&&e.click()}",i);g.wait_for_timeout(700);cek(g,'s%02d_%s'%(i,re.sub('[^a-z0-9]','',k.lower())[:12]))
            except Exception as e:print(k,str(e)[:90])
        g.close();g=ac();g.evaluate("()=>{document.querySelectorAll('.cfm').forEach(e=>e.remove());offGo()}");g.wait_for_timeout(2600);cek(g,'joker');g.close()
        g=ac(0);cek(g,'giris');b.close()
finally:s.kill()
