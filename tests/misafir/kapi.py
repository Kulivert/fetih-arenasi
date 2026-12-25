# Yeni hesap kapısı: python3 kapi.py A|B|T|S29|S31|S40
from google import *
BU=KOK+'supabase/sql/'
B=sys.argv[1];g=Google();o=None
kur=lambda ad,**k:O(ad,N=2,genv2=dict(g.env,**k.pop('gv',{})),ek=[BU+'misafir-kapi.sql'] if k.pop('kapi',0) else [],**k)
def say():return o.q('select count(*) from auth.users')[0][0],o.q('select count(*) from public.profiles')[0][0]
def yol(u,i,tur):
    e='k%d_%d@posta.example'%(i,random.randrange(10**9));m=mep('Kap%d%d'%(i,random.randrange(9999)))
    return {'misafir e-postası':lambda:u.c('POST','/signup',{'email':m,'password':'parola-123','data':{'nick':'Kapilan%d'%i}}),
     'normal e-posta':lambda:u.c('POST','/signup',{'email':e,'password':'parola-123','data':{'nick':'Normal%d'%i}}),
     'sahte sağlayıcı bilgisi':lambda:u.c('POST','/signup',{'email':m if i%2 else e,'password':'parola-123','provider':'google','app_metadata':{'provider':'google'},'data':{'nick':'Sahte%d'%i,'provider':'google','providers':['google'],'app_metadata':{'provider':'google'}}}),
     'tek kullanımlık kod':lambda:u.c('POST','/otp',{'email':m if i%2 else e,'create_user':True,'data':{'nick':'Kod%d'%i}}),
     'sihirli bağlantı':lambda:u.c('POST','/magiclink',{'email':m if i%2 else e}),
     'anonim':lambda:u.c('POST','/signup',{'data':{'nick':'Anon%d'%i}}),
     'telefon':lambda:u.c('POST','/signup',{'phone':'9055500%05d'%i,'password':'parola-123'})}[tur]()
