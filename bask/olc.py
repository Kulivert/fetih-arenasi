# bölge bölge kale çizim ölçeği; her bölgeye mavi başkent koyup haritayı görüntüler
import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
KOK=sys.argv[1];PORT='9871'
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport=dict(width=1280,height=591))
  pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
  pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(2500)
  for n in(18,22):
    r=pg.evaluate("""n=>{document.getElementById('menu').style.display='none';setMap(n);if(n==22)m4Img(true);const a=RG.map((r,k)=>[k,r.n,+LR[k].toFixed(1),+Math.max(.46,Math.min(.7,LR[k]*.9/36)).toFixed(3),RN[k].size||[...RN[k]].length]);RG.forEach((r,k)=>{r.o=k%3;r.cap=true;r.hp=3});ph='war';draw();return a}""",n)
    r.sort(key=lambda x:x[2]);print(n,'bölge');[print('  ',*x) for x in r]
    pg.wait_for_timeout(900);pg.screenshot(path=f'h{n}.png')
  b.close()
finally:S.kill()
