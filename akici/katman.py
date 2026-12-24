# ekran kartı katmanları ve sürekli çalışan animasyonlar: python3 -I katman.py PORT KÖK AD
import sys,re,subprocess,time
from playwright.sync_api import sync_playwright
P,K,AD=sys.argv[1:4]
src=open('/tmp/claude-0/s/974029130000/scratchpad/akici/surum/628/tests/oyun-testi.py',encoding='utf-8').read()
ns={};exec(src[src.index('INIT = ('):src.index('def game_test(')],ns)
s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',K,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.shq,.tst,.dlgw,.drg,#updb,#bkm,.tmo,.nws,#gacv,#gask,.coach,#tut').forEach(e=>e.remove())"
AN="""()=>{const a=document.getAnimations().filter(x=>x.playState=='running'),g=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&e.checkVisibility()};
 const v=a.filter(x=>x.effect&&x.effect.target&&g(x.effect.target)),o={};v.forEach(x=>{const p=new Set();try{x.effect.getKeyframes().forEach(k=>Object.keys(k).forEach(q=>['offset','computedOffset','easing','composite'].includes(q)||p.add(q)))}catch(e){}const k=(x.animationName||x.transitionProperty||'js')+'['+[...p].join('+')+']';o[k]=(o[k]||0)+1});
 const f=[...document.querySelectorAll('*')].filter(e=>{const c=getComputedStyle(e);return g(e)&&((c.backdropFilter&&c.backdropFilter!='none')||/blur/.test(c.filter))}).map(e=>(e.id||e.className.baseVal||e.className||e.tagName)+'');
 return{calisan:v.length,tur:o,bulanik:f.slice(0,8)}}"""
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=b.new_context(viewport={'width':932,'height':430},device_scale_factor=3,has_touch=True,locale='tr-TR',service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.route('**/version.json*',lambda r:r.abort())
        g=c.new_page();g.add_init_script(ns['INIT']+"localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');");g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_timeout(4500);g.evaluate(TEM)
        cd=c.new_cdp_session(g);L={}
        def al(e):
            if e.get('layers') is not None:L['l']=e['layers']
        cd.on('LayerTree.layerTreeDidChange',al);cd.send('LayerTree.enable')
        def olc(ad):
            g.wait_for_timeout(1200);l=[x for x in L.get('l',[]) if x.get('drawsContent')];mb=sum(x['width']*x['height']*9*4 for x in l)/2**20
            r=g.evaluate(AN);print('%-4s %-6s katman %3d | çizim belleği ~%4.0f MB | süren animasyon %3d'%(AD,ad,len(l),mb,r['calisan']),sorted(r['tur'].items(),key=lambda q:-q[1])[:9],'| bulanık',r['bulanik'],flush=True)
            for x in sorted(l,key=lambda x:-x['width']*x['height'])[:6]:print('      %dx%d'%(x['width'],x['height']),end='')
            print()
        olc('menü');g.evaluate(ns['start_js'](False));g.wait_for_timeout(9000);olc('maç')
        b.close()
finally:s.kill()
