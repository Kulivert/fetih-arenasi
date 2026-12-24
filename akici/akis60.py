# girişten menüye uçuşun kareleri: python3 -I ucus.py PORT KÖK WxH [ad]
import os,sys,json,threading,functools,re,base64
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
PORT,KOK=sys.argv[1:3];W,Hh=map(int,(sys.argv[3] if len(sys.argv)>3 else '932x430').split('x'));D='/tmp/claude-0/s/974029130000/scratchpad/giris/'
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def handle_one_request(self):
        try:super().handle_one_request()
        except (ConnectionResetError,BrokenPipeError):pass
srv=ThreadingHTTPServer(('127.0.0.1',int(PORT)),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
SUN=re.sub(r'const GCID="[^"]*"','const GCID="123-test.apps.googleusercontent.com"',open(KOK+'/js/sunucu.js',encoding='utf-8').read(),count=1)
import json as _j;VER=_j.load(open(KOK+'/version.json'))['v']
b64=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
TOK=lambda s,e:b64({'alg':'none'})+'.'+b64({'sub':s,'email':e,'name':'Gizli Ad','picture':''})+'.x'
NAT="window.FetihNative={lv:()=>1000000,pv:()=>'%s',playUpdate(){},gsi(c,n){setTimeout(()=>window.faGsi(window.__gst||'ok',window.__gtk||''),60)},gsOut(){}};"%VER
n=[0,0]
def chk(a,c,i=''):n[0 if c else 1]+=1;print(('TAMAM ' if c else 'HATA  ')+a+('' if c else '  '+str(i)[:240]),flush=True)
def ac(b,native=False,google=1):
    cx=b.new_context(viewport={'width':W,'height':Hh},has_touch=True,is_mobile=True,service_workers='block',device_scale_factor=float(os.environ.get('OLC','1')));cx.set_default_timeout(5000);pg=cx.new_page();pg.E=[];pg.on('pageerror',lambda e:pg.E.append(str(e)[:200]))
    pg.route('**/vendor/supabase/supabase.js*',lambda q:q.fulfill(body=open(D+'sahte.js',encoding='utf-8').read(),content_type='application/javascript'))
    pg.route('**/js/sunucu.js*',lambda q:q.fulfill(body=SUN,content_type='application/javascript'));pg.route('**/version.json*',lambda q:q.fulfill(body=json.dumps({'v':VER,'apk':6,'google':google}),content_type='application/json'));pg.route('https://**/*',lambda q:q.abort())
    if native:pg.add_init_script(NAT)
    if os.environ.get('GFX'):pg.add_init_script("localStorage.setItem('fa_gfx','%s')"%os.environ['GFX'])
    pg.goto('http://127.0.0.1:%s/index.html'%PORT);return cx,pg
gir="()=>!!document.querySelector('#gir:not(.son)')";men="()=>document.getElementById('menu').classList.contains('mm')&&document.getElementById('menu').style.display=='flex'"
def bekle(pg,f,t=9000):
    try:pg.wait_for_function(f,timeout=t);return True
    except Exception:return False
import time
AD=sys.argv[4] if len(sys.argv)>4 else 'u'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    try:
        cx,pg=ac(b);print('giriş',bekle(pg,gir));
        if os.environ.get('GFX'):pg.evaluate('()=>{GQ=1;saveSet()}');pg.reload();print('düşük',bekle(pg,gir),pg.evaluate('()=>document.body.className'))
        os.environ.get('GFX') or pg.evaluate("()=>localStorage.setItem('fa_gfx','high')");pg.wait_for_timeout(3800);pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk','Deneme_Bir')
        pg.evaluate("()=>{const t0=performance.now();window.__L=[];const f=()=>{const e=document.getElementById('gir'),v=document.querySelector('.gr-v');window.__L.push([Math.round(performance.now()-t0),e?e.className:'-',v?+v.currentTime.toFixed(2):null]);if(performance.now()-t0<9000)requestAnimationFrame(f)};f()}")
        pg.click('#gro');t0=time.time();k=0
        r=pg.evaluate("""()=>new Promise(r=>{const t0=performance.now();let v=null;const f=[];const ara=()=>{v=document.querySelector('.gr-v');if(!v)return performance.now()-t0<6000?requestAnimationFrame(ara):r('film yok');const g=(n,m)=>{f.push([n,m.presentedFrames,m.mediaTime]);v.requestVideoFrameCallback(g)};v.requestVideoFrameCallback(g);const b=setInterval(()=>{if(!document.querySelector('.gr-v')){clearInterval(b);const q=v.getVideoPlaybackQuality?v.getVideoPlaybackQuality():{};const a=f.map((x,i)=>i?x[0]-f[i-1][0]:0).slice(1).sort((x,y)=>x-y);r({kare:f.length,sure:Math.round(f[f.length-1][0]-f[0][0]),medyan:+a[a.length>>1].toFixed(1),enuzun:+a[a.length-1].toFixed(1),dusen:q.droppedVideoFrames,toplam:q.totalVideoFrames})}},50)};ara()})""");print('film akışı',r,flush=True)
        L=pg.evaluate("()=>window.__L");s=[x for x in L if x[1] and 'uc' in x[1]]
        d=[b[0]-a[0] for a,b in zip(s,s[1:])];print('uçuş karesi',len(s),'süre',s[-1][0]-s[0][0] if s else 0,'en uzun kare',max(d) if d else 0);print('hatalar',pg.E)
        print(pg.evaluate("()=>[document.querySelectorAll('#gir,.gr-v').length,document.getElementById('menu').className,localStorage.getItem('fa_egt')]"))
    finally:b.close()
srv.shutdown()
