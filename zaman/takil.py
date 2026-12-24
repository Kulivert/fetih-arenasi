# hızlandırılmış oto-oyuncu, takılma ve sızıntı gözcüsü: python3 -I takil.py KÖK ÇIKTI_ÖNEKİ sayfa_no gerçek_dk [hız]
import sys,re,json,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
K,O,NO,DK=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]);H=float(sys.argv[5]) if len(sys.argv)>5 else 5
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Hd,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
HIZ="""(()=>{const H=%s,st=setTimeout,si=setInterval,pn=performance.now.bind(performance),dn=Date.now,b=dn(),p0=pn(),raf=requestAnimationFrame;window.__rt=pn;window.__rst=st;
window.setTimeout=(f,t,...a)=>st(f,(+t||0)/H,...a);window.setInterval=(f,t,...a)=>si(f,(+t||0)/H,...a);performance.now=()=>p0+(pn()-p0)*H;Date.now=()=>b+(pn()-p0)*H;window.requestAnimationFrame=f=>raf(x=>f(p0+(x-p0)*H));
try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1')}catch(e){}})();"""%H
OTO=open('/tmp/claude-0/s/974029130000/scratchpad/ortam/olcum.py',encoding='utf-8').read().split('OTO="""')[1].split('"""')[0]
IZ="""()=>{const v=e=>e.getClientRects().length>0;return{ph,turn:typeof turn!='undefined'?turn:null,rnd:round,m4:M4,sc:[0,1,2].map(p=>{try{return typeof SC=='function'?SC(p):SC[p]}catch(e){return 0}}),busy,gid:GID,mac:window.__mac,q:$('q').style.display,sahip:RG.map(r=>r.o).join(','),can:document.querySelectorAll('svg path.can').length,ovl:[...document.querySelectorAll('.ovl,.cfm,.atm,.jsel,.coach')].map(e=>e.className+' '+(e.textContent||'').slice(0,60)),menu:$('menu').style.display,node:document.getElementsByTagName('*').length,ce:(__ce.a||[]).slice(-3),dugme:[...document.querySelectorAll('button')].filter(v).map(b=>(b.id||b.className)+':'+b.textContent.slice(0,14)).slice(0,14)}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--js-flags=--expose-gc']);c=b.new_context(viewport={'width':932,'height':430},service_workers='block')
    c.route(re.compile('^https://'),lambda r:r.abort());c.add_init_script(HIZ);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));cd=c.new_cdp_session(g);cd.send('Performance.enable')
    g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(2500)
    g.evaluate("()=>{const m=document.getElementById('gir');m&&m.remove();SV=0;mute=true;MV=0}");g.evaluate(OTO)
    t0=time.time();son='';sz=t0;tk=[]
    while time.time()-t0<DK*60:
        g.wait_for_timeout(3000);z=g.evaluate(IZ);k=json.dumps([z['ph'],z['turn'],z['sc'],z['gid'],z['sahip'],z['q'],z['menu']])
        if k!=son:son=k;sz=time.time()
        elif time.time()-sz>max(16,70/H):
            print('TAKILDI',round(time.time()-t0),'sn',json.dumps(z,ensure_ascii=False)[:1500],flush=True);g.screenshot(path='%s_%d_%d.png'%(O,NO,len(tk)));tk.append(z);sz=time.time()
            g.evaluate("()=>{try{showMenu();setTimeout(__bas,1500)}catch(e){}}")
        if int((time.time()-t0)/30)!=int((time.time()-t0-3)/30):
            cd.send('HeapProfiler.collectGarbage');m={a['name']:a['value'] for a in cd.send('Performance.getMetrics')['metrics']};print(round(time.time()-t0),'sn oyun',round((time.time()-t0)*H/60,1),'dk maç',z['mac'],'ph',z['ph'],'heap %.1f düğüm %d dinleyici %d öğe %d'%(m['JSHeapUsedSize']/1048576,m['Nodes'],m['JSEventListeners'],z['node']),flush=True)
    print('SONUÇ: takılma',len(tk),'maç',z['mac'],'sayfa hatası',er[:4],flush=True);b.close()
