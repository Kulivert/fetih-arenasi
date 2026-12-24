# gerçekten açık tekrarlı zamanlayıcı sayısı (clearTimeout ile kapatılanlar dahil): python3 -u -I ivsay.py KÖK ŞABLON maç
import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);O=m.Ortam(K,TPL)
IZ="""(()=>{const M=window.__ivs=new Map();const si=window.setInterval.bind(window),ci=window.clearInterval.bind(window),ct=window.clearTimeout.bind(window);
window.setInterval=(f,t,...a)=>{const id=si(f,t,...a);M.set(id,t);return id};window.clearInterval=id=>{M.delete(id);ci(id)};window.clearTimeout=id=>{M.delete(id);ct(id)}})();"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True);g=O.sayfa(c,m.UID(31),init=IZ,bekle=4000);D=[g.evaluate('()=>__ivs.size')]
    for i in range(N):
        g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=false;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}");g.wait_for_timeout(5000);a=g.evaluate('()=>__ivs.size');g.evaluate("()=>showMenu()");g.wait_for_timeout(1000);D.append((a,g.evaluate('()=>__ivs.size')))
    print('menü, sonra (maçta, menüde):',D);b.close()
O.kapat()
