# giriş akışı denemesi (sahte sunucu): python3 -I akis.py PORT KÖK [WxH]
import sys,json,threading,functools,re,base64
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
VER=re.search(r'v(\d+\.\d+)',open(KOK+'/index.html',encoding='utf-8').read())[1]
b64=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
TOK=lambda s,e:b64({'alg':'none'})+'.'+b64({'sub':s,'email':e,'name':'Gizli Ad','picture':''})+'.x'
NAT="window.FetihNative={lv:()=>1000000,pv:()=>'%s',playUpdate(){},gsi(c,n){setTimeout(()=>window.faGsi(window.__gst||'ok',window.__gtk||''),60)},gsOut(){}};"%VER
n=[0,0]
def chk(a,c,i=''):n[0 if c else 1]+=1;print(('TAMAM ' if c else 'HATA  ')+a+('' if c else '  '+str(i)[:240]),flush=True)
def ac(b,native=False,google=1):
    cx=b.new_context(viewport={'width':W,'height':Hh},has_touch=True,is_mobile=True,service_workers='block');cx.set_default_timeout(5000);pg=cx.new_page();pg.E=[];pg.on('pageerror',lambda e:pg.E.append(str(e)[:200]))
    pg.route('**/vendor/supabase/supabase.js*',lambda q:q.fulfill(body=open(D+'sahte.js',encoding='utf-8').read(),content_type='application/javascript'))
    pg.route('**/js/sunucu.js*',lambda q:q.fulfill(body=SUN,content_type='application/javascript'));pg.route('**/version.json*',lambda q:q.fulfill(body=json.dumps({'v':VER,'apk':6,'google':google}),content_type='application/json'));pg.route('https://**',lambda q:q.abort())
    if native:pg.add_init_script(NAT)
    pg.goto('http://127.0.0.1:%s/index.html'%PORT);return cx,pg
