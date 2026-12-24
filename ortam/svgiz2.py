# maçta hangi SVG belgeleri açılıyor: tarayıcının kendi kaydından (Network.requestWillBeSent, data: adresleri dahil)
import sys,importlib.util,urllib.parse
from collections import Counter,OrderedDict
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);O=m.Ortam(K,TPL);G=OrderedDict();mac=[0]
def gor(e):
    u=e['request']['url']
    if 'svg' in u[:40]:
        k=hash(u);x=G.setdefault(k,[mac[0],0,len(u),urllib.parse.unquote(u[:260])[:170],e.get('initiator',{}).get('type')]);x[1]+=1
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True);g=O.sayfa(c,m.UID(31),bekle=100);cd=c.new_cdp_session(g);cd.on('Network.requestWillBeSent',gor);cd.send('Network.enable');g.wait_for_timeout(4500)
    for i in range(N):
        mac[0]=i+1;g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=%s;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}"%('true' if i%2 else 'false'));g.wait_for_timeout(5000);g.evaluate("()=>showMenu()");g.wait_for_timeout(1000)
    print('maç başına ilk kez görülen:',sorted(Counter(x[0] for x in G.values()).items()))
    for x in G.values():
        if x[0]>=1:print(x[0],'kez',x[1],'boy',x[2],x[4],'|',x[3].replace('\n',' '))
    b.close()
O.kapat()
