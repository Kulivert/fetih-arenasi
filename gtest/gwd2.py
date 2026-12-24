import json,sys,base64,time,subprocess,os,struct,zlib
from playwright.sync_api import sync_playwright
R='/tmp/claude-0/s/974029130000/scratchpad/deneme';D=os.path.dirname(os.path.abspath(__file__));PORT=8782
FAKE=open('/tmp/claude-0/s/974029130000/scratchpad/giris/sahte.js',encoding='utf-8').read()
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
def kapi(pg):   # yeni giriş ekranı: menü yerine doğrudan açılır
    pg.wait_for_selector('#gir:not(.son) .gr-a button',timeout=7000);pg.wait_for_timeout(900)
def egt(pg):   # ilk hesapta zorunlu eğitim başlar; testte bitirilip menüye geçilir
    try:pg.wait_for_function("()=>typeof EG!='undefined'&&EG.e&&!document.getElementById('gir')",timeout=8000)
    except Exception:return False
    pg.wait_for_timeout(300);pg.evaluate('()=>egBit()');pg.wait_for_function("()=>!document.getElementById('eg')&&!document.getElementById('blt')",timeout=7000);pg.wait_for_timeout(400);return True
def misafirAc(pg,ad):   # misafir hesabını ekrandan açar
    kapi(pg);pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk',ad);pg.click('#gro')
def txt(pg,sel):
    try: return pg.inner_text(sel)
    except Exception: return ''
