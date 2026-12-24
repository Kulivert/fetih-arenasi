import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2])
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430})
    g=O.sayfa(c,m.UID(31),bekle=6000);print('hata',g.hata);print(g.evaluate("()=>__net.L.map(x=>x.join(' '))"));print('sunucu hatası',O.hata);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/ortam/a.png');b.close()
O.kapat()
