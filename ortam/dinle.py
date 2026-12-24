# odaya girip çıkınca kalan dinleyiciler nereden: python3 -I dinle.py KÖK ŞABLON
import sys,importlib.util,json,ast
C={}
for d in ast.parse(open('/tmp/claude-0/s/974029130000/scratchpad/ortam/olcum.py',encoding='utf-8').read()).body:
    if isinstance(d,ast.Assign) and isinstance(d.value,ast.Constant):C[d.targets[0].id]=d.value.value
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2])
I="""(()=>{const L=window.__dl=[],A=EventTarget.prototype.addEventListener,R=EventTarget.prototype.removeEventListener;
EventTarget.prototype.addEventListener=function(t,f,o){L.push({t,c:this===window?'window':this===document?'document':this&&this.constructor&&this.constructor.name,w:new WeakRef(this||window),f:typeof f==='function'?new WeakRef(f):null,k:o&&o.once,s:(new Error().stack||'').split('\\n').slice(2,5).map(x=>x.replace(/.*\\/(\\w+\\.js|index\\.html)[^:]*:(\\d+):(\\d+).*/,'$1:$2:$3').trim()).join(' < ')});return A.call(this,t,f,o)};
EventTarget.prototype.removeEventListener=function(t,f,o){const i=L.findIndex(x=>x.t===t&&x.w.deref()===this&&x.f&&x.f.deref()===f);if(i>=0)L.splice(i,1);return R.call(this,t,f,o)}})();"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':932,'height':430})
    g=O.sayfa(c,m.UID(31),init=C['ENS']+I,bekle=4000);x=c.new_cdp_session(g);x.send('Performance.enable');x.send('HeapProfiler.enable')
    tik=lambda t:g.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')));if(x){x.click();return true}return false}",t)
    def say():
        for _ in range(2):x.send('HeapProfiler.collectGarbage')
        n={y['name']:y['value'] for y in x.send('Performance.getMetrics')['metrics']}['JSEventListeners']
        return n,g.evaluate("()=>{const o={};__dl.forEach(x=>{if(!x.w.deref())return;const k=x.c+' '+x.t+' @ '+x.s;o[k]=(o[k]||0)+1});return o}")
    KOD=[]
    def oda():
        g.evaluate("()=>OLH.open()");g.wait_for_timeout(900)
        for t in('Oda Kur','3 Kişilik','Odayı Aç'):
            if not tik(t):print('yok',t)
            g.wait_for_timeout(650)
        g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/ortam/dinle.png') if not KOD else None;g.wait_for_timeout(900);KOD.append(g.evaluate("()=>(document.getElementById('menu').innerText.match(/Oda Kodu\\s*([A-Z0-9]{5})/)||[])[1]||'yok'"))
        if not tik('Odayı Kapat'):print('kapatma yok')
        g.wait_for_timeout(500);g.evaluate("()=>showMenu()");g.wait_for_timeout(600)
    N=[];SA=None
    for k in range(int(sys.argv[3]) if len(sys.argv)>3 else 7):
        oda();z=say();N.append(z[0])
        if k==1:SA=z[1]
    d={k:(SA.get(k,0),v) for k,v in z[1].items() if v>SA.get(k,0)};print(sys.argv[1].split('/')[-1],'her odadan sonra dinleyici',N,'| 2. odadan beri artanlar',json.dumps(d,ensure_ascii=False)[:900]);b.close()
O.kapat()