try:
    if B=='A':
        for ad,gv in(('onay açık',{}),('onay kapalı',{'GOTRUE_MAILER_AUTOCONFIRM':'true'})):
            o=kur('a'+ad[-3:-2]+str(len(gv)),gv=gv);u=U(o,g)
            r=yol(u,1,'misafir e-postası');q=yol(u,2,'normal e-posta');L=o.q("select p.nick,u.email_confirmed_at is not null,split_part(u.email,'@',2) from public.profiles p join auth.users u using(id) order by 1")
            print('KAPI YOK, e-posta %s: yanıtlar %s %s, profiller %s, "Kapilan1" adı boş mu: %s, bilet kaydı: %d'%(ad,r[0],q[0],L,o.q("select public.nick_free('Kapilan1')")[0][0],o.yer()),flush=True)
            r=o.ist(nick='Kapilan1');print('   aynı adı misafir girişinden isteyen oyuncu: %s'%r);o.kapat()
        o=None
    if B=='B':
        for ad,gv in(('onay açık',{}),('onay kapalı',{'GOTRUE_MAILER_AUTOCONFIRM':'true'})):
            o=kur('b'+str(len(gv)),gv=dict(gv,GOTRUE_EXTERNAL_ANONYMOUS_USERS_ENABLED='true',GOTRUE_EXTERNAL_PHONE_ENABLED='true',GOTRUE_SMS_AUTOCONFIRM='true'),kapi=0);u=U(o,g)
            if gv:  # kapıdan önce açılmış hesaplar
                u.c('POST','/signup',{'email':'eski@posta.example','password':'parola-123','data':{'nick':'EskiHesap'}})
                [o.ist(nick=x,ip='198.51.100.%d'%i) for i,x in enumerate(('EskiMisafir','EskiMis2'),1)];u.gjet('eskigoogle')
            print(psql(o.db,dosya=BU+'misafir-kapi.sql'),psql(o.db,dosya=BU+'misafir-kapi.sql'),'(kapı, iki kez)')
            for tur in('misafir e-postası','normal e-posta','sahte sağlayıcı bilgisi','tek kullanımlık kod','sihirli bağlantı','anonim','telefon'):
                a=say()
                with T(80) as t:R=[x[0] for x in t.map(lambda i:yol(u,i,tur),range(80))]
                bak('B %s | %s, 80 istek'%(ad,tur),say()==a and 200 not in R,'→ %d yeni hesap, %d yeni profil, %s'%(say()[0]-a[0],say()[1]-a[1],{k:R.count(k) for k in set(R)}))
            a=say();o.IZ.clear();o.dalga(lambda i:o.ist('198.51.100.77'));bak('B %s | misafir-kayit, 80 istek, aynı adres'%ad,say()[0]-a[0]==10 and say()[1]-a[1]==10,'→ %d hesap | %s'%(say()[0]-a[0],o.ozet()))
            for yn,f in(('uygulama içi (id_token)',u.gjet),('yönlendirmeli',u.gyon)):
                a=say()
                with T(40) as t:R=[x[0] for x in t.map(lambda i:f('yeni%s%d'%(yn[0],i)),range(40))]
                bn=o.q("select count(*) from public.profiles p join auth.users u using(id) where u.email like %s and p.nick is null",('yeni'+yn[0]+'%',))[0][0]
                bak('B %s | Google ile 40 yeni hesap, %s'%(ad,yn),R.count(200)==40 and say()[0]-a[0]==40 and bn==40,'→ %d hesap, adı boş (ad seçme ekranı çıkar) %d'%(say()[0]-a[0],bn))
        # var olan hesaplar
            if gv:
                n=say();r=u.gir('eski@posta.example');bak('B kapıdan önceki e-posta hesabı giriyor',r[0]==200);t=r[1]['access_token']
                bak('B oturum yenileme',u.c('POST','/token?grant_type=refresh_token',{'refresh_token':r[1]['refresh_token']})[0]==200)
                bak('B veri ve şifre güncelleme',u.c('PUT','/user',{'data':{'fa':{'x':1}}},t)[0]==200 and u.c('PUT','/user',{'password':'yeni-parola-1'},t)[0]==200 and u.gir('eski@posta.example','yeni-parola-1')[0]==200)
                bak('B şifre sıfırlama isteği',u.c('POST','/recover',{'email':'eski@posta.example'})[0]==200)
                a=o.q("select id from auth.users where email like 'eskigoogle%%'")[0][0];r=u.gjet('eskigoogle');bak('B var olan Google hesabı giriyor',r[0]==200 and uid(r[1]['access_token'])==a);r=u.gyon('eskigoogle');bak('B aynı hesap yönlendirmeli giriyor',r[0]==200 and uid(r[1]['access_token'])==a)
                for nk,kim,f in(('EskiMisafir','bagA',u.gjet),('EskiMis2','bagB',u.gyon)):
                    r=u.gir(mep(nk));t=r[1]['access_token'];z=f(kim,t);y=u.gjet(kim);bak('B misafir Google\'a bağlanıyor (%s)'%('id_token' if kim=='bagA' else 'yönlendirmeli'),r[0]==200 and z[0]==200 and y[0]==200 and uid(y[1]['access_token'])==uid(t),'→ sonra Google ile girince aynı hesap; adı: %s'%o.q('select nick from public.profiles where id=%s',(uid(t),))[0][0])
                r=u.gir(mep('EskiMis2'));z=u.gjet('bagA',r[1]['access_token']);bak('B başka hesaba bağlı Google bağlanamıyor (eskisi gibi)',z[0]!=200,'%s %s'%(z[0],z[1].get('error_code')))
                bak('B bütün bu işlemlerde yeni hesap açılmadı',say()==n)
            o.kapat()
        o=None
    if B=='T':
        o=kur('t',kapi=1);u=U(o,g);sn=[0]
        gb=o.q("select pg_get_functiondef('public.misafir_bilet'::regproc)")[0][0];gk=o.q("select pg_get_functiondef('public.hesap_kapisi'::regproc)")[0][0];boz="create or replace function public.%s() returns trigger language plpgsql security definer as $$ begin raise exception 'arıza'; end $$"
        L=None
        def kilit(v):
            global L
            if v:L=psycopg2.connect(dbname=o.db,**A);L.cursor().execute('lock table public.guest_signup_log in access exclusive mode')
            else:L.rollback();L.close()
        for ad,ac,kp in(('sağlam',lambda:0,lambda:0),('bilet tablosu yok',lambda:o.q('alter table public.guest_signup_log rename to q2'),lambda:o.q('alter table public.q2 rename to guest_signup_log')),('bilet tablosu kilitli',lambda:kilit(1),lambda:kilit(0)),('bilet tetikleyicisi hata veriyor',lambda:o.q(boz%'misafir_bilet'),lambda:o.q(gb)),('kapı tetikleyicisi hata veriyor',lambda:o.q(boz%'hesap_kapisi'),lambda:o.q(gk)),('ikisi de hata veriyor',lambda:(o.q(boz%'misafir_bilet'),o.q(boz%'hesap_kapisi')),lambda:(o.q(gb),o.q(gk))),('misafir_izin yok',lambda:o.q('alter function public.misafir_izin(text,jsonb,jsonb,text) rename to q1'),lambda:o.q('alter function public.q1(text,jsonb,jsonb,text) rename to misafir_izin'))):
            ac();sn[0]+=1;a=o.q("select count(*) from auth.users where raw_app_meta_data->>'provider'='google'")[0][0];h=o.hes();o.IZ.clear();R=[]
            mt=threading.Thread(target=o.dalga,args=(lambda i:o.ist('198.51.100.%d'%(i+1)),));mt.start();t0=time.time()
            with T(40) as t:R=[x[0] for x in t.map(lambda i:(u.gjet if i%2 else u.gyon)('ar%d_%d'%(sn[0],i)),range(40))]
            t1=time.time()-t0;mt.join();b=o.q("select count(*) from auth.users where raw_app_meta_data->>'provider'='google'")[0][0]-a;m=o.hes()-h;kp();o.temiz()
            bak('T %s'%ad,b==40 and R.count(200)==40 and (m==80 if ad=='sağlam' else m==0),'→ Google %d/40 (en uzun toplam %.1f sn), misafir %d/80 | %s'%(b,t1,m,o.ozet()))
    if B[0]=='S':
        d=int(B[1:]);o=kur('s%d'%d,kapi=1);o.AU=('once',d);o.RPC=lambda f:'kop0' if f=='misafir_bitir' else None;t0=time.time();R=o.dalga(lambda i:o.ist());z=o.ozet();s0=o.dur();y=o.q('select extract(epoch from clock_timestamp()-min(at)) from public.guest_signup_log')[0][0];o.AU=None;o.RPC=None
        print('BİLGİ  S%d ilk yanıtlar %.1f sn sonra: %s; biletler %s (iptal isteği veritabanına hiç ulaşmadı)'%(d,time.time()-t0,z,s0),flush=True)
        time.sleep(max(0,t0+30.6-time.time()));o.dalga(lambda i:o.ist());z=o.ozet();ara=o.dur();time.sleep(max(0,t0+max(d,31)+2.5-time.time()));h=o.hes();gec=o.q("select count(*) from auth.users where created_at>to_timestamp(%s)",(t0+d-.3,))[0][0]
        log=open(o.D+'auth.log').read().count('Misafir bileti');bak('S Auth isteği %d. saniyede işliyor'%d,h==10 and o.pencere(600)<=10,'→ geç isteklerden açılan %d, 30,6. sn gelen yeni 80 istekten %s, toplam %d hesap, biletler %s, Auth günlüğünde ret %d'%(h-z.count('x') if 0 else (10 if d<30 else gec),z,h,o.dur(),log))
        print('       kendiliğinden düşen biletle açılmış hesap:',o.q("select count(*) from auth.users u join public.guest_signup_log g on g.bilet=u.id where g.durum<>'acildi'")[0][0])
finally:
    if o:o.kapat()
    print('SONUÇ %s: %d tamam, %d hata'%(B,*SY))
