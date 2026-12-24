# sürümlerin yükünü ölçer: python3 -I yuk.py PORT KÖK AD [MAÇ_SN] -> menüde ve botlu maçta işlemci (oyun kodu) ve çizim (ekran kartı benzetimi) yükü
import sys,re,subprocess,time,importlib.util
from playwright.sync_api import sync_playwright
P,K,AD=sys.argv[1:4];SN=int(sys.argv[4]) if len(sys.argv)>4 else 25
src=open('/tmp/claude-0/s/974029130000/scratchpad/akici/surum/628/tests/oyun-testi.py',encoding='utf-8').read()
ns={};exec(src[src.index('INIT = ('):src.index('def game_test(')],ns)
s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
KARE="t=>new Promise(r=>{const a=[];let s=performance.now(),e=s+t;const f=n=>{a.push(n-s);s=n;n<e?requestAnimationFrame(f):r(a.slice(1))};requestAnimationFrame(f)})"
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.shq,.tst,.dlgw,.drg,#updb,#bkm,.tmo,.nws,#gacv,#gask,.coach,#tut').forEach(e=>e.remove())"
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-precise-memory-info']);bc=b.new_browser_cdp_session()
        c=b.new_context(viewport={'width':932,'height':430},device_scale_factor=2,has_touch=True,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.abort())
        g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.add_init_script(ns['INIT']+"localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');");g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_timeout(4500);g.evaluate(TEM)
        def olc(ad,ms):
            z=lambda:{q['type']:sum(x['cpuTime'] for x in bc.send('SystemInfo.getProcessInfo')['processInfo'] if x['type']==q['type']) for q in bc.send('SystemInfo.getProcessInfo')['processInfo']}
            a=z();t=time.time();f=g.evaluate(KARE,ms);d=time.time()-t;e=z();y=lambda k:(e.get(k,0)-a.get(k,0))/d*100
            f.sort();print('%-4s %-6s kare/sn %3d | 34 ms üstü kare %%%.1f | oyun kodu yükü %%%3.0f | çizim yükü %%%3.0f | bellek %d MB | öğe %d'%(AD,ad,round(1000*len(f)/sum(f)),100*sum(x>34 for x in f)/len(f),y('renderer'),y('GPU'),g.evaluate("()=>Math.round((performance.memory||{}).usedJSHeapSize/1048576)"),g.evaluate("()=>document.querySelectorAll('*').length")),flush=True)
        g.wait_for_timeout(1500);g.evaluate(TEM);olc('menü',5000);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/akici/yuk_%s_m.png'%AD)
        g.evaluate(ns['start_js'](False));g.wait_for_timeout(2500);g.evaluate(ns['CLICKER']);g.wait_for_timeout(1500);olc('maç',SN*1000);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/akici/yuk_%s_o.png'%AD)
        if er:print('hata',er[:2])
        b.close()
finally:s.kill()