with sync_playwright() as p:
    eu=u_email('e1','eski@hotmail.com','Eskici');mu=u_email('m1','m-6b61727461@misafir.fetiharenasi.app','karta');mu['user_metadata']['guest']=True;import hashlib
    SEC=sys.argv[1:]
    if not SEC or 'W' in SEC:
        # W) web: Google'ın kendi penceresi (sahte GIS)
        import hashlib
        b,pg,errs=run(p,'web-gis',gis='fake')
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-w','web.oyuncu@gmail.com')))
        pg.wait_for_timeout(1500);kapi(pg);pg.click('#gsb');pg.wait_for_timeout(300)
        chk('W kart hazır düğmeyle açıldı (bekleme yok)',pg.locator('.cfm #gwbox #fakegis').count()==1)
        chk('W web: Google kartı ve düğmesi açıldı',pg.locator('.cfm #gwbox #fakegis').count()==1)
        pg.evaluate("document.querySelector('#gsb')&&document.querySelector('#gsb').click()");pg.wait_for_timeout(200)
        chk('W ikinci kez basınca tek kart kalır',pg.locator('.cfm #gwbox').count()==1)
        chk('W yönlendirme (OAuth) kullanılmadı',pg.evaluate('window.__oauth')is None)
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
        kapi(pg);pg.click('#gsb');pg.wait_for_timeout(700)
        pg.click('.cfm .sk');pg.wait_for_timeout(500)
        chk('W vazgeç: kart kapandı, hata yok, giriş yok',pg.locator('.cfm #gwbox').count()==0 and pg.evaluate('window.__idt')is None and 'hata' not in txt(pg,'#er').lower(),txt(pg,'#er'))
        b.close()
        b,pg,errs=run(p,'web-standalone',gis='fake',extra="Object.defineProperty(navigator,'standalone',{value:true});")
        kapi(pg);pg.click('#gsb');pg.wait_for_timeout(700)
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
        pg.wait_for_timeout(1500);kapi(pg);pg.click('#gsb');pg.wait_for_timeout(1200);pg.screenshot(path=D+'/W-ana.png')
        pg.click('#fakegis');pg.wait_for_timeout(1500)
        chk('W ana ekran: pencereyle giriş tamam, ad ekranı',pg.evaluate('window.__idt')is not None and pg.locator('#gacv[data-k="ad"]').count()==1)
        chk('W ana ekran: sayfa hatası yok',not errs,errs)
        b.close()
    if not SEC or '1' in SEC:
        # 1) web, çıkış yapılmış: giriş ekranı Google + misafir, e-posta alanı yok; Google OAuth yönlendirmesi
        b,pg,errs=run(p,'web-giris')
        kapi(pg)
        chk('1 giriş ekranında Google düğmesi var',pg.locator('#gsb').count()==1)
        chk('1 e-posta alanı yok',pg.locator('#em').count()==0)
        chk('1 misafir seçeneği var','Misafir' in txt(pg,'#gir'))
        pg.screenshot(path=D+'/1-giris.png')
        pg.click('#gsb');pg.wait_for_timeout(500)
        o=pg.evaluate('window.__oauth')
        chk('1 web: signInWithOAuth google + hesap seçtir',o and o['provider']=='google' and o['options']['queryParams']['prompt']=='select_account' and o['options']['redirectTo'].endswith('/'),o)
        pg.click('#gsb');pg.wait_for_timeout(300)
        chk('1 sayfa hatası yok',not errs,errs)
        b2,pg2,errs2=run(p,'mail',hash_='#error=server_error&error_code=email_exists&error_description=x')
        pg2.wait_for_timeout(900)
        chk('1 e-posta çakışma mesajı ekranda', 'başka bir oyun hesabında kayıtlı' in pg2.inner_text('body'))
        b2.close()
        chk('1 kullanıcı adı ipucunda harf/rakam yazmıyor', pg.evaluate("document.body.innerHTML.includes('harf veya rakam')")==False)
        b.close()
    if not SEC or '1b' in SEC:
        # 1b) Google kapalıyken eski ekran
        b,pg,errs=run(p,'eski',google=False)
        kapi(pg)
        pg.click('#grp');pg.wait_for_timeout(700)
        chk('1b Google kapalı: e-posta girişi duruyor',pg.locator('#em').count()==1 and pg.locator('#gsb').count()==0)
        b.close()
    if not SEC or '2' in SEC:
        # 2) Android yeni sürüm: yeni Google hesabı -> ad ekranı -> resim
        b,pg,errs=run(p,'and-yeni',native='new')
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-yeni','yeni.oyuncu@gmail.com')))
        kapi(pg);pg.click('#gsb');pg.wait_for_timeout(1500)
        g=pg.evaluate('window.__gsi');it=pg.evaluate('window.__idt')
        chk('2 telefon penceresi istemci kimliği ve nonce ile açıldı',g and g[0]=='123-test.apps.googleusercontent.com' and len(g[1])>=16,g)
        chk('2 signInWithIdToken aynı ham nonce ile',it and it['provider']=='google' and it['nonce']==g[1],it)
        chk('2 ad ekranı açıldı',pg.locator('#gacv[data-k="ad"]').count()==1)
        chk('2 e-posta adı kullanıcı adı olarak yazılmadı',pg.evaluate("localStorage.getItem('fa_nick')") in (None,''),pg.evaluate("localStorage.getItem('fa_nick')"))
        chk('2 Google adı ekranda yok','Gizli Ad' not in pg.inner_text('body') and 'yeni.oyuncu' not in pg.inner_text('#gacv'))
        pg.screenshot(path=D+'/2-ad.png')
        pg.fill('#gnk','a');pg.click('#gok');pg.wait_for_timeout(300)
        chk('2 kısa ad reddedildi',len(txt(pg,'#gerr'))>3,txt(pg,'#gerr'))
        pg.fill('#gnk','Kartal1');pg.click('#gok');chk('2 yeni hesapta eğitim açıldı',egt(pg));pg.wait_for_timeout(700)
        fk=pg.evaluate('window.__fk');uid=[k for k,v in fk['users'].items() if v['email']=='yeni.oyuncu@gmail.com'][0]
        chk('2 ad kaydedildi',fk['profiles'].get(uid,{}).get('nick')=='Kartal1' and pg.locator('#gacv').count()==0,fk['profiles'])
        chk('2 hesap bilgisine ad yazıldı',fk['users'][uid]['user_metadata'].get('nick')=='Kartal1')
        lk=fk['looks'].get(uid,{})
        chk('2 Google resmi profil resmi oldu',str(lk.get('photo','')).startswith('data:image/jpeg'),lk)
        chk('2 resim bir kez alındı işareti',fk['users'][uid]['user_metadata'].get('gp')==1)
        chk('2 menüde ad görünüyor','Kartal1' in txt(pg,'#acc'))
        # hesap ekranı: şifre yok
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(800);pg.click('#pfg');pg.wait_for_timeout(800)
        t=txt(pg,'#menu')
        chk('2 hesap ekranında şifre değiştir yok','Şifre Değiştir' not in t and 'Google hesabı' in t,t[:200])
        pg.screenshot(path=D+'/2-hesap.png')
        # profil resmi seçici
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfe');pg.wait_for_timeout(1200)
        chk('2 seçicide ilk kutu Google resmi, ikinci baş harf',pg.evaluate("(()=>{const a=[...document.querySelectorAll('.avg2 .avb')];return a[0]&&a[0].dataset.k=='gg'&&a[0].classList.contains('on')&&a[1].dataset.k=='lt'&&a[1].innerText.trim()=='K'})()"))
        pg.screenshot(path=D+'/2-secici.png')
        pg.click('.avb[data-k="lt"]');pg.wait_for_timeout(800)
        chk('2 baş harf seçilince resim kalktı',pg.evaluate("window.__fk.looks[%s].photo"%json.dumps(uid)) is None)
        pg.click('.avb[data-k="gg"]');pg.wait_for_timeout(1000)
        chk('2 Google resmi geri seçildi',str(pg.evaluate("window.__fk.looks[%s].photo"%json.dumps(uid))).startswith('data:image/jpeg'))
        pg.click('.avb[data-i="0"]');pg.wait_for_timeout(800)
        chk('2 hayvan seçilebiliyor',pg.evaluate("window.__fk.looks[%s].avatar"%json.dumps(uid))==0)
        # silme: yanlış Google hesabı
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfg');pg.wait_for_timeout(600)
        pg.locator('button.mi',has_text='Hesabı Sil').click();pg.wait_for_timeout(500)
        chk('2 silme Google ile onaylanıyor','Google ile Onayla' in txt(pg,'#menu') and pg.locator('#dp').count()==0)
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-baska','b@gmail.com')))
        pg.locator('button.mi',has_text='Google ile Onayla').click();pg.wait_for_timeout(800)
        chk('2 başka Google hesabıyla silinmedi','seçmelisin' in txt(pg,'#er') and uid in pg.evaluate('window.__fk.users'),txt(pg,'#er'))
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-yeni','yeni.oyuncu@gmail.com')))
        pg.locator('button.mi',has_text='Google ile Onayla').click();pg.wait_for_timeout(1200)
        chk('2 son onay soruldu ve silme beklemede','son onay' in txt(pg,'.cfm').lower() and uid in pg.evaluate('window.__fk.users'))
        pg.locator('.cfm .go').click();pg.wait_for_timeout(1500)
        chk('2 doğru Google hesabıyla silindi',uid not in pg.evaluate('window.__fk.users') and pg.evaluate('window.__gso')>=1)
        chk('2 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '3' in SEC:
        # 3) eski e-posta hesabı (oturum açık), Android yeni: zorunlu bağlama, resim değişir
        eu=u_email('e1','eski@hotmail.com','Eskici');st={'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{'e1':{'avatar':3,'photo':None,'frame':None}}}
        b,pg,errs=run(p,'bagla',seed={'st':st,'ses':ses(eu)},native='new')
        chk('3 zorunlu bağlama ekranı',pg.locator('#gacv[data-k="bag"]').count()==1)
        chk('3 kapatma düğmesi yok, yalnızca çıkış',pg.locator('#gacv .sk').count()==0 and pg.locator('#glo').count()==1)
        pg.screenshot(path=D+'/3-bagla.png')
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-e1','semih@gmail.com')))
        pg.click('#gok');pg.wait_for_timeout(2500)
        fk=pg.evaluate('window.__fk')
        chk('3 Google bağlandı, ekran kapandı','google' in fk['users']['e1']['app_metadata']['providers'] and pg.locator('#gacv').count()==0)
        chk('3 aynı hesap: ad ve e-posta korunuyor',fk['users']['e1']['email']=='eski@hotmail.com' and fk['profiles']['e1']['nick']=='Eskici')
        chk('3 eski resim Google resmiyle değişti',str(fk['looks']['e1'].get('photo','')).startswith('data:image/jpeg'),fk['looks']['e1'])
        pg.evaluate('location.reload()');pg.wait_for_timeout(2500)
        chk('3 yeniden açılınca ekran gelmiyor',pg.locator('#gacv').count()==0)
        pg.screenshot(path=D+'/3-yeniden.png')
        chk('3 yeniden açılınca oturum ve ad duruyor',pg.evaluate("localStorage.getItem('fa_nick')")=='Eskici')
        # çıkış: Google hesabı -> gsOut
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfg');pg.wait_for_timeout(600)
        pg.locator('button.mi',has_text='Çıkış Yap').click();pg.wait_for_timeout(800)
        chk('3 çıkışta telefondaki Google seçimi temizlendi',pg.evaluate('window.__gso')==1 and pg.locator('#gir').count()==1)
        chk('3 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '4' in SEC:
        # 4) çakışma
        gu_=u_email('g2','x@gmail.com','Diger',['google'],[{'provider':'google','id':'sub-dolu','identity_data':{'sub':'sub-dolu','email':'x@gmail.com'}}])
        st={'users':{'e1':eu,'g2':gu_},'profiles':{'e1':{'nick':'Eskici'},'g2':{'nick':'Diger'}},'looks':{}}
        b,pg,errs=run(p,'cakisma',seed={'st':st,'ses':ses(eu)},native='new')
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-dolu','x@gmail.com')))
        pg.click('#gok');pg.wait_for_timeout(1500)
        chk('4 çakışma mesajı, ekran açık kaldı','başka bir oyun hesabına bağlı' in txt(pg,'#gerr') and pg.locator('#gacv[data-k="bag"]').count()==1,txt(pg,'#gerr'))
        pg.screenshot(path=D+'/4-cakisma.png')
        pg.evaluate("window.__gst='iptal'");pg.click('#gok');pg.wait_for_timeout(800)
        chk('4 iptal: hata yazmıyor',txt(pg,'#gerr').strip()=='',txt(pg,'#gerr'))
        chk('4 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '5' in SEC:
        # 5) eski uygulama
        b,pg,errs=run(p,'eski-uyg',seed={'st':{'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{}},'ses':ses(eu)},native='old')
        chk('5 eski uygulamada güncelle düğmesi',pg.locator('#gup').count()==1 and pg.locator('#gok').count()==0)
        pg.click('#gup');pg.wait_for_timeout(300)
        chk('5 güncelleme açıldı',pg.evaluate('window.__pu')==1)
        pg.click('#glo');pg.wait_for_timeout(1000)
        chk('5 çıkış yapılabiliyor',pg.locator('#gacv').count()==0 and pg.locator('#gir').count()==1)
        chk('5 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '6' in SEC:
        # 6) misafir
        mu=u_email('m1','m-6b61727461@misafir.fetiharenasi.app','karta');mu['user_metadata']['guest']=True
        b,pg,errs=run(p,'eskimisafir',seed={'st':{'users':{'m1':mu},'profiles':{'m1':{'nick':'karta'}},'looks':{}},'ses':ses(mu)},native='new')
        pg.wait_for_timeout(1500)
        chk('6 eski şifreli misafire zorunlu bağlama ekranı çıktı',pg.locator('#gacv[data-k="bag"]').count()==1)
        b.close()
        b,pg,errs=run(p,'misafir',seed={'st':{'users':{'m1':mu},'profiles':{'m1':{'nick':'karta'}},'looks':{}},'ses':ses(mu)},native='new',extra="localStorage.setItem('fa_guest',JSON.stringify({n:'karta',p:'x'}));")
        chk('6 cihaza bağlı misafire zorunlu ekran yok',pg.locator('#gacv').count()==0)
        pg.wait_for_timeout(2500)
        chk('6 profil resmi penceresi açıkken öneri kartı çıkmıyor',pg.locator('.cfm').count()==1 and pg.locator('#gask').count()==0)
        pg.click('.cfm .sk');pg.wait_for_timeout(4500)
        chk('6 pencere kapanınca menüde öneri kartı çıktı',pg.locator('#gask').count()==1)
        chk('6 öneri kartında 100 altın yazıyor','100 altın' in txt(pg,'#gask'),txt(pg,'#gask'))
        pg.screenshot(path=D+'/6-oneri.png')
        pg.click('#gask .gax');pg.wait_for_timeout(500)
        chk('6 öneri kapatılabiliyor',pg.locator('#gask').count()==0)
        pg.evaluate('showMenu()');pg.wait_for_timeout(3500)
        chk('6 öneri hemen yeniden çıkmıyor',pg.locator('#gask').count()==0)
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfg');pg.wait_for_timeout(600)
        t=txt(pg,'#menu')
        chk('6 hesapta Google bağla var, şifre değiştir yok','Google Hesabına Bağla' in t and 'Şifre Değiştir' not in t)
        pg.screenshot(path=D+'/6-cikis.png')
        pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-m1','misafir@gmail.com')))
        pg.locator('button.mi',has_text='Google Hesabına Bağla').click();pg.wait_for_timeout(2500)
        fk=pg.evaluate('window.__fk')
        chk('6 misafir Google\'a bağlandı',('google' in fk['users']['m1']['app_metadata']['providers']) and str(fk['looks'].get('m1',{}).get('photo','')).startswith('data:image/jpeg'))
        t=txt(pg,'#menu')
        chk('6 bağlanan misafir adını değiştirebilir, şifre seçeneği yok','Şifre Değiştir' not in t and 'Google Hesabına Bağla' not in t,t[:200])
        chk('6 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '7' in SEC:
        # 7) web: bağlama yönlendirmesinden çakışma hatasıyla dönüş, oturum korunur
        b,pg,errs=run(p,'web-donus',seed={'st':{'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{}},'ses':ses(eu)},extra="localStorage.setItem('fa_gm','1');",hash_='#error=server_error&error_code=identity_already_exists&error_description=Identity+is+already+linked+to+another+user')
        chk('7 dönüş hatası bağlama ekranında gösterildi','başka bir oyun hesabına bağlı' in txt(pg,'#gerr'),txt(pg,'#gerr'))
        chk('7 adres temizlendi, oturum duruyor','error' not in pg.evaluate('location.href') and pg.evaluate("JSON.parse(localStorage.getItem('__fks')||'null')") is not None)
        pg.click('#gok');pg.wait_for_timeout(500)
        l=pg.evaluate('window.__link')
        chk('7 web bağlama linkIdentity ile',l and l['provider']=='google' and l['options']['queryParams']['prompt']=='select_account',l)
        chk('7 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '8' in SEC:
        # 8) küçük ekran ve dikey ekranda zorunlu ekranlar
        for (w,h) in [(568,320),(390,844)]:
            b,pg,errs=run(p,'kucuk',seed={'st':{'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{}},'ses':ses(eu)},native='new',w=w,h=h)
            r=pg.evaluate("(()=>{const c=document.querySelector('#gacv .cfb').getBoundingClientRect(),b=document.querySelector('#gok').getBoundingClientRect(),o=document.querySelector('#glo').getBoundingClientRect();return [c.top>=0&&c.bottom<=innerHeight&&c.left>=0&&c.right<=innerWidth,b.height>=44,o.height>=44]})()")
            chk('8 %dx%d bağlama ekranı sığıyor, düğmeler 44px'%(w,h),all(r),r)
            pg.screenshot(path=D+'/8-%dx%d.png'%(w,h));b.close()
    if not SEC or '9' in SEC:
        # 9) şifresiz yeni misafir: ad ekranı, cihaza kayıt, çıkış, geri dönüş, kısıtlar
        b,pg,errs=run(p,'misafir-yeni')
        kapi(pg)
        pg.click('#grm');pg.wait_for_timeout(500)
        chk('9 ad ekranı: şifre alanı yok, ad alanı var',pg.locator('#nk').count()==1 and pg.locator('#pw1').count()==0 and pg.locator('#pw2').count()==0)
        pg.fill('#nk','Deneme1');pg.click('#gro');chk('9 yeni misafirde eğitim açıldı',egt(pg));pg.wait_for_timeout(500)
        fk=pg.evaluate('window.__fk');sv=pg.evaluate("localStorage.getItem('fa_guest')")
        chk('9 misafir hesabı oluştu',any(u['email'].startswith('m-') for u in fk['users'].values()))
        chk('9 kimlik bilgisi cihaza kaydedildi',bool(sv) and 'Deneme1' in sv and len(json.loads(sv)['p'])>=32,sv)
        chk('9 yeni misafire zorunlu bağlama ekranı yok',pg.locator('#gacv').count()==0)
        r=pg.evaluate("window.FA_SRV.__supa.friendAdd('baska').then(()=>'ok',e=>String(e.message))")
        chk('9 misafir arkadaş ekleyemez','Misafir hesabıyla arkadaş eklenemez' in r,r)
        pg.evaluate('OLH.friends()');pg.wait_for_timeout(1200)
        chk('9 misafir Arkadaşlarım: Google uyarısı çıktı, "Yükleniyor" ekranı takılı kalmadı',pg.locator('.cfm.gst').count()==1 and 'Yükleniyor' not in txt(pg,'#menu'),txt(pg,'#menu')[:120])
        pg.click('.cfm.gst .sk');pg.wait_for_timeout(300)
        chk('9 uyarı kapanınca menü kullanılabilir',pg.locator('.cfm.gst').count()==0)
        pg.evaluate("window.FA_SRV.__supa.signOut()");pg.wait_for_timeout(800)
        chk('9 çıkışta kayıtlı misafir silinmedi',bool(pg.evaluate("localStorage.getItem('fa_guest')")))
        pg.reload();pg.wait_for_timeout(2500)
        kapi(pg)
        pg.click('#grm');pg.wait_for_timeout(2500)
        chk('9 tekrar misafir olunca ad sorulmadan aynı hesaba dönüldü',pg.locator('#nk').count()==0 and pg.evaluate("window.FA_SRV.__supa.session().then(s=>!!s&&s.user.email.startsWith('m-'))"))
        chk('9 aynı hesap kullanıldı (yeni hesap açılmadı)',len([u for u in pg.evaluate('window.__fk')['users'].values() if u['email'].startswith('m-')])==1)
        chk('9 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '10' in SEC:
        # 10) alınmış ad
        b,pg,errs=run(p,'misafir-dolu',seed={'st':{'users':{'m9':{'id':'m9','email':'m-'+'Deneme1'.lower().encode().hex()+'@misafir.fetiharenasi.app','pw':'x','user_metadata':{'nick':'Deneme1'},'app_metadata':{'providers':['email']},'identities':[]}},'profiles':{'m9':{'nick':'Deneme1'}},'looks':{}},'ses':None})
        kapi(pg)
        pg.click('#grm');pg.wait_for_timeout(500)
        pg.fill('#nk','Deneme1');pg.click('#gro');pg.wait_for_timeout(1500)
        chk('10 alınmış ad reddedildi, kayıt tutulmadı','alınmış' in txt(pg,'#er') and not pg.evaluate("localStorage.getItem('fa_guest')"),txt(pg,'#er'))
        b.close()
    if not SEC or '12' in SEC:
        # 12) oyuncu ID'si: profilde görünür, arkadaş ekle ekranı ID'yi anlatır
        b,pg,errs=run(p,'oyuncu-id')
        misafirAc(pg,'IdDeneme');egt(pg);pg.wait_for_timeout(2500)
        if pg.locator('.cfm .sk').count(): pg.click('.cfm .sk');pg.wait_for_timeout(500)
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(1200)
        chk('12 profilde oyuncu ID görünüyor','#BJK1903' in txt(pg,'#menu') and 'ID' in txt(pg,'#menu'),txt(pg,'#menu')[:160])
        pg.screenshot(path=D+'/12-profil-id.png')
        chk('12 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '13' in SEC:
        # 13) Google bağlama ödülü: bir kez, +100 altın kartı
        gu=u_email('g9','g9@gmail.com','Gcuoyun',prov=['google'],ident=[{'provider':'google','identity_data':{'email':'g9@gmail.com','sub':'sub-g9'}}])
        obs="document.addEventListener('DOMContentLoaded',()=>{new MutationObserver(()=>{const e=document.getElementById('ntfs');if(e&&e.innerText)window.__ns=(window.__ns||'')+e.innerText}).observe(document.documentElement,{childList:true,subtree:true})});"
        b,pg,errs=run(p,'google-odul',seed={'st':{'users':{'g9':gu},'profiles':{'g9':{'nick':'Gcuoyun'}},'looks':{}},'ses':ses(gu)},native='new',extra=obs)
        pg.wait_for_timeout(500)
        ns=pg.evaluate('window.__ns||""')
        chk('13 Google hesabına 100 altın kartı çıktı','+100 altın kazandın' in ns,ns)
        pg.screenshot(path=D+'/13-odul.png')
        n0=pg.evaluate("window.__fk.gb")
        pg.reload();pg.wait_for_timeout(3000)
        chk('13 ikinci açılışta kart çıkmadı (bir kez)','kazandın' not in (pg.evaluate('window.__ns||""')) and n0==1,pg.evaluate('window.__ns||""'))
        chk('13 sayfa hatası yok',not errs,errs);b.close()
    if not SEC or '11' in SEC:
        # 11) misafir hesabı silme: şifre yerine kullanıcı adı yazılır
        b,pg,errs=run(p,'misafir-sil')
        misafirAc(pg,'Silinecek');egt(pg);pg.wait_for_timeout(2500)
        if pg.locator('.cfm .sk').count(): pg.click('.cfm .sk');pg.wait_for_timeout(500)
        pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfg');pg.wait_for_timeout(600)
        pg.locator('button.mi',has_text='Hesabı Sil').click();pg.wait_for_timeout(500)
        chk('11 silme ekranı kullanıcı adı istiyor, şifre yok',pg.locator('#dp').get_attribute('type')!='password' and 'kullanıcı adını' in txt(pg,'#menu'),txt(pg,'#menu')[:200])
        pg.fill('#dp','yanlis');pg.locator('button.mi',has_text='Kalıcı').click();pg.wait_for_timeout(500)
        chk('11 yanlış ad reddedildi','aynı değil' in txt(pg,'#er'))
        pg.fill('#dp','Silinecek');pg.locator('button.mi',has_text='Kalıcı').click();pg.wait_for_timeout(800)
        pg.locator('.cfm .sk').click();pg.wait_for_timeout(500)
        chk('11 son onayda vazgeçilince hesap silinmedi',bool(pg.evaluate("localStorage.getItem('fa_guest')")))
        pg.locator('button.mi',has_text='Kalıcı').click();pg.wait_for_timeout(800)
        pg.locator('.cfm .go').click();pg.wait_for_timeout(2500)
        chk('11 silinince kayıtlı misafir anahtarı da silindi',not pg.evaluate("localStorage.getItem('fa_guest')"))
        chk('11 sayfa hatası yok',not errs,errs);b.close()
SRV.terminate()
print('SONUÇ:',len(OK),'tamam,',len(BAD),'hata')
