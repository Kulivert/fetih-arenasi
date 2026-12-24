# ateş çerçevesinin eski ve yeni hâli yan yana: python3 -I ates.py
import subprocess,sys,time,re
from playwright.sync_api import sync_playwright
from PIL import Image
S='/tmp/claude-0/s/974029130000/scratchpad/akici/';o=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for i,k in enumerate((S+'surum/628','/home/user/fetih-arenasi')):
        P=str(9982+i);s=subprocess.Popen([sys.executable,'-m','http.server',P,'-d',k,'--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
        try:
            c=b.new_context(viewport={'width':700,'height':150},device_scale_factor=2,service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());g=c.new_page();g.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789')");g.goto('http://127.0.0.1:%s/index.html'%P);g.wait_for_timeout(2500)
            g.evaluate("""()=>{const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99999;background:#17355c;display:flex;gap:38px;align-items:center;justify-content:center';[0,.5,1].forEach(t=>[30,62].forEach(z=>{const x=document.createElement('div');x.innerHTML=`<span class="pfa fr-ates" style="width:${z}px;height:${z}px"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#2f6fed"/><circle cx="32" cy="26" r="11" fill="#fff"/></svg></span>`;d.appendChild(x);x.dataset.t=t}));document.body.appendChild(d)}""")
            g.wait_for_timeout(300);print(g.evaluate("()=>{let n=0;document.getAnimations().forEach(a=>{if(a.animationName=='frfi'){a.pause();const e=a.effect.target.closest('[data-t]');a.currentTime=1200*(+e.dataset.t)*.999;n++}});return n}"));g.wait_for_timeout(200);g.screenshot(path=S+'at%d.png'%i);o.append(Image.open(S+'at%d.png'%i).convert('RGB'));c.close()
        finally:s.kill()
    b.close()
t=Image.new('RGB',(o[0].width,o[0].height*2+8),'white');t.paste(o[0],(0,0));t.paste(o[1],(0,o[0].height+8));t.save(S+'at.png')
