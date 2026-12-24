# giriş ekranının görüntüsü: python3 -I gir.py PORT KÖK ÇIKTI WxH ...
import sys,re,subprocess,time
from playwright.sync_api import sync_playwright
P,K,O=sys.argv[1:4];s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for q in sys.argv[4:]:
            w,h=map(int,q.split('x'));c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<1000 else 1,has_touch=w<1000,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.fulfill(json={"v":"9","google":1}));g=c.new_page();g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_selector('#gir .gr-g',timeout=20000);g.wait_for_timeout(4200);g.add_style_tag(content='#updb{display:none!important}');g.screenshot(path='%s_%d.png'%(O,w));print(q,g.evaluate("()=>{const b=document.querySelector('.gr-g').getBoundingClientRect(),s=document.querySelector('.gr-g>span').getBoundingClientRect();return 'düğme '+[b.width,b.height].map(Math.round)+' yazı '+[s.width,s.height].map(Math.round)+' taşma '+(s.right>b.right-4||s.bottom>b.bottom-2)}"));c.close()
        b.close()
finally:s.kill()
