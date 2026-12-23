# başkent dağılımı: sırayla seçim (capOK) ve otomatik seçim (step0'daki 60 deneme) 4000'er kez
import subprocess,sys,time
from playwright.sync_api import sync_playwright
KOK,PORT=sys.argv[1:3]
S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.7)
J="""([m,np])=>{setMap(m);const R={m,np,sira:{},oto:{},yedekKucuk:0,yedekKomsu:0,otoEksik:0,otoKomsu:0};
 const ad=k=>(RG[k].n||RG[k].name||k)+'';
 const sif=()=>RG.forEach(r=>{r.o=-1;r.cap=0;r.v=0});
 for(let i=0;i<4000;i++){sif();
  for(let p=0;p<np;p++){const c=capOK(),k=c[Math.random()*c.length|0];if(!basOK(k))R.yedekKucuk++;if([...RN[k]].some(j=>RG[j].cap))R.yedekKomsu++;RG[k].cap=1;RG[k].o=p;R.sira[k]=(R.sira[k]||0)+1}
  sif();let n=[];for(let t=0;t<60&&n.length<np;t++){n=[];rnd(capOK().slice()).forEach(k=>{if(n.length<np&&!n.some(x=>[...RN[x]].includes(k)))n.push(k)})}
  if(n.length<np)R.otoEksik++;n.forEach((k,a)=>{if(n.some((x,b)=>b!=a&&[...RN[x]].includes(k)))R.otoKomsu++;R.oto[k]=(R.oto[k]||0)+1})}
 sif();
 R.kapali=RG.map((r,k)=>k).filter(k=>!basOK(k));R.gorulmeyen=RG.map((r,k)=>k).filter(k=>!R.sira[k]);const f=o=>{const v=Object.values(o);return[Math.min(...v),Math.max(...v),v.length]};R.siraAralik=f(R.sira);R.otoAralik=f(R.oto);R.bolge=RG.length;delete R.sira;delete R.oto;return JSON.stringify(R)}"""
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=b.new_page(viewport=dict(width=844,height=390));er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
  pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")')
  pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1200)
  for m,n in((18,3),(22,4)):print(pg.evaluate(J,[m,n]))
  print('hata',er[:2]);b.close()
finally:S.kill()
