# iki haritanın bölge maskelerini (2x çözünürlük) çıkarır
import subprocess,time,json,base64,io,sys
from playwright.sync_api import sync_playwright
KOK='/home/user/fetih-arenasi';PORT='9880'
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport=dict(width=844,height=390))
  pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
  pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1200);o={}
  for n in(18,22):
   r=pg.evaluate("""n=>{setMap(n);const S=2,c=document.createElement('canvas');c.width=1000*S;c.height=422*S;const x=c.getContext('2d',{willReadFrequently:true});const out=new Uint8Array(c.width*c.height);
     RG.forEach((r,k)=>{x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);x.setTransform(S,0,0,S,0,0);x.fillStyle='#000';P.filter(p=>p.rg==k).forEach(p=>x.fill(new Path2D(p.g.getAttribute('d'))));const a=x.getImageData(0,0,c.width,c.height).data;for(let i=0;i<out.length;i++)if(a[i*4+3]>110)out[i]=k+1});
     const d=x.createImageData(c.width,c.height);for(let i=0;i<out.length;i++){d.data[i*4]=out[i];d.data[i*4+3]=255}x.setTransform(1,0,0,1,0,0);x.putImageData(d,0,0);
     return{u:c.toDataURL('image/png').split(',')[1],ad:RG.map(r=>r.n),LP:LP.map(a=>a.slice()),LR:LR.slice(),RN:RN.map(x=>[...x])}}""",n)
   open(f'mask{n}.png','wb').write(base64.b64decode(r.pop('u')));o[n]=r
  json.dump(o,open('harita.json','w'),ensure_ascii=False);b.close()
finally:S.kill()
