import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
KOK,AD,PORT=sys.argv[1:4]
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
  for W,H in((844,390),(1280,591)):
   for n in(18,22):
    pg=b.new_page(viewport=dict(width=W,height=H))
    pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
    pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1500)
    r=pg.evaluate("""n=>{const st=document.createElement('style');st.textContent='#menu,.shq,.gwc,.cfm,.updo,.nwb,#updb,[class*=ovl]{display:none!important}';document.head.appendChild(st);
      setMap(n);if(n==22){M4=true;m4Img(true)}RG.forEach((r,k)=>{r.o=k%3;r.v=200});const s={};let kotu=0,kom=0;
      for(let i=0;i<4000;i++){RG.forEach(r=>{r.o=-1;r.cap=false});let a=[];const m=n==22?2:3;for(let t=0;t<60&&a.length<m;t++){a=[];rnd(capOK().slice()).forEach(k=>{if(a.length<m&&!a.some(x=>[...RN[x]].includes(k)))a.push(k)})}if(a.length<m)kotu++;a.forEach(k=>{s[k]=(s[k]||0)+1})}
      RG.forEach((r,k)=>{r.o=k%3;r.v=200;r.cap=false});RG.forEach((r,k)=>{if(basOK(k)){r.cap=true;r.hp=n==22?4:3;r.v=1000}});ph='war';draw();[...document.body.children].forEach(e=>{if(getComputedStyle(e).position=='fixed'&&!e.querySelector('svg.hd,#map')&&e.id!='bar'&&!e.contains(RG[0].t))e.style.display='none'});
      return{dagilim:Object.entries(s).map(([k,v])=>RG[k].n+' '+(v/40).toFixed(0)+'%').join(', '),eksik:kotu,yok:RG.map((r,k)=>k).filter(k=>!s[k]).map(k=>RG[k].n).join(', ')}}""",n)
    if W==844:print(n,json.dumps(r,ensure_ascii=False))
    pg.wait_for_timeout(700);pg.screenshot(path=f'/tmp/claude-0/s/974029130000/scratchpad/bask/{AD}{n}_{W}.png');pg.close()
  b.close()
finally:S.kill()
