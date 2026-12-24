# filmin uçları ile oyundaki duran sahneler arasındaki kayma (px): python3 -I uckay.py KÖK film.mp4
import sys,re,threading,functools,base64
sys.path.insert(0,'/tmp/claude-0/s/974029130000/scratchpad/titre/venv')
import cv2,numpy as np
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K,F=sys.argv[1:3];O='/tmp/claude-0/s/974029130000/scratchpad/titre/'
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1];M=base64.b64encode(open(F,'rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ad,gir,sel in(('menü',True,'.anm-s'),('giriş',False,'.gr-s')):
        c=b.new_context(viewport={'width':932,'height':430},device_scale_factor=3,service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort())
        if gir:c.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_tut','1')")
        q=c.new_page();q.goto(U);q.wait_for_selector(sel,state='attached',timeout=15000);q.wait_for_timeout(6500)
        q.evaluate("""([sel])=>{const s=document.querySelector(sel);let e=s;while(e&&e!=document.body){[...e.parentNode.children].forEach(x=>{if(x!=e&&!/STYLE|SCRIPT/.test(x.tagName))x.style.setProperty('display','none','important')});e=e.parentNode}
          s.querySelectorAll('.gr-h,.gr-k u').forEach(x=>x.style.display='none');document.getAnimations().forEach(a=>{try{a.finish()}catch(e){a.cancel()}})}""",[sel]);q.wait_for_timeout(400);q.screenshot(path=O+'d.png')
        q.evaluate("""async([sel,m,son])=>{const s=document.querySelector(sel),v=document.createElement('video');v.muted=true;v.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:fill;z-index:99';v.src=URL.createObjectURL(new Blob([Uint8Array.from(atob(m),c=>c.charCodeAt(0))],{type:'video/mp4'}));s.appendChild(v);await new Promise(r=>v.onloadeddata=r);v.currentTime=son?v.duration-.004:0;await new Promise(r=>{v.onseeked=r;setTimeout(r,1500)})}""",[sel,M,gir]);q.wait_for_timeout(500);q.screenshot(path=O+'f.png')
        A,B=[cv2.cvtColor(cv2.imread(O+x),cv2.COLOR_BGR2GRAY) for x in('d.png','f.png')]
        k=[(.2442,.52),(.7522,.52),(.4632,.50)] if gir else [(.5,.42),(.13,.5),(.86,.5)];r=q.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.x*3,r.y*3,r.width*3,r.height*3]}",sel)
        P=cv2.goodFeaturesToTrack(A,1500,.005,9);Q,st,_=cv2.calcOpticalFlowPyrLK(A,B,P,None,winSize=(41,41),maxLevel=3);D=(Q-P)[:,0];ok=(st[:,0]==1)&(np.hypot(*D.T)<12);X=(P[:,0]-[r[0],r[1]])/[r[2],r[3]]
        for i,(x,y) in enumerate(k):
            m=ok&(np.abs(X[:,0]-x)<.045)&(np.abs(X[:,1]-y)<.09);m.sum()>3 and print(ad,'kale',i,m.sum(),'kayma',np.round(np.median(D[m],0),2),'saçılma',np.round(D[m].std(0),2))
        print(ad,'hepsi',ok.sum(),np.round(np.median(D[ok],0),2),'parlaklık farkı %.2f'%np.abs(A.astype(float)-B).mean());cv2.imwrite(O+'uc_%s.png'%('m' if gir else 'g'),np.vstack([cv2.imread(O+'d.png'),cv2.imread(O+'f.png')]));c.close()
    b.close()
s.shutdown()
