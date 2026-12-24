# ses ayarına göre çözülmüş ses belleği (gerçek ayar: fa_set {s: ses, m: müzik}): python3 -I ses2.py KÖK ŞABLON ÇIKTI.json AYAR(0-2)
import sys,json,ast,importlib.util
K,TPL,OUT,N=sys.argv[1:5]
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
C={}
for d in ast.parse(open('/tmp/claude-0/s/974029130000/scratchpad/ortam/olcum.py',encoding='utf-8').read()).body:
    if isinstance(d,ast.Assign) and isinstance(d.value,ast.Constant):C[d.targets[0].id]=d.value.value
O=m.Ortam(K,TPL);R=[]
ad,ek=(('ses ve müzik açık','{}'),('müzik kapalı','{m:0}'),('ses ve müzik kapalı','{m:0,s:0}'))[int(N)]
I=C['ENS']+"try{localStorage.setItem('fa_set',JSON.stringify(Object.assign(JSON.parse(localStorage.getItem('fa_set')||'{}'),%s)))}catch(e){}"%ek
SAY="()=>({...(({decMB,decN,ac})=>({decMB,decN,ac}))(__say()),ayar:[SV,MV,mute],liste:__o.dec.filter(x=>x[3].deref()).map(x=>+(x[2]/1048576).toFixed(2)).sort((a,b)=>b-a).slice(0,8)})"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--js-flags=--expose-gc']);c=b.new_context(viewport={'width':932,'height':430});g=O.sayfa(c,m.UID(31),init=I,bekle=5000);cd=c.new_cdp_session(g);cd.send('HeapProfiler.enable')
    def al(n):
        for _ in range(3):cd.send('HeapProfiler.collectGarbage')
        a=g.evaluate(SAY);a['ad']=ad+n;R.append(a);print(a,flush=True)
    g.mouse.click(466,20);g.wait_for_timeout(8000);al(' · menü');g.evaluate(C['OTO']);g.wait_for_timeout(16000);al(' · maç');b.close()
O.kapat();json.dump(R,open(OUT,'w'),ensure_ascii=False)
