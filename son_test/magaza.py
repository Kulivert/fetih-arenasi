# mağaza: her önizleme düğmesine basılır, zafer müziklerinde ses çalıyor mu bakılır. python3 -u -I magaza.py KÖK ŞABLON
import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2]);N=[0,0]
def ok(a,c,x=''):N[0 if c else 1]+=1;print('TAMAM' if c else 'HATA ',a,x,flush=True)
I="(()=>{window.__cal=[];const P=AudioBufferSourceNode.prototype,s=P.start;P.start=function(...a){__cal.push(+(this.buffer?this.buffer.duration:0).toFixed(2));return s.apply(this,a)}})();"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True)
    O.q("update public.wallet set gold=99999");g=O.sayfa(c,m.UID(31),init=I,bekle=6000);g.mouse.click(466,20);g.wait_for_timeout(800)
    g.evaluate("()=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&/mağaza/i.test(x.innerText));x.click()}");g.wait_for_timeout(2500)
    K=g.evaluate("()=>[...document.querySelectorAll('.stb')].map(x=>x.dataset.t)");print('bölümler',K)
    IDS=[];say=0
    for t in K:
        g.evaluate("t=>{const x=document.querySelector('.stb[data-t=\"'+t+'\"]');x&&x.click()}",t);g.wait_for_timeout(700)
        for at in('p','gp'):
            L=g.evaluate("a=>[...new Set([...document.querySelectorAll('[data-'+a+']')].filter(x=>x.offsetParent).map(x=>x.dataset[a]))]",at)
            for d in L:
                if at+d in IDS:continue
                IDS.append(at+d);g.evaluate("()=>{__cal.length=0}");g.evaluate("([a,d])=>{const x=[...document.querySelectorAll('[data-'+a+']')].find(x=>x.offsetParent&&x.dataset[a]==d);x&&x.click()}",[at,d]);g.wait_for_timeout(1300 if d.startswith('mu_') else 2600 if at=='gp' else 350);say+=1
                q=g.evaluate("()=>({c:__cal.slice(),t:[...document.querySelectorAll('.toast,#toast,.tst')].map(x=>x.innerText).join('|').slice(0,60)})")
                if d.startswith('mu_') or at=='gp':ok(('müzik ' if at=='p' else 'giriş gösterisi ')+d,any(x>1 for x in q['c']) and 'hazır değil' not in q['t'],(q['c'],q['t']))
    ok('önizleme sayısı',say>10,(say,IDS[:60]));ok('sayfa hatası yok',not g.hata,g.hata);b.close()
O.kapat();print('SONUÇ:',N[0],'tamam',N[1],'hata')
