# geçişlerin videosu: python3 -I video.py PORT KÖK giris|mac çıktı.mp4   (ekran kareleri zaman damgasıyla toplanır, ffmpeg birleştirir)
import os,sys,time,base64,subprocess,shutil
PO,K,MOD,CIK=sys.argv[1:5];OL=float(os.environ.get('OLC','1.5'))
S='/tmp/claude-0/s/974029130000/scratchpad/'
kod=open(S+'giris/ucus.py',encoding='utf-8').read();i=kod.index("import time\nAD=");kod=kod[:i].replace("W,Hh=map(int,(sys.argv[3] if len(sys.argv)>3 else '932x430').split('x'))","W,Hh=932,430").replace("float(os.environ.get('OLC','1'))",str(OL))
exec(kod)
T=S+'uygula/kare_'+MOD;shutil.rmtree(T,ignore_errors=True);os.makedirs(T);KR=[]
def basla(cx,pg):
    cd=cx.new_cdp_session(pg)
    def al(e):
        n=len(KR);KR.append(e['metadata']['timestamp']);open(f'{T}/{n:05d}.jpg','wb').write(base64.b64decode(e['data']))
        try:cd.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
        except Exception:pass
    cd.on('Page.screencastFrame',al);cd.send('Page.startScreencast',{'format':'jpeg','quality':88,'everyNthFrame':1,'maxWidth':int(W*OL),'maxHeight':int(Hh*OL)});return cd
def tikla(pg,q):
    r=pg.evaluate("q=>{const e=document.querySelector(q);if(!e)return null;const b=e.getBoundingClientRect();return[b.x+b.width/2,b.y+b.height/2]}",q)
    if not r:print('YOK',q);return
    pg.mouse.click(*r)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    try:
        cx,pg=ac(b);print('giriş',bekle(pg,gir))
        # eğitim ve mağaza duyurusu açılmasın: girişten sonra doğrudan menüye inilsin
        MOD!='egit' and pg.evaluate("()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){return o.call(this,k,k==='fa_egt'?'1':v)};localStorage.setItem('fa_egt','1');localStorage.setItem('fa_shopnews2','1')}")
        if MOD in('giris','egit'):
            MOD!='egit' and pg.evaluate("()=>{egtIste(0);try{localStorage.setItem('fa_tut','1');localStorage.setItem('fa_gqs','1')}catch(e){}}");cd=basla(cx,pg);pg.wait_for_timeout(2600);tikla(pg,'#grm');pg.wait_for_timeout(700)
            for c in 'Semih':pg.keyboard.type(c) if pg.evaluate("()=>document.activeElement.id=='nk'") else pg.focus('#nk') or pg.keyboard.type(c);pg.wait_for_timeout(110)
            pg.wait_for_timeout(450);tikla(pg,"#gro");pg.wait_for_timeout(5600);print(pg.evaluate("()=>[document.body.className,!!document.querySelector('#eg'),[...document.querySelectorAll('.cfm,.ovl')].map(e=>e.className+':'+e.textContent.slice(0,60))]"))
        else:
            pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk','Semih');pg.evaluate("()=>{egtIste(0);avAsk.p=1}");pg.click('#gro');print('menü',bekle(pg,men,9000));pg.evaluate("()=>{try{localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')}catch(e){}}")
            for _ in range(40):
                if not pg.evaluate("()=>!!document.querySelector('#gir,#eg')||/gru/.test(document.body.className)"):break
                pg.wait_for_timeout(250)
            pg.evaluate("()=>document.querySelectorAll('.cfm,.ovl,#gacv').forEach(e=>e.remove())");pg.wait_for_timeout(900);print(pg.evaluate("()=>[document.body.className,!!document.querySelector('#eg')]"))
            cd=basla(cx,pg);pg.wait_for_timeout(1500);tikla(pg,'#menu .mi[data-k="new"]');pg.wait_for_timeout(1500);print('düğmeler',pg.evaluate("()=>[...document.querySelectorAll('.cfm button')].map(e=>e.className+':'+e.textContent)"));tikla(pg,'.cfm .nx');pg.wait_for_timeout(3300)
            for q in range(6):
                if pg.evaluate("()=>{const e=[...document.querySelectorAll('.jsel .jtl:not(.lk):not(.on):not(.sel)')][0];if(!e)return 0;e.click();return 1}")==0:break
                pg.wait_for_timeout(330)
            pg.wait_for_timeout(500);pg.evaluate("()=>jsForce()");pg.wait_for_timeout(2300);tikla(pg,'.rkg');pg.wait_for_timeout(4200)
        try:cd.send('Page.stopScreencast')
        except Exception:pass
        pg.wait_for_timeout(200);print('hatalar',pg.E)
    finally:b.close()
srv.shutdown()
d=[max(.001,y-x) for x,y in zip(KR,KR[1:])]+[.6];print('kare',len(KR),'süre',round(sum(d),1),'en uzun',round(max(d[:-1])*1000),'ms, ort',round(len(KR)/sum(d),1),'fps')
with open(T+'/liste.txt','w') as f:
    for n,x in enumerate(d):f.write(f"file '{T}/{n:05d}.jpg'\nduration {x:.4f}\n")
    f.write(f"file '{T}/{len(KR)-1:05d}.jpg'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'/liste.txt','-vf','fps=30,scale=1398:644:flags=lanczos,format=yuv420p','-c:v','libx264','-crf','20','-preset','medium','-movflags','+faststart',CIK],check=True)
shutil.rmtree(T);print(CIK,os.path.getsize(CIK))
