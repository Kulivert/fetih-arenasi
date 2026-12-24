import re
from playwright.sync_api import sync_playwright
def yz(kok):
    f=open(kok+'data/ferman.js',encoding='utf-8').read();o=open(kok+'js/oyun.js',encoding='utf-8').read()
    st=re.search(r'e\.textContent=`(@font-face\{font-family:FCz.*?)`',o)[1];al={k:re.search(r'\b%s:"([^"]+)"'%k,f)[1] for k in('cz','cx','a1','a2')}
    return re.sub(r'\$\{F\.(\w+)\}',lambda m:al.get(m[1],''),st)
S='/tmp/claude-0/s/974029130000/scratchpad/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':900,'height':120})
    for ad,k in[('eski',S+'pencere/k/'),('yeni','/home/user/fetih-arenasi/')]:
        pg.set_content(f'<style>{yz(k)}body{{margin:0;padding:14px;background:#12305a;color:#fff6df;font:700 44px/1.1 FAl,Georgia,serif}}</style>Yıldız Işık · Saldırı altın ığşİ',wait_until='load');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300);pg.screenshot(path=ad+'.png')
    b.close()
