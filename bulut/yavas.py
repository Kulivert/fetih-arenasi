# ağır çekim: tüm zamanlayıcılar ve animasyonlar KAT kat yavaş. python3 -I yavas.py PORT KÖK WxH AD KAT "js" ms,ms,... (ms: gerçek oyun süresi)
import sys,os,subprocess,time,base64
from playwright.sync_api import sync_playwright
PO,K,WH,AD,KAT,JS,MS=sys.argv[1:8];KAT=float(KAT);W,H=map(int,WH.split('x'));D='/tmp/claude-0/s/974029130000/scratchpad/bulut/g/'
s=subprocess.Popen(['python3','-m','http.server',PO,'--directory',K],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':W,'height':H},has_touch=True,service_workers='block');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
        g.route('https://**/*',lambda r:r.abort());g.route('**/version.json*',lambda r:r.fulfill(json={'v':open(K+'/version.json').read().split('"v":"')[1].split('"')[0],'apk':6}))
        g.add_init_script("window.__K=1;const _s=window.setTimeout;window.setTimeout=(f,m,...a)=>_s(f,(m||0)*window.__K,...a);for(const[k,v]of Object.entries({fa_tut:'1',fa_nick:'Semih',fa_gqs:'1',fa_rn:'9.99',fa_shopnews2:'1','sb-test-auth-token':JSON.stringify({access_token:'x.y.z'})}))try{localStorage.setItem(k,v)}catch(e){}")
        g.goto(f'http://127.0.0.1:{PO}/index.html');g.wait_for_timeout(2600);g.evaluate("()=>document.querySelectorAll('.cfm,.ovl,#gacv').forEach(e=>e.remove())")
        cd=c.new_cdp_session(g);cd.send('Animation.enable');cd.send('Animation.setPlaybackRate',{'playbackRate':1/KAT});g.evaluate("k=>{window.__K=k}",KAT)
        g.evaluate(JS);t0=time.time();L=[]
        for m in [int(q) for q in MS.split(',')]:
            z=t0+m*KAT/1000-time.time()
            if z>0:g.wait_for_timeout(z*1000)
            a=(time.time()-t0)*1000/KAT;open(f'{D}{AD}_{m}.png','wb').write(base64.b64decode(cd.send('Page.captureScreenshot',{'format':'png'})['data']));L.append(round(a))
        print('gerçek anlar',L,'hatalar',E);b.close()
finally:s.kill()
