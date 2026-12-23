# her uygun bölge için: kale çarpanı f büyüdükçe komşu puan yazılarıyla ilk çakışma nerede?
import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
KOK,PORT=sys.argv[1:3]
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
  for n in(18,22):
    pg=b.new_page(viewport=dict(width=844,height=390))
    pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
    pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1500)
    r=pg.evaluate("""n=>{setMap(n);if(n==22){M4=true;m4Img(true)}RG.forEach((r,k)=>{r.o=k%3;r.v=400;r.cap=false});ph='war';draw();
      const bb=RG.map(r=>{const b=r.t.getBBox();return[b.x,b.y,b.width,b.height]}),svg=RG[0].t.ownerSVGElement,vb=svg.getAttribute('viewBox'),sc=svg.getBoundingClientRect().width/svg.viewBox.baseVal.width;
      const d=IM2[CK[0]].map(x=>[x.dw,x.dh]),out=[];
      RG.forEach((r,k)=>{if(!basOK(k))return;const D=IM2[CK[0]][0];let ilk=null,kim=null;for(let f=.5;f<1.6&&!ilk;f+=.01){const w=D.dw*f,h=D.dh*f,x=LP[k][0]-w/2,y=LP[k][1]-h/2,ly=LP[k][1]+h/2+17;
         const K=[[x+w*.08,y,w*.84,h],[LP[k][0]-34,ly-24,68,28]];
         RG.forEach((q,j)=>{if(j==k||ilk)return;const b=bb[j];K.forEach(a=>{if(!ilk&&a[0]<b[0]+b[2]-2&&b[0]<a[0]+a[2]-2&&a[1]<b[1]+b[3]-6&&b[1]+6<a[1]+a[3]){ilk=+f.toFixed(2);kim=RG[j].n}})})}
         const f0=Math.max(.46,Math.min(.7,LR[k]*.9/36)),f1=Math.max(.5,Math.min(.86,LR[k]*1.08/36));out.push([RG[k].n,+LR[k].toFixed(1),+f0.toFixed(2),+f1.toFixed(2),ilk,kim])});
      return{vb,sc,d,out}}""",n)
    print(n,r['vb'],round(r['sc'],3),r['d']);[print('  ',*x) for x in sorted(r['out'],key=lambda x:(x[4] or 9))]
    pg.close()
  b.close()
finally:S.kill()
