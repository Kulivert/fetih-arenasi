# bütün başkent bölgelerinde kale (tek tek değil, hepsi birden) + gerçek maç sahneleri
import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
KOK,PORT,AD=sys.argv[1:4];BOY=[tuple(map(int,x.split('x'))) for x in sys.argv[4].split(',')];OL=float(sys.argv[5]) if len(sys.argv)>5 else 1
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
SH={'t18':(18,None,-1),'t22':(22,None,-1),'m18':(18,[4,12,16],11),'k18':(18,[2,10,6],7),'m22':(22,[14,9],7)}
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
  for W,H in BOY:
   pg=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=OL);E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]))
   pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
   pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1200)
   for ad,(n,caps,hz) in SH.items():
    pg.evaluate("""([n,caps,hz])=>{if(!window.__st){window.__st=document.createElement('style');__st.textContent='#menu,.shq,.gwc,.cfm,.updo,.nwb,#updb,[class*=ovl]{display:none!important}';document.head.appendChild(__st)}
      M4=n==22;setMap(n);m4Img(M4);RG.forEach((r,k)=>{r.o=k%3;r.v=k%4?200:400;r.cap=false;r.hz=0;r.hp=0});if(!caps)caps=RG.map((r,k)=>k).filter(basOK);else caps.forEach((k,i)=>RG[k].o=i);caps.forEach(k=>{RG[k].cap=true;RG[k].v=1000;RG[k].hp=M4?4:3});if(caps.length==3)RG[caps[1]].hp=2;if(hz>=0){RG[hz].hz=1;RG[hz].v=600}ph='war';draw();[...document.body.children].forEach(e=>{if(getComputedStyle(e).position=='fixed'&&!e.contains(RG[0].t)&&e.id!='bar')e.style.display='none'})}""",[n,caps,hz])
    pg.wait_for_timeout(1100);pg.screenshot(path=f'{AD}_{W}_{ad}.png')
   if E:print(W,E[:3])
  b.close()
finally:S.kill()
