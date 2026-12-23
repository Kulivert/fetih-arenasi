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

    # W) web: Google'ın kendi penceresi (sahte GIS)
    import hashlib
    b,pg,errs=run(p,'web-gis',gis='fake')
    pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-w','web.oyuncu@gmail.com')))
    pg.wait_for_timeout(1500);pg.click('#ab1');pg.wait_for_timeout(400);pg.click('#gsb');pg.wait_for_timeout(300)
    chk('W kart hazır düğmeyle açıldı (bekleme yok)',pg.locator('.cfm #gwbox #fakegis').count()==1)
    chk('W web: Google kartı ve düğmesi açıldı',pg.locator('.cfm #gwbox #fakegis').count()==1)
    pg.evaluate("document.querySelector('#gsb')&&document.querySelector('#gsb').click()");pg.wait_for_timeout(200)
    chk('W ikinci kez basınca tek kart kalır',pg.locator('.cfm #gwbox').count()==1)
    chk('W yönlendirme (OAuth) kullanılmadı',pg.evaluate('window.__oauth')is None)
    pg.screenshot(path=D+'/W-kart.png')
    pg.click('#fakegis',force=True);pg.wait_for_timeout(200)
    chk('W açılır açılmaz gelen dokunuş (hayalet tık) yok sayıldı',pg.evaluate('window.__idt')is None)
    pg.wait_for_timeout(1500);gi=pg.evaluate('window.__gisInit');pg.click('#fakegis');pg.wait_for_timeout(1500)
    it=pg.evaluate('window.__idt')
    chk('W istemci kimliği doğru',gi and gi['client_id']=='123-test.apps.googleusercontent.com',gi and gi.get('client_id'))
    chk('W Google nonce = SHA-256(ham nonce), Supabase ham nonce',it and gi and hashlib.sha256(it['nonce'].encode()).hexdigest()==gi['nonce'],(it,gi and gi.get('nonce')))
    chk('W signInWithIdToken google',it and it['provider']=='google',it)
    chk('W kart kapandı, ad ekranı açıldı',pg.locator('.cfm #gwbox').count()==0 and pg.locator('#gacv[data-k="ad"]').count()==1)
    chk('W sayfa hatası yok',not errs,errs)
    b.close()
    b,pg,errs=run(p,'web-gis-iptal',gis='fake')
    pg.click('#ab1');pg.wait_for_timeout(400);pg.click('#gsb');pg.wait_for_timeout(700)
    pg.click('.cfm .sk');pg.wait_for_timeout(500)
    chk('W vazgeç: kart kapandı, hata yok, giriş yok',pg.locator('.cfm #gwbox').count()==0 and pg.evaluate('window.__idt')is None and 'hata' not in txt(pg,'#er').lower(),txt(pg,'#er'))
    b.close()
    b,pg,errs=run(p,'web-standalone',gis='fake',extra="Object.defineProperty(navigator,'standalone',{value:true});")
    pg.click('#ab1');pg.wait_for_timeout(400);pg.click('#gsb');pg.wait_for_timeout(700)
    chk('W ana ekran uygulaması: kart açıldı, yönlendirme henüz yok',pg.locator('#gwbox #fakegis').count()==1 and pg.evaluate('window.__oauth')is None)
    chk('W yedek bağlantı ilk anda gizli',pg.evaluate("getComputedStyle(document.querySelector('.gyd')).opacity")=='0')
    pg.wait_for_timeout(5600)
    chk('W yedek bağlantı 5 sn sonra görünür',float(pg.evaluate("getComputedStyle(document.querySelector('.gyd')).opacity"))>0.5)
    pg.screenshot(path=D+'/W-yedek.png')
    pg.click('.gyd');pg.wait_for_timeout(600)
    chk('W yedek bağlantı: eski yönlendirme',pg.evaluate('window.__oauth')is not None and pg.locator('.cfm #gwbox').count()==0)
    b.close()
    b,pg,errs=run(p,'web-standalone2',gis='fake',extra="Object.defineProperty(navigator,'standalone',{value:true});")
    pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-s','ana.ekran@gmail.com')))
    pg.wait_for_timeout(1500);pg.click('#ab1');pg.wait_for_timeout(400);pg.click('#gsb');pg.wait_for_timeout(1200);pg.screenshot(path=D+'/W-ana.png')
    pg.click('#fakegis');pg.wait_for_timeout(1500)
    chk('W ana ekran: pencereyle giriş tamam, ad ekranı',pg.evaluate('window.__idt')is not None and pg.locator('#gacv[data-k="ad"]').count()==1)
    chk('W ana ekran: sayfa hatası yok',not errs,errs)
    b.close()

    gu=u_email('g9','g9@gmail.com','Gcuoyun',prov=['google'],ident=[{'provider':'google','identity_data':{'email':'g9@gmail.com','sub':'sub-g9'}}])
    b,pg,errs=run(p,'dbg13',seed={'st':{'users':{'g9':gu},'profiles':{'g9':{'nick':'Gcuoyun'}},'looks':{}},'ses':ses(gu)},native='new')
    for t in (500,1500,3000,6000):
        pg.wait_for_timeout(t)
        print(t,'ntfs:',repr(pg.evaluate("document.getElementById('ntfs')&&document.getElementById('ntfs').innerText")),'gb:',pg.evaluate('window.__fk.gb'),'gacv:',pg.locator('#gacv').count())
    print(errs);b.close()
SRV.terminate()
