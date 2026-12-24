import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);g.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1')")
    g.goto('file:///home/user/fetih-arenasi/index.html');g.wait_for_timeout(1200);g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());UPV='9.99';showMenu()}");g.wait_for_timeout(1300)
    print(g.evaluate("""()=>{const b=document.querySelector('#menu.mm .mi[data-k="jk"]'),r=b.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,h=document.elementFromPoint(x,y),L=[];for(let e=h;e;e=e.parentElement)L.push(e.tagName+'#'+e.id+'.'+(e.className.baseVal??e.className));
      return [innerWidth,innerHeight,visualViewport.width,visualViewport.scale,[r.left,r.top,r.width,r.height].map(Math.round),[x,y],L,document.elementsFromPoint(x,y).slice(0,6).map(e=>e.tagName+'#'+e.id+'.'+(e.className.baseVal??e.className)),String(document.elementFromPoint).slice(0,60)]}"""))
    g.touchscreen.tap(26,170);g.wait_for_timeout(700);print('dokununca menü sınıfı:',g.evaluate("()=>document.getElementById('menu').className+' | '+document.getElementById('menu').innerText.slice(0,60)"))
    g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/gnc/dik.png');b.close()
