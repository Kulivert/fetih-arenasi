#!/usr/bin/env python3
"""Hazine ve tur sayısı: sandık maç boyunca yerinde kalır, savaşta alan 600 kazanır (400 + 200); savaş 3 kişilikte 6, 2v2'de 5 turdur.

Kullanım: python3 -I tests/hazine-testi.py
"""
import functools,http.server,json,os,sys,threading
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));HATA=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1]
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False)[:700],flush=True)
    if not ok:HATA.append(ad)
KUR="""m4=>{document.querySelectorAll('.updo,.cfm,.gwc,.nwb,#gir,.nws').forEach(e=>e.remove());TUT.on=false;M4REQ=m4;M4ON=false;$('menu').style.display='none';DF=1;start();GID++;document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());
 const n=OWN().length,d=draw,x=sfx,f=fetihAn;elim=NM.map(()=>false);bonus=OWN().map(()=>0);ph='war';round=2;ord=OWN();oi=0;draw=()=>{};sfx=()=>{};fetihAn=()=>{};const Y=[];
 for(let i=0;i<100;i++){GID++;RG.forEach((r,j)=>{r.o=(j+i)%n;r.cap=false;r.ruin=-1;r.km=0;r.v=200;r.hz=0});const k=i%RG.length;RG[k].hz=1;turn=OWN().find(p=>!dost(p,RG[k].o));const a=RG[k].v,s0=SC(turn);take(k);const h=RG.map((r,j)=>j).filter(j=>RG[j].hz);if(h.length!=1||h[0]!=k||SC(turn)-s0!=600)Y.push([k,h,SC(turn)-s0])}
 draw=d;sfx=x;fetihAn=f;draw();return{Y:Y.slice(0,4),tur:ROUNDS,say:document.querySelectorAll('.hzg').length}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    for m4 in (False,True):
        ad='2v2' if m4 else '3 kişi';g=b.new_page(viewport={'width':932,'height':430});SH=[]
        g.on('pageerror',lambda e:SH.append(str(e)[:200]) if 'supabase' not in str(e) else 0)
        g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        g.add_init_script("localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_tk7','1');localStorage.setItem('sb-test-auth-token','0123456789')")
        g.goto(U);g.wait_for_function("()=>document.querySelector('#menu.mm .mi[data-k=new]')",timeout=30000);g.wait_for_timeout(800);r=g.evaluate(KUR,m4)
        bak(ad+': savaş turu sayısı',r['tur']==(5 if m4 else 6),r);bak(ad+': alınan sandık yerinde kalır, alan 600 kazanır (100 durum)',not r['Y'],r['Y']);bak(ad+': haritada tek sandık',r['say']==1,r);g.wait_for_timeout(500);bak(ad+': sayfa hatası yok',not SH,SH);g.close()
    b.close()
print('SONUÇ:','TAMAM' if not HATA else 'HATA: %d'%len(HATA));sys.exit(1 if HATA else 0)
