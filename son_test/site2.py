# site kopyası, girişli hesap: /oyna/ -> menü, mağaza, maç; ihlal ve hata var mı. python3 -I site2.py SİTE_KÖKÜ ŞABLON
import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2]);O.url=O.url.replace('/index.html','/oyna/')
I="window.__v=[];document.addEventListener('securitypolicyviolation',e=>__v.push(e.violatedDirective+' '+e.blockedURI+' '+e.lineNumber));"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for vw,vh in(((1536,730),(932,430))[int(sys.argv[3])],):
        c=b.new_context(viewport={'width':vw,'height':vh},has_touch=vw<1000);V=[]
        g=O.sayfa(c,m.UID(31),init=I,bekle=9000);g.on('console',lambda k:V.append(k.text[:200]) if 'Refused' in k.text or 'Content Sec' in k.text else None);f=[x for x in g.frames if '/oyun/' in x.url][0]
        g.screenshot(path='site_%d.png'%vw);d=f.evaluate("()=>[...document.querySelectorAll('#menu button')].filter(x=>x.offsetParent).length")
        # girişte açılan pencereleri oyuncu gibi kapat (ödül çizelgesinin gününe değil, alttaki geniş düğmeye basılır)
        for _ in range(5):
            o=f.locator('.cfm,.ovl').last
            if not o.count() or not o.is_visible():break
            d=[x for x in o.locator('button').all() if x.is_visible()];ad=[x.inner_text().replace('\n',' ')[:24] for x in d];print('  pencere:',o.inner_text()[:70].replace('\n',' | '),'| düğmeler:',ad)
            if not d:break
            try:d[-1].click(timeout=4000)
            except Exception as e:print('  basılamadı:',str(e)[:80]);f.evaluate("()=>{const o=[...document.querySelectorAll('.cfm,.ovl')].pop();o&&o.remove()}")
            g.wait_for_timeout(1500)
        # gerçek tıklama: 3 Kişilik
        k=f.locator('#menu button',has_text='3 Kişilik').first;k.click(timeout=5000);g.wait_for_timeout(1500);t=f.evaluate("()=>[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&!x.closest('#bar')).map(x=>x.innerText.replace(/\\s+/g,' ').slice(0,26)).slice(0,12)")
        x=f.locator('button',has_text='Orta').first
        if x.count():x.click(timeout=5000);g.wait_for_timeout(6000)
        g.screenshot(path='sitem_%d.png'%vw);print(vw,'menü düğmesi',d,'| seçim',t,'| maç',f.evaluate("()=>[ph,round,document.body.className.slice(0,40)]"),'| ihlal',f.evaluate('()=>__v'),V[:2],'| hata',g.hata,flush=True);c.close()
    b.close()
O.kapat()
