import json,sys,base64,time,subprocess,os,struct,zlib
from playwright.sync_api import sync_playwright
R='/home/user/fetih-arenasi';D=os.path.dirname(os.path.abspath(__file__));PORT=8771
FAKE=open(D+'/sahte-supabase.js',encoding='utf-8').read()
SUN=open(R+'/js/sunucu.js',encoding='utf-8').read().replace('const GCID="";','const GCID="123-test.apps.googleusercontent.com";',1)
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
INIT="(()=>{const r=Storage.prototype.removeItem,st=Storage.prototype.setItem;Storage.prototype.removeItem=function(k){if(k==='fa_nick')console.log('RM fa_nick '+new Error().stack.split('\\n').slice(1,5).join(' | '));return r.call(this,k)}})();localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');"
def run(p,name,seed=None,native=None,google=True,w=844,h=390,hash_=''):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':w,'height':h})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:print('KONSOL',m.text[:600]) if m.text.startswith('RM') else None)
    pg.route('**/vendor/supabase/supabase.js*',lambda r:r.fulfill(body=FAKE,content_type='application/javascript'))
    pg.route('**/js/sunucu.js*',lambda r:r.fulfill(body=SUN,content_type='application/javascript'))
    vj={'v':'5.34','apk':5};
    if google: vj['google']=1
    pg.route('**/version.json*',lambda r:r.fulfill(body=json.dumps(vj),content_type='application/json'))
    pg.route('https://lh3.googleusercontent.com/**',lambda r:r.fulfill(body=PNG,content_type='image/png',headers={'access-control-allow-origin':'*'}))
    pg.route('**/sw.js*',lambda r:r.fulfill(status=404,body=''))
    s=INIT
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
    # 1) web, çıkış yapılmış: giriş ekranı Google + misafir, e-posta alanı yok; Google OAuth yönlendirmesi
    b,pg,errs=run(p,'web-giris')
    pg.click('#ab1');pg.wait_for_timeout(500)
    chk('1 giriş ekranında Google düğmesi var',pg.locator('#gsb').count()==1)
    chk('1 e-posta alanı yok',pg.locator('#em').count()==0)
    chk('1 misafir seçeneği var','Misafir' in txt(pg,'#menu'))
    pg.screenshot(path=D+'/1-giris.png')
    pg.click('#gsb');pg.wait_for_timeout(500)
    o=pg.evaluate('window.__oauth')
    chk('1 web: signInWithOAuth google + hesap seçtir',o and o['provider']=='google' and o['options']['queryParams']['prompt']=='select_account' and o['options']['redirectTo'].endswith('/'),o)
    pg.click('#gsb');pg.wait_for_timeout(300)
    chk('1 sayfa hatası yok',not errs,errs);b.close()
    # 1b) Google kapalıyken eski ekran
    b,pg,errs=run(p,'eski',google=False)
    pg.click('#ab1');pg.wait_for_timeout(500)
    chk('1b Google kapalı: e-posta girişi duruyor',pg.locator('#em').count()==1 and pg.locator('#gsb').count()==0)
    b.close()
    # 2) Android yeni sürüm: yeni Google hesabı -> ad ekranı -> resim
    b,pg,errs=run(p,'and-yeni',native='new')
    pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-yeni','yeni.oyuncu@gmail.com')))
    pg.click('#ab1');pg.wait_for_timeout(400);pg.click('#gsb');pg.wait_for_timeout(1500)
    g=pg.evaluate('window.__gsi');it=pg.evaluate('window.__idt')
    chk('2 telefon penceresi istemci kimliği ve nonce ile açıldı',g and g[0]=='123-test.apps.googleusercontent.com' and len(g[1])>=16,g)
    chk('2 signInWithIdToken aynı ham nonce ile',it and it['provider']=='google' and it['nonce']==g[1],it)
    chk('2 ad ekranı açıldı',pg.locator('#gacv[data-k="ad"]').count()==1)
    chk('2 e-posta adı kullanıcı adı olarak yazılmadı',pg.evaluate("localStorage.getItem('fa_nick')") in (None,''),pg.evaluate("localStorage.getItem('fa_nick')"))
    chk('2 Google adı ekranda yok','Gizli Ad' not in pg.inner_text('body') and 'yeni.oyuncu' not in pg.inner_text('#gacv'))
    pg.screenshot(path=D+'/2-ad.png')
    pg.fill('#gnk','a');pg.click('#gok');pg.wait_for_timeout(300)
    chk('2 kısa ad reddedildi',len(txt(pg,'#gerr'))>3,txt(pg,'#gerr'))
    pg.fill('#gnk','Kartal1');pg.click('#gok');pg.wait_for_timeout(2500)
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
    chk('2 doğru Google hesabıyla silindi',uid not in pg.evaluate('window.__fk.users') and pg.evaluate('window.__gso')>=1)
    chk('2 sayfa hatası yok',not errs,errs);b.close()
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
    print('DBG-once',pg.evaluate("[localStorage.getItem('fa_nick'),localStorage.getItem('fa_rem'),JSON.parse(localStorage.getItem('__fks')||'null')&&1]"))
    pg.evaluate('location.reload()');pg.wait_for_timeout(2500)
    print('DBG-ses',pg.evaluate("(async()=>{const c=window.supabase.createClient('a','b');const r=await c.auth.getSession();return [!!(r.data.session),String(window.supabase.__fake||'?'),localStorage.getItem('__fks').slice(0,80)]})()"))
    print('DBG-sonra',pg.evaluate("[localStorage.getItem('fa_nick'),localStorage.getItem('fa_rem'),JSON.parse(localStorage.getItem('__fks')||'null')&&1,document.querySelector('#acc')&&document.querySelector('#acc').innerText]"))
    chk('3 yeniden açılınca ekran gelmiyor',pg.locator('#gacv').count()==0)
    pg.screenshot(path=D+'/3-yeniden.png');print('DEBUG',pg.evaluate("[document.querySelector('#menu').className,(document.querySelector('.cfm')||{}).innerText,localStorage.getItem('__fks')&&1,document.title]"))
    # çıkış: Google hesabı -> gsOut
    pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfg');pg.wait_for_timeout(600)
    pg.locator('button.mi',has_text='Çıkış Yap').click();pg.wait_for_timeout(800)
    chk('3 çıkışta telefondaki Google seçimi temizlendi',pg.evaluate('window.__gso')==1 and pg.locator('#ab1').count()==1)
    chk('3 sayfa hatası yok',not errs,errs);b.close()
    raise SystemExit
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
    # 5) eski uygulama
    b,pg,errs=run(p,'eski-uyg',seed={'st':{'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{}},'ses':ses(eu)},native='old')
    chk('5 eski uygulamada güncelle düğmesi',pg.locator('#gup').count()==1 and pg.locator('#gok').count()==0)
    pg.click('#gup');pg.wait_for_timeout(300)
    chk('5 güncelleme açıldı',pg.evaluate('window.__pu')==1)
    pg.click('#glo');pg.wait_for_timeout(1000)
    chk('5 çıkış yapılabiliyor',pg.locator('#gacv').count()==0 and pg.locator('#ab1').count()==1)
    chk('5 sayfa hatası yok',not errs,errs);b.close()
    # 6) misafir
    mu=u_email('m1','m-6b61727461@misafir.fetiharenasi.app','karta');mu['user_metadata']['guest']=True
    b,pg,errs=run(p,'misafir',seed={'st':{'users':{'m1':mu},'profiles':{'m1':{'nick':'karta'}},'looks':{}},'ses':ses(mu)},native='new')
    chk('6 misafire zorunlu ekran yok',pg.locator('#gacv').count()==0)
    pg.wait_for_timeout(2500)
    chk('6 menüde öneri kartı çıktı',pg.locator('#gask').count()==1)
    pg.screenshot(path=D+'/6-oneri.png')
    pg.click('#gask .gax');pg.wait_for_timeout(500)
    chk('6 öneri kapatılabiliyor',pg.locator('#gask').count()==0)
    pg.evaluate('showMenu()');pg.wait_for_timeout(3500)
    chk('6 öneri hemen yeniden çıkmıyor',pg.locator('#gask').count()==0)
    pg.evaluate('OLH.profile()');pg.wait_for_timeout(600);pg.click('#pfg');pg.wait_for_timeout(600)
    t=txt(pg,'#menu')
    chk('6 hesapta Google bağla ve şifre değiştir var','Google Hesabına Bağla' in t and 'Şifre Değiştir' in t)
    pg.locator('button.mi',has_text='Çıkış Yap').click();pg.wait_for_timeout(500)
    chk('6 misafir çıkış uyarısı',pg.locator('.cfm #gwb').count()==1)
    pg.screenshot(path=D+'/6-cikis.png')
    pg.evaluate("window.__gtk=%s"%json.dumps(tok('sub-m1','misafir@gmail.com')))
    pg.click('.cfm #gwb');pg.wait_for_timeout(2500)
    fk=pg.evaluate('window.__fk')
    chk('6 misafir Google\'a bağlandı',('google' in fk['users']['m1']['app_metadata']['providers']) and str(fk['looks'].get('m1',{}).get('photo','')).startswith('data:image/jpeg'))
    t=txt(pg,'#menu')
    chk('6 bağlanan misafir adını değiştirebilir, şifre seçeneği yok','Şifre Değiştir' not in t and 'Google Hesabına Bağla' not in t,t[:200])
    chk('6 sayfa hatası yok',not errs,errs);b.close()
    # 7) web: bağlama yönlendirmesinden çakışma hatasıyla dönüş, oturum korunur
    b,pg,errs=run(p,'web-donus',seed={'st':{'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{}},'ses':ses(eu)},hash_='#error=server_error&error_code=identity_already_exists&error_description=Identity+is+already+linked+to+another+user')
    chk('7 dönüş hatası bağlama ekranında gösterildi','başka bir oyun hesabına bağlı' in txt(pg,'#gerr'),txt(pg,'#gerr'))
    chk('7 adres temizlendi, oturum duruyor','error' not in pg.evaluate('location.href') and pg.evaluate("JSON.parse(localStorage.getItem('__fks')||'null')") is not None)
    pg.click('#gok');pg.wait_for_timeout(500)
    l=pg.evaluate('window.__link')
    chk('7 web bağlama linkIdentity ile',l and l['provider']=='google' and l['options']['queryParams']['prompt']=='select_account',l)
    chk('7 sayfa hatası yok',not errs,errs);b.close()
    # 8) küçük ekran ve dikey ekranda zorunlu ekranlar
    for (w,h) in [(568,320),(390,844)]:
        b,pg,errs=run(p,'kucuk',seed={'st':{'users':{'e1':eu},'profiles':{'e1':{'nick':'Eskici'}},'looks':{}},'ses':ses(eu)},native='new',w=w,h=h)
        r=pg.evaluate("(()=>{const c=document.querySelector('#gacv .cfb').getBoundingClientRect(),b=document.querySelector('#gok').getBoundingClientRect(),o=document.querySelector('#glo').getBoundingClientRect();return [c.top>=0&&c.bottom<=innerHeight&&c.left>=0&&c.right<=innerWidth,b.height>=44,o.height>=44]})()")
        chk('8 %dx%d bağlama ekranı sığıyor, düğmeler 44px'%(w,h),all(r),r)
        pg.screenshot(path=D+'/8-%dx%d.png'%(w,h));b.close()
SRV.terminate()
print('SONUÇ:',len(OK),'tamam,',len(BAD),'hata')
