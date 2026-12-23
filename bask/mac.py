# gerçek maç gibi: 3 başkent (2v2'de 2), kalanı normal puanlı; farklı kale boyları yan yana
import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
KOK,PORT,AD=sys.argv[1:4];CAP=[float(x) for x in sys.argv[4].split(',')];BOY=[tuple(map(int,x.split('x'))) for x in sys.argv[5].split(',')]
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
  for W,H in BOY:
   for n,caps in((18,[0,7,17]),(18,[13,8,5]),(22,[17,9])):
    pg=b.new_page(viewport=dict(width=W,height=H))
    pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
    src=open(KOK+'/js/oyun.js',encoding='utf-8').read()
    pg.route('**/js/oyun.js*',lambda r:r.fulfill(body=src.replace('f=Math.max(.5,Math.min(.86,(LR[k]||40)*1.08/36))','f=window.__kf?__kf(LR[k]):Math.max(.5,Math.min(.86,(LR[k]||40)*1.08/36))'),content_type='text/javascript; charset=utf-8'))
    pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1300)
    for c in CAP:
     pg.evaluate("""([n,caps,c])=>{window.__kf=c<0?(r=>Math.max(.46,Math.min(.7,r*.9/36))):(r=>Math.max(.5,Math.min(c,r*(1.26*c/.95)/36)));
      if(!window.__st){__st=document.createElement('style');__st.textContent='#menu,.shq,.gwc,.cfm,.updo,.nwb,#updb,[class*=ovl]{display:none!important}';document.head.appendChild(__st)}
      setMap(n);if(n==22){M4=true;m4Img(true)}RG.forEach((r,k)=>{r.o=k%3;r.v=k%4?200:400;r.cap=false});caps.forEach((k,i)=>{RG[k].cap=true;RG[k].o=i;RG[k].v=1000;RG[k].hp=n==22?4:3});if(caps[0]==0){RG[7].hp=2;RG[17].hp=1}ph='war';draw();[...document.body.children].forEach(e=>{if(getComputedStyle(e).position=='fixed'&&!e.contains(RG[0].t)&&e.id!='bar')e.style.display='none'})}""",[n,caps,c])
     pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/claude-0/s/974029130000/scratchpad/bask/{AD}_{W}_{n}_{caps[0]}_{c}.png')
    pg.close()
  b.close()
finally:S.kill()
