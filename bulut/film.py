# geçişi kare kare yakalar: python3 -I film.py PORT KÖK WxH AD "başlatma js" ms,ms,...
import sys,os,subprocess,time
from playwright.sync_api import sync_playwright
PO,K,WH,AD,JS,MS=sys.argv[1:7];W,H=map(int,WH.split('x'));D='/tmp/claude-0/s/974029130000/scratchpad/bulut/g/';os.makedirs(D,exist_ok=True)
s=subprocess.Popen(['python3','-m','http.server',PO,'--directory',K],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--enable-gpu-rasterization']);c=b.new_context(viewport={'width':W,'height':H},has_touch=True,service_workers='block');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
        g.route('**/version.json*',lambda r:r.fulfill(json={'v':open(K+'/version.json').read().split('"v":"')[1].split('"')[0],'apk':6}))
        g.add_init_script("for(const[k,v]of Object.entries({fa_tut:'1',fa_nick:'Semih',fa_gqs:'1',fa_rn:'9.99',fa_shopnews2:'1',fa_egt0:'1','sb-test-auth-token':JSON.stringify({access_token:'x.y.z'}),fa_gq:'2'}))try{localStorage.setItem(k,v)}catch(e){}")
        g.route('https://**/*',lambda r:r.abort());g.goto(f'http://127.0.0.1:{PO}/index.html');g.wait_for_timeout(2600);g.evaluate("()=>document.querySelectorAll('.cfm,.ovl,#gacv').forEach(e=>e.remove())")
        # animasyonları istenen ana sar: zamanı durdurup kare al
        cd=c.new_cdp_session(g);g.evaluate(JS);t0=time.time();M=[int(q) for q in MS.split(',')]
        cd.send('Emulation.setVirtualTimePolicy',{'policy':'pause'});son=0
        for i,m in enumerate(M):
            if m>son:
                ok=[];f=lambda e:ok.append(1);cd.on('Emulation.virtualTimeBudgetExpired',f);cd.send('Emulation.setVirtualTimePolicy',{'policy':'advance','budget':m-son});z=time.time()
                while not ok and time.time()-z<15:g.wait_for_timeout(15) if False else cd.send('Runtime.evaluate',{'expression':'1'})
                cd.remove_listener('Emulation.virtualTimeBudgetExpired',f);son=m
            import base64;open(f'{D}{AD}_{m}.png','wb').write(base64.b64decode(cd.send('Page.captureScreenshot',{'format':'png'})['data']))
        print('hatalar:',E);b.close()
finally:s.kill()
