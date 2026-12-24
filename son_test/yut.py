# günlük ödül penceresinde Tamam'a dokunduktan sonra menü düğmesi ne zaman dokunulabilir oluyor: python3 -I yut.py KÖK ŞABLON
import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2])
OLC="""()=>new Promise(R=>{const t0=performance.now(),e=document.querySelector('.ovl.nws'),b=[...document.querySelectorAll('.cfm button')].filter(x=>/Sonra/.test(x.innerText))[0]||[...document.querySelectorAll('#menu button')].filter(x=>x.offsetParent&&/OYNA/.test(x.innerText))[0],r=b.getBoundingClientRect();let gor=0;const f=()=>{const t=performance.now()-t0,h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(!gor&&(!e.isConnected||+getComputedStyle(e).opacity<.03))gor=t;if(h&&b.contains(h)||t>5000)R({dugme:b.innerText.trim(),kayboldu:Math.round(gor),dokunulur:Math.round(t),kalkti:!e.isConnected});else requestAnimationFrame(f)};f()})"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for n in range(2):
        c=b.new_context(viewport={'width':932,'height':430},has_touch=True);g=O.sayfa(c,m.UID(31+n),bekle=6000);q=g.evaluate("()=>{const r=document.querySelector('.ovl.nws .nw1').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}")
        g.touchscreen.tap(*q);a=g.evaluate(OLC);print(sys.argv[1].split('/')[-1],a,'boşa giden süre',a['dokunulur']-a['kayboldu'],'ms | hata',g.hata,flush=True);c.close()
    b.close()
O.kapat()
