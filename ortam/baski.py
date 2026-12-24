# maça girip çıktıkça bellekte ne birikiyor: python3 -u -I yigin.py KÖK ŞABLON ÇIKTI.json [ara maç sayısı]
import sys,json,time,importlib.util
from collections import defaultdict
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,OUT=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 8
def goruntu(cd):
    P=[];h=lambda e:P.append(e['chunk']);cd.on('HeapProfiler.addHeapSnapshotChunk',h);cd.send('HeapProfiler.collectGarbage');cd.send('HeapProfiler.collectGarbage');cd.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False});cd.remove_listener('HeapProfiler.addHeapSnapshotChunk',h)
    d=json.loads(''.join(P));M=d['snapshot']['meta'];F=M['node_fields'];L=len(F);ty=M['node_types'][0];n=d['nodes'];st=d['strings'];it,ina,isz=F.index('type'),F.index('name'),F.index('self_size')
    A=defaultdict(lambda:[0,0]);T=0
    for i in range(0,len(n),L):
        t=ty[n[i+it]];nm=st[n[i+ina]] if t not in('string','concatenated string','sliced string','number','heap number','regexp') else '';a=A[(t,nm[:70])];a[0]+=1;a[1]+=n[i+isz];T+=n[i+isz]
    return A,T
O=m.Ortam(K,TPL)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True)
    g=O.sayfa(c,m.UID(31),bekle=5000);cd=c.new_cdp_session(g);cd.send('HeapProfiler.enable')
    def tur(i):
        g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=%s;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}"%('true' if i%2 else 'false'));g.wait_for_timeout(5000);g.evaluate("()=>showMenu()");g.wait_for_timeout(1200)
    if len(sys.argv)>5:
        print('karakter sayısı',g.evaluate("async()=>{const h=document.createElement('div');h.style.cssText='position:fixed;left:0;top:0;width:900px;opacity:.01;z-index:9999';document.body.appendChild(h);h.innerHTML=RK.map(r=>`<img src=\"${rkSrc(r)}\" width=46 height=46>`).join('');await Promise.all([...h.children].map(i=>i.decode().catch(()=>0)));await new Promise(r=>setTimeout(r,800));h.remove();return RK.length}"),flush=True)
    import re
    def tur2(i):
        g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=%s;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},200)},500)}"%('true' if i%2 else 'false'));g.wait_for_timeout(2600);g.evaluate("()=>showMenu()");g.wait_for_timeout(500)
    R=[];k=0;gor=set()
    for son in range(4,N+1,8):
        while k<son:tur2(k);gor|=set(g.evaluate("()=>JSON.parse(localStorage.getItem('fa_rk')||'[]')"));k+=1
        A,T=goruntu(cd);say=lambda ad:sum(v[0] for q,v in A.items() if q[1]==ad);kod=sum(v[1] for q,v in A.items() if q[0]=='code')
        R.append([k,round(T/1048576,2),say('XMLDocument'),len(gor),round(kod/1048576,2)]);print('maç %d: toplam %.2f MB, resim belgesi %d, görülen karakter %d, derlenmiş kod %.2f MB'%tuple(R[-1]),flush=True)
    cd.send('Memory.simulatePressureNotification',{'level':'critical'});g.wait_for_timeout(1500);A,T=goruntu(cd);print('bellek uyarısından sonra: toplam %.2f MB, resim belgesi %d'%(T/1048576,sum(v[0] for q,v in A.items() if q[1]=='XMLDocument')),flush=True)
    json.dump(R,open(OUT,'w'));b.close()
O.kapat()
