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
        print('karakter sayısı',g.evaluate("async()=>{const h=document.createElement('div');h.style.cssText='position:fixed;left:0;top:0;width:900px;opacity:.01;z-index:9999';document.body.appendChild(h);h.innerHTML=RK.map(r=>`<img src=\"${rkSrc(r)}\" width=46 height=46>`).join('');await Promise.all([...h.children].map(i=>i.decode().catch(()=>0)));const h2=h.cloneNode(false);document.body.appendChild(h2);h2.innerHTML=h.innerHTML;await Promise.all([...h2.children].map(i=>i.decode().catch(()=>0)));await new Promise(r=>setTimeout(r,800));h.remove();h2.remove();return RK.length}"),flush=True)
    for i in range(4):tur(i)
    A,T=goruntu(cd);print('4 maç sonra toplam %.2f MB'%(T/1048576),flush=True)
    for i in range(N):tur(i)
    B,U=goruntu(cd);print('%d maç sonra toplam %.2f MB, artış %.0f KB (maç başına %.1f KB)'%(4+N,U/1048576,(U-T)/1024,(U-T)/1024/N),flush=True)
    R=sorted(((B[k][1]-A.get(k,[0,0])[1],B[k][0]-A.get(k,[0,0])[0],k) for k in B),key=lambda x:-x[0])[:22]
    for s,ad,k in R:print('%8.1f KB %6d adet  %s'%(s/1024,ad,k),flush=True)
    if len(sys.argv)>5 and sys.argv[5]=='bekle':
        for d in(3,6):
            g.wait_for_timeout(180000);C,V=goruntu(cd);say=lambda X:sum(v[0] for k,v in X.items() if k[1]=='XMLDocument');print('%d dk bekledikten sonra %.2f MB, resim belgesi %d -> %d'%(d,V/1048576,say(B),say(C)),flush=True)
    json.dump({'T':T,'U':U,'N':N,'R':R},open(OUT,'w'),ensure_ascii=False);b.close()
O.kapat()
