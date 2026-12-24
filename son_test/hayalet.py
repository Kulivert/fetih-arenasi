# dokunmada altta kalan düğme de çalışıyor mu: python3 -I hayalet.py KÖK ŞABLON GxY tekrar
import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2]);vw,vh=map(int,sys.argv[3].split('x'))
I="""window.__ol=[];['pointerdown','pointerup','click'].forEach(t=>addEventListener(t,e=>{const b=e.target.closest&&e.target.closest('button');__ol.push(Math.round(performance.now())+' '+t+' '+(b?b.innerText.replace(/\\s+/g,' ').slice(0,18):(e.target.className||e.target.tagName))+(e.isTrusted?'':' (kod)'))},true))"""
BUL="""([sec,yazi])=>{const L=[...document.querySelectorAll(sec)].filter(x=>x.offsetParent&&x.getBoundingClientRect().width>4&&(!yazi||x.innerText.replace(/\\s+/g,' ').includes(yazi)));const x=L[L.length-1];if(!x)return null;const r=x.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2,x.innerText.replace(/\\s+/g,' ').slice(0,30),x.closest('.ovl,.cfm').className]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for n in range(int(sys.argv[4])):
        c=b.new_context(viewport={'width':vw,'height':vh},has_touch=True);g=O.sayfa(c,m.UID(31+n),init=I,bekle=6500)
        for _ in range(5):
            s=g.evaluate("()=>[...document.querySelectorAll('.cfm,.ovl')].map(x=>x.className+(x.offsetParent||getComputedStyle(x).position==='fixed'?'':' gizli'))");q=g.evaluate(BUL,['.ovl button','']) or g.evaluate(BUL,['.cfm button','Sonra'])
            if not q:break
            g.evaluate('()=>{__ol.length=0}');g.touchscreen.tap(q[0],q[1]);g.wait_for_timeout(1300);print(n,'katmanlar',s,'| dokunuldu',q[2],'@',round(q[0]),round(q[1]),'|',g.evaluate('()=>__ol'))
        print(n,'son sayfa:',g.evaluate("()=>(document.querySelector('#menu .sbh,#menu h2,#menu .bas')||{}).innerText||document.querySelector('#menu').innerText.slice(0,40)").replace('\n',' '));c.close()
    b.close()
O.kapat()
