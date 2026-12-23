import sys,subprocess,time
from playwright.sync_api import sync_playwright
KOK,PORT=sys.argv[1:3]
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport=dict(width=844,height=390))
  pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
  pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1200)
  I="""()=>{const b=RBS.map(e=>[e.gl&&e.gl.length,(e.gl||[]).filter(g=>g.isConnected).length,e.isConnected,(e.getAttribute('d')||'').length,getComputedStyle(e).display,getComputedStyle(e).opacity]);return JSON.stringify([RBS.length,b.slice(0,4),BRD.getAttribute('d').length,RBS.SD&&RBS.SD.length])}"""
  print('ilk',pg.evaluate(I))
  pg.evaluate("RG.forEach((r,k)=>{r.o=k%3;r.v=200});ph='war';draw()");pg.wait_for_timeout(300);print('18 çizim',pg.evaluate(I))
  pg.evaluate("setMap(22);RG.forEach((r,k)=>{r.o=k%3;r.v=200});draw()");pg.wait_for_timeout(300);print('22',pg.evaluate(I))
  pg.evaluate("setMap(18);RG.forEach((r,k)=>{r.o=k%3;r.v=200});draw()");pg.wait_for_timeout(300);print('18 geri',pg.evaluate(I))
  b.close()
finally:S.kill()
