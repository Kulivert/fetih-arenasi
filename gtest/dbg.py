import json,sys,base64,time,subprocess,os,struct,zlib
from playwright.sync_api import sync_playwright
R='/home/user/fetih-arenasi';D=os.path.dirname(os.path.abspath(__file__));PORT=8771
FAKE=open(D+'/sahte-supabase.js',encoding='utf-8').read()
import re
SUN=re.sub(r'const GCID="[^"]*";','const GCID="123-test.apps.googleusercontent.com";',open(R+'/js/sunucu.js',encoding='utf-8').read(),count=1)
assert 'const GCID="123-test' in SUN
def png():
    w=h=8;raw=b''.join(b'\x00'+bytes([200,40,40])*w for _ in range(h))
    c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+c(b'IDAT',zlib.compress(raw))+c(b'IEND',b'')
PNG=png()
def tok(sub,email,pic='https://lh3.googleusercontent.com/a/test=s96-c'):
    b=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
    return b({'alg':'none'})+'.'+b({'sub':sub,'email':email,'picture':pic,'name':'Gizli Ad'})+'.x'
SRV=subprocess.Popen([sys.executable,'-m','http.server',str(PORT)],cwd=R,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
OK=[];BAD=[]
def chk(ad,c,info=''):
    (OK if c else BAD).append(ad);print(('TAMAM ' if c else 'HATA  ')+ad+('' if c else '  '+str(info)[:300]))
INIT="localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');"
def run(p,name,seed=None,native=None,google=True,w=844,h=390,hash_='',extra='',gis='off'):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':w,'height':h},service_workers='block').new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/vendor/supabase/supabase.js*',lambda r:r.fulfill(body=FAKE,content_type='application/javascript'))
    pg.route('**/js/sunucu.js*',lambda r:r.fulfill(body=SUN,content_type='application/javascript'))
    vj={'v':'5.34','apk':5};
    if google: vj['google']=1
    pg.route('**/version.json*',lambda r:r.fulfill(body=json.dumps(vj),content_type='application/json'))
    pg.route('https://lh3.googleusercontent.com/**',lambda r:r.fulfill(body=PNG,content_type='image/png',headers={'access-control-allow-origin':'*'}))
    if gis=='fake': pg.route('https://accounts.google.com/gsi/client*',lambda r:r.fulfill(body="window.google={accounts:{id:{initialize(o){window.__gisInit=o},renderButton(el,o){const b=document.createElement('button');b.id='fakegis';b.textContent='G';b.style.cssText='width:200px;height:40px';b.onclick=()=>setTimeout(()=>window.__gisInit.callback({credential:window.__gtk}),30);el.appendChild(b);window.__gisBtn=o}}}};",content_type='application/javascript'))
    else: pg.route('https://accounts.google.com/**',lambda r:r.abort())
    pg.route('**/sw.js*',lambda r:r.fulfill(status=404,body=''))
    s=INIT+extra
    if seed: s+="if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');localStorage.setItem('__fk',%s);localStorage.setItem('__fks',%s);}"%(json.dumps(json.dumps(seed['st'])),json.dumps(json.dumps(seed.get('ses'))))
    if native=='new': s+="window.FetihNative={lv:()=>1000000,pv:()=>'5.34',playUpdate(){window.__pu=1},gsi(c,n){window.__gsi=[c,n];setTimeout(()=>window.faGsi(window.__gst||'ok',window.__gtk||''),40)},gsOut(){window.__gso=(window.__gso||0)+1}};"
    if native=='old': s+="window.FetihNative={lv:()=>1000000,pv:()=>'5.34',playUpdate(){window.__pu=1}};"
    pg.add_init_script(s)
    pg.goto('http://localhost:%d/%s'%(PORT,hash_));pg.wait_for_timeout(2500)
    return b,pg,errs
def u_email(id_,email,nick,prov=None,ident=None):
    return {'id':id_,'email':email,'pw':'sifre12','user_metadata':{'nick':nick},'app_metadata':{'providers':prov or ['email']},'identities':ident or []}
def ses(u): return {'access_token':'at-'+u['id'],'refresh_token':'r','user':u}
def txt(pg,sel):
    try: return pg.inner_text(sel)
    except Exception: return ''
with sync_playwright() as p:
    b,pg,errs=run(p,'dbg',gis='fake')
    pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-w','web.oyuncu@gmail.com')))
    pg.wait_for_timeout(1500)
    print('hazır kart:',pg.evaluate("[document.querySelectorAll('.gwc').length,document.querySelectorAll('.gwc #fakegis').length, typeof window.__gisInit]"))
    pg.click('#ab1');pg.wait_for_timeout(400);pg.click('#gsb');pg.wait_for_timeout(300)
    print('kart:',pg.evaluate("[document.querySelectorAll('.cfm').length,document.querySelectorAll('.cfm #fakegis').length,document.querySelectorAll('.gwc').length]"))
    pg.evaluate("document.querySelector('#gsb')&&document.querySelector('#gsb').click()");pg.wait_for_timeout(200)
    print('ikinci tık sonrası:',pg.evaluate("[document.querySelectorAll('.cfm').length,document.querySelectorAll('.cfm #fakegis').length,document.querySelectorAll('.gwc').length]"))
    pg.click('#fakegis',force=True);pg.wait_for_timeout(200)
    print('hayalet sonrası:',pg.evaluate('window.__idt'))
    pg.wait_for_timeout(1500)
    pg.click('#fakegis');pg.wait_for_timeout(1500)
    print('sonra:',pg.evaluate("[window.__idt, document.querySelectorAll('.cfm').length, document.querySelectorAll('.gwc').length]"),errs)
    print(txt(pg,'#er'))
    b.close()
SRV.terminate()
