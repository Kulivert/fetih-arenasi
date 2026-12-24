# açılış ölçümü: python3 -u -I acilis.py KÖK ŞABLON ÇIKTI.json [tekrar]
# soğuk (önbelleksiz) ve sıcak açılış; ağ 9 Mbit/s + 85 ms, işlemci 4 kat yavaş; sıkıştırılmış (gzip) aktarım taklidi
import sys,json,gzip,re,threading,functools,statistics,importlib.util,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,CK=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 3;O=m.Ortam(K,TPL);U=m.UID
H0=O.srv.RequestHandlerClass
# GitHub Pages gibi gzip
import os
GZ={}
def do_GET(self):
    p=self.translate_path(self.path.split('?')[0])
    if os.path.isdir(p):p+='/index.html'
    if not os.path.isfile(p):self.send_error(404);return
    x=p.rsplit('.',1)[-1]
    if p not in GZ:
        b=open(p,'rb').read();GZ[p]=gzip.compress(b,6) if x in('js','css','html','json','webmanifest','svg') else b
    b=GZ[p];self.send_response(200);self.send_header('content-type',{'js':'text/javascript','css':'text/css','html':'text/html','json':'application/json'}.get(x,'application/octet-stream'))
    if x in('js','css','html','json','webmanifest','svg'):self.send_header('content-encoding','gzip')
    self.send_header('cache-control','max-age=600');self.send_header('content-length',str(len(b)));self.end_headers();self.wfile.write(b)
H0.func.do_GET=do_GET if hasattr(H0,'func') else None
INIT="""window.__lt=[];try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push([Math.round(e.startTime),Math.round(e.duration)]))).observe({type:'longtask',buffered:true})}catch(e){}
window.__mt=0;(function(){const t=setInterval(()=>{const m=document.getElementById('menu');if(m&&m.style.display!='none'&&m.querySelector('button')&&!__mt){__mt=Math.round(performance.now());clearInterval(t)}},20)})();"""
R=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for i in range(N):
        c=b.new_context(viewport={'width':932,'height':430});sat={}
        for ad in('soğuk','sıcak'):
            g=O.sayfa(c,U(31),init=INIT,ac=False);x=c.new_cdp_session(g);x.send('Network.enable');x.send('Performance.enable');ist=[];BY={}
            x.on('Network.responseReceived',lambda e:BY.setdefault(e['requestId'],[e['response']['url'],0,e['response'].get('fromServiceWorker'),e['response'].get('fromDiskCache')]))
            x.on('Network.loadingFinished',lambda e:BY.__setitem__(e['requestId'],BY.get(e['requestId'],['?',0,0,0])[:1]+[e['encodedDataLength']]+BY.get(e['requestId'],['?',0,0,0])[2:]))
            x.send('Network.emulateNetworkConditions',{'offline':False,'latency':85,'downloadThroughput':9e6/8,'uploadThroughput':3e6/8});x.send('Emulation.setCPUThrottlingRate',{'rate':4})
            g.goto(O.url,wait_until='load');g.wait_for_function('()=>window.__mt>0',timeout=60000);g.wait_for_timeout(6000)
            q=g.evaluate("()=>{const n=performance.getEntriesByType('navigation')[0],f=performance.getEntriesByName('first-contentful-paint')[0];return{fcp:f?Math.round(f.startTime):0,dcl:Math.round(n.domContentLoadedEventEnd),menu:__mt,uzun:__lt.reduce((a,x)=>a+x[1],0),uzunN:__lt.length,js:[...document.scripts].filter(s=>s.src).length}}")
            q['inen_KB']=round(sum(v[1] for v in BY.values())/1024);q['istek']=len(BY);met={y['name']:y['value'] for y in x.send('Performance.getMetrics')['metrics']};q['script_ms']=round(met['ScriptDuration']*1000);q['heap']=round(met['JSHeapUsedSize']/1048576,1)
            sat[ad]=q;q['ilk10']=sorted(((v[0].split('/')[-1][:26],round(v[1]/1024)) for v in BY.values()),key=lambda z:-z[1])[:14];g.close()
        R.append(sat);c.close()
    b.close()
O.kapat()
OZ={ad:{k:statistics.median(r[ad][k] for r in R) for k in R[0][ad] if k!='ilk10'} for ad in('soğuk','sıcak')};print(json.dumps(OZ,ensure_ascii=False));print(R[0]['soğuk']['ilk10']);json.dump({'ozet':OZ,'ham':R},open(CK,'w'),ensure_ascii=False)
