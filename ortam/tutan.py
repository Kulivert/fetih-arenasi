# resim belgelerini kim tutuyor: python3 -u -I tutan.py KÖK ŞABLON maç_sayısı [hedef düğüm adı]
import sys,json,importlib.util
from collections import deque,Counter
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);HD=sys.argv[4] if len(sys.argv)>4 else 'blink::ImageResource';O=m.Ortam(K,TPL)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True);g=O.sayfa(c,m.UID(31),bekle=4000);cd=c.new_cdp_session(g);cd.send('HeapProfiler.enable')
    for i in range(N):
        g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=false;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}");g.wait_for_timeout(4500);g.evaluate("()=>showMenu()");g.wait_for_timeout(1000)
    P=[];cd.on('HeapProfiler.addHeapSnapshotChunk',lambda e:P.append(e['chunk']));cd.send('HeapProfiler.collectGarbage');cd.send('HeapProfiler.collectGarbage');cd.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False});b.close()
O.kapat()
d=json.loads(''.join(P));M=d['snapshot']['meta'];NF=M['node_fields'];EF=M['edge_fields'];nl,el=len(NF),len(EF);n,e,st=d['nodes'],d['edges'],d['strings'];NT=M['node_types'][0];ET=M['edge_types'][0]
ti,ni,ei=NF.index('type'),NF.index('name'),NF.index('edge_count');cnt=len(n)//nl
bas=[0]*(cnt+1)
for i in range(cnt):bas[i+1]=bas[i]+n[i*nl+ei]
# kökten genişlik öncelikli, zayıf bağlar hariç
par=[-1]*cnt;pe=[None]*cnt;q=deque([0]);par[0]=0
W=ET.index('weak') if 'weak' in ET else -1
while q:
    i=q.popleft()
    if 'MemoryCache' in st[n[i*nl+ni]]:continue
    for j in range(bas[i],bas[i+1]):
        t=e[j*el]
        if t==W:continue
        h=e[j*el+2]//nl
        if par[h]<0:par[h]=i;x=e[j*el+1];pe[h]=ET[t]+':'+(st[x] if ET[t] not in('element','hidden') else str(x));q.append(h)
ad=lambda i:'%s %s'%(NT[n[i*nl+ti]],st[n[i*nl+ni]][:60])
say=Counter()
for i in range(cnt):
    if st[n[i*nl+ni]]!=HD:continue
    Y=[];k=i
    while k and len(Y)<16:Y.append('%s <-%s-'%(ad(k),(pe[k] or '')[:50]));k=par[k]
    say[' '.join(Y)]+=1
print('hedef',HD,sum(say.values()))
import re
sn=Counter()
for y,a in say.items():
    k=[x for x in re.findall(r'<-(\S+?)- ',y) if x.startswith(('context:','property:'))]
    sn['tarayıcının kendi önbelleği (MemoryCache)' if 'MemoryCache' in y else 'oyun: '+' < '.join(k[:3]) if k else 'başka: '+y[:260]]+=a
ul=sum(1 for i in range(cnt) if st[n[i*nl+ni]]==HD and par[i]<0);print('önbellek dışında tutanı olmayan:',ul)
for y,a in sn.most_common(14):print(a,'×',y)
for y,a in say.most_common(40):
    if 'data:image/svg' in y or 'rkp' in y or 'pfa' in y:print('   ÖRNEK',a,y[:900])
