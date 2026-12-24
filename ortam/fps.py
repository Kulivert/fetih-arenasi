# kare hızı: python3 -u -I fps.py KÖK ŞABLON ÇIKTI.json YAVAŞLATMA [maç_sn]   menü 10 sn + otomatik oynanan maç; işlemci YAVAŞLATMA kat yavaş
import sys,json,time,importlib.util,re
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,CK,YV=sys.argv[1:5];MS=int(sys.argv[5]) if len(sys.argv)>5 else 45
s=open('/tmp/claude-0/s/974029130000/scratchpad/ortam/olcum.py',encoding='utf-8').read();OTO=re.search(r'OTO="""(.*?)"""',s,re.S).group(1)
INIT="""(()=>{const r=window.requestAnimationFrame.bind(window),now=performance.now.bind(performance);window.__lt=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push([e.startTime,e.duration]))).observe({type:'longtask',buffered:true})}catch(e){}
window.__kare=ms=>new Promise(ok=>{const D=[];let p=now(),t0=p;const f=()=>{const t=now();D.push(t-p);p=t;t-t0<ms?r(f):ok({n:D.length,sn:(p-t0)/1000,D:D.map(x=>+x.toFixed(1)),lt:__lt.filter(x=>x[0]>t0).map(x=>Math.round(x[1])),sinif:document.body.className})};r(f)})})();"""
def oz(q):
    D=sorted(q['D']);n=len(D);return{'fps':round(q['n']/q['sn'],1),'p95_ms':D[int(n*.95)],'p99_ms':D[int(n*.99)],'takilma>50ms':sum(x>50 for x in D),'uzun_is':len(q['lt']),'uzun_is_ms':sum(q['lt']),'sinif':q['sinif'][:60]}
O=m.Ortam(K,TPL);R={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True)
    g=O.sayfa(c,m.UID(31),init=INIT,bekle=7000);x=c.new_cdp_session(g);x.send('Performance.enable');x.send('Emulation.setCPUThrottlingRate',{'rate':float(YV)});g.wait_for_timeout(2500)
    top=lambda:{y['name']:y['value'] for y in x.send('Performance.getMetrics')['metrics']}
    def ol(ad,ms):
        a=top();q=g.evaluate('ms=>__kare(ms)',ms);z=top();o=oz(q);o['cpu%']=round((z['TaskDuration']-a['TaskDuration'])/q['sn']*100/1,1);R[ad]=o;print(K.split('/')[-1],'%sx'%YV,ad,o,flush=True)
    ol('menü',10000);g.evaluate(OTO);g.wait_for_timeout(9000)
    for i in range(max(1,MS//15)):ol('maç %d'%(i+1),15000)
    R['hata']=g.hata;b.close()
O.kapat();json.dump(R,open(CK,'w'),ensure_ascii=False)
