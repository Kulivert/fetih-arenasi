# eğitimin harita bölümünde harita görünüyor mu?  python3 -I egt.py PORT KÖK ÇIKTI
import sys,re,subprocess,time
from playwright.sync_api import sync_playwright
P,K,O=sys.argv[1:4]
src=open('/tmp/claude-0/s/974029130000/scratchpad/akici/surum/628/tests/oyun-testi.py',encoding='utf-8').read()
ns={};exec(src[src.index('INIT = ('):src.index('def game_test(')],ns)
s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=b.new_context(viewport={'width':932,'height':430},has_touch=True,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.abort())
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.add_init_script(ns['INIT']+"localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');");g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_timeout(4000)
        V="()=>[document.body.className,getComputedStyle(document.getElementById('map')).visibility,getComputedStyle(document.body,'::before').display]"
        print('menü',g.evaluate(V));g.evaluate("()=>startTut()");t=time.time();k=0
        while time.time()-t<30 and k<4:
            g.wait_for_timeout(700);g.evaluate("()=>{const e=document.querySelector('#eg button:not([disabled])');e&&e.checkVisibility()&&!/atla|geç/i.test(e.textContent+e.className)&&e.click()}")
            if 'ing' in g.evaluate("()=>document.body.className") and k==0:k=1;g.wait_for_timeout(3500);print('eğitim maçı',g.evaluate(V));g.screenshot(path=O+'1.png')
            elif k:k+=1;g.wait_for_timeout(2500);g.screenshot(path=O+'%d.png'%k)
        g.evaluate("()=>showMenu()");g.wait_for_timeout(1200);print('menüye dönüş',g.evaluate(V),er);b.close()
finally:s.kill()