gir="()=>!!document.querySelector('#gir:not(.son)')";men="()=>document.getElementById('menu').classList.contains('mm')&&document.getElementById('menu').style.display=='flex'"
def bekle(pg,f,t=9000):
    try:pg.wait_for_function(f,timeout=t);return True
    except Exception:return False
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    try:
        S=sys.argv[4] if len(sys.argv)>4 else 'ABC'
        if 'A' in S:
            cx,pg=ac(b);chk('ilk açılışta giriş ekranı geliyor',bekle(pg,gir));chk('menü hiç çizilmedi',pg.evaluate("()=>document.getElementById('menu').innerHTML.length==0&&document.getElementById('menu').style.display=='none'"))
            pg.evaluate("()=>showMenu()");chk('menü çağrılsa da giriş ekranında kalıyor',pg.evaluate(gir) and not pg.evaluate(men))
            pg.wait_for_timeout(3000);pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk','Deneme_Bir');pg.click('#gro')
            chk('misafir kaydı sonrası menü açıldı',bekle(pg,men),pg.inner_text('body')[:200]);chk('ilk hesap için eğitim işareti kondu',pg.evaluate("()=>localStorage.getItem('fa_egt')")=='1',pg.evaluate("()=>localStorage.getItem('fa_egt')"))
            pg.wait_for_timeout(1000);chk('giriş ekranı kaldırıldı',pg.locator('#gir').count()==0);chk('ad menüde',pg.inner_text('#acc .pin2 b')=='Deneme_Bir')
            pg.reload();chk('yeniden açılınca doğrudan menü',bekle(pg,men) and pg.locator('#gir').count()==0)
            pg.wait_for_timeout(1500);chk('oturum sonradan da duruyor',pg.evaluate(men) and pg.locator('#gir').count()==0)
            pg.evaluate("()=>OLH.logout()");chk('çıkışta giriş ekranı geliyor',bekle(pg,gir));pg.wait_for_timeout(600);chk('kayıtlı misafir adıyla sunuluyor','Deneme_Bir' in pg.inner_text('#grm'),pg.inner_text('#gir'));pg.screenshot(path=D+'g/ak1.png')
            chk('çıkıştan sonra menü boş',not pg.evaluate(men));pg.click('#grm');chk('kayıtlı misafirle geri dönüldü',bekle(pg,men));chk('sayfa hatası yok',not pg.E,pg.E);cx.close()
        if 'B' in S:
            cx,pg=ac(b,True);bekle(pg,gir);pg.wait_for_timeout(3000);pg.evaluate("t=>{window.__gtk=t}",TOK('g-1','yeni@example.com'));pg.click('#gsb');chk('Google ile ilk girişte ad soruluyor',bekle(pg,"()=>!!document.querySelector('#gacv[data-k=ad] #gnk')"));pg.wait_for_timeout(500);pg.screenshot(path=D+'g/ak2.png')
            chk('ad seçilmeden menü yok',not pg.evaluate(men) and pg.evaluate(gir));pg.reload();chk('yarıda kapatınca yine ad soruluyor',bekle(pg,"()=>!!document.querySelector('#gacv[data-k=ad] #gnk')"));pg.wait_for_timeout(600);chk('arkasında giriş ekranı var',pg.evaluate(gir));chk('menü görünmüyor',not pg.evaluate("()=>document.getElementById('menu').style.display=='flex'&&!document.getElementById('gir')"))
            pg.fill('#gnk','GoogleAli');pg.click('#gok');chk('ad kaydedilince menü',bekle(pg,men));pg.wait_for_timeout(900);chk('ekranlar kapandı',pg.locator('#gir,#gacv').count()==0);chk('eğitim işareti',pg.evaluate("()=>localStorage.getItem('fa_egt')")=='1')
            pg.evaluate("()=>{localStorage.removeItem('fa_egt');OLH.logout()}");bekle(pg,gir);pg.wait_for_timeout(500);pg.evaluate("t=>{window.__gtk=t}",TOK('g-1','yeni@example.com'));pg.click('#gsb');chk('eski Google hesabı doğrudan menüye geçiyor',bekle(pg,men));chk('eski hesapta eğitim zorunlu değil',pg.evaluate("()=>localStorage.getItem('fa_egt')") is None);chk('sayfa hatası yok',not pg.E,pg.E);cx.close()
        if 'C' in S:
            cx,pg=ac(b,True);bekle(pg,gir);pg.wait_for_timeout(3000);pg.evaluate("()=>{window.__gst='iptal'}");pg.click('#gsb');pg.wait_for_timeout(700);chk('Google vazgeçilince ekran kullanılabilir',pg.evaluate("()=>!document.querySelector('.gr-a.mes')&&!!document.querySelector('#gsb')"));
            pg.evaluate("()=>Object.defineProperty(navigator,'onLine',{get:()=>false,configurable:true})");pg.click('#grm');pg.wait_for_timeout(200);chk('internet yokken açık uyarı','Bağlantı' in pg.inner_text('#er') or 'bağlantı' in pg.inner_text('#er'),pg.inner_text('#er'));pg.evaluate("()=>Object.defineProperty(navigator,'onLine',{get:()=>true,configurable:true})")
            pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk','ab');pg.click('#gro');pg.wait_for_timeout(150);chk('kısa ad uyarısı','3' in pg.inner_text('#er'),pg.inner_text('#er'));chk('yazarken ekran kaymıyor',pg.evaluate("()=>{const e=document.getElementById('gir');return e.scrollLeft==0&&e.scrollTop==0&&scrollX==0}"))
            chk('eski şifreli misafir girişi hiçbir yerde yok',pg.locator('#gre,#pw1').count()==0 and 'şifre' not in pg.inner_text('#gir').lower(),pg.inner_text('#gir'));chk('sayfa hatası yok',not pg.E,pg.E);cx.close()
            cx,pg=ac(b,False,0);bekle(pg,gir);pg.wait_for_timeout(2500);chk('Google kapalıysa e-posta girişi sunuluyor',pg.locator('#grp').count()==1,pg.inner_text('#gir'));pg.click('#grp');pg.wait_for_timeout(500);chk('e-posta ekranında misafir seçeneği yok','isafir' not in pg.inner_text('#menu') and pg.locator('#em').count()==1,pg.inner_text('#menu'));pg.evaluate("()=>[...document.querySelectorAll('#menu button')].pop().click()");pg.wait_for_timeout(400);chk('geri basınca giriş ekranı',pg.is_visible('#grm'));cx.close()
    finally:b.close()
srv.shutdown();print('SONUÇ:',n[0],'tamam,',n[1],'hata')
