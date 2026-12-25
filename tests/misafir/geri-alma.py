# Geri alma: python3 geri-alma.py
# SQL'ler auth.users'ın sahibi olmayan, süper yetkisi bulunmayan bir rolle çalıştırılır
from google import *
BU=KOK+'supabase/sql/'
R_='yd_deneme'
def dos(f):
    r=subprocess.run(['psql','-h',A['host'],'-p',str(A['port']),'-U','postgres','-X','-qAt','-v','ON_ERROR_STOP=1','-d',o.db,'-c','set role '+R_,'-f',SQL if f=='misafir-sayac.sql' else BU+f],capture_output=True,text=True);return r.returncode,r.stdout.strip(),r.stderr.strip().split('\n')[0][-110:]
class Ad:pass
def rol(vt):
    x=Ad();x.db=vt
    if not psql('postgres',"select 1 from pg_roles where rolname='%s'"%R_):psql('postgres','create role %s nosuperuser bypassrls'%R_,'grant service_role to '+R_)
    psql(x.db,'grant create,usage on schema public to '+R_,'grant usage on schema auth to '+R_,'grant select,insert,update,delete,trigger,references on auth.users to '+R_,'alter table public.guest_signup_log owner to '+R_)
    globals()['o']=x;print('sayac, 1. çalıştırma',dos('misafir-sayac.sql'));psql(x.db,'alter table public.guest_signup_log owner to '+R_)
g=Google()
import ortak as gm
_p=gm.psql;ilk=[1]
def ps(db,*a,dosya=None):
    if dosya:
        if ilk:ilk.clear();rol(db)
        r=dos(os.path.basename(dosya));assert not r[0],r;return r[1]
    return _p(db,*a)
gm.psql=ps
o=None if 'o' not in globals() else o
try:
    x=O('ga',N=2,genv2=g.env,ek=[BU+'misafir-kapi.sql']);o=x;u=U(x,g);NY=open(x.D+'index.ts').read();ES=open(KOK+'supabase/functions/misafir-kayit/geri-alma-index.ts').read()
    def fn(t):open(x.D+'index.ts','w').write(t);x.ac()
    def esk(n=40):
        a=x.hes()
        def f(i):x.N+=1;O.N+=1;return x.ham('POST',json.dumps({'nick':'E%06d'%random.randrange(10**6),'password':'parola-123'}),{'content-type':'application/json','x-forwarded-for':'203.0.113.%d'%(i+1)})[0]
        with T(8) as t:r=list(t.map(f,range(n)))
        return x.hes()-a,{k:r.count(k) for k in set(r)}
    def yeni():a=x.hes();x.dalga(lambda i:x.ist());return x.hes()-a,x.ozet()
    def goog(n):
        with T(20) as t:return [r[0] for r in t.map(lambda i:u.gjet('g%s%d'%(n,i)),range(20))].count(200)
    print('sahip:',x.q("select tableowner from pg_tables where schemaname='auth' and tablename='users'"),x.q("select rolsuper from pg_roles where rolname=%s",(R_,)))
    r=dos('misafir-sayac.sql');bak('Y sayaç SQL ikinci kez, sahibi olmayan rolle',r[:2]==(0,'t|t|f|t'),r);r=dos('misafir-kapi.sql');bak('Y kapı SQL ikinci kez, sahibi olmayan rolle',r[:2]==(0,'t'),r)
    r=subprocess.run(['psql','-h',A['host'],'-p',str(A['port']),'-U','postgres','-X','-qAt','-d',x.db,'-c','set role '+R_,'-c','drop trigger misafir_bilet on auth.users'],capture_output=True,text=True).stderr.strip();print('BİLGİ  bu rolle doğrudan silme:',r)
    r=yeni();bak('Y yeni fonksiyon + sayaç + kapı',r[0]==10,r);x.temiz()
    r=dos('geri-alma-sayac.sql');bak('Y sayaç geri alması kapı açıkken reddediliyor',r[0]!=0 and 'Önce' in r[2],r[2]);r=yeni();bak('Y reddedilen dosya hiçbir şeyi değiştirmedi',r[0]==10,r);x.temiz()
    fn(ES);r=esk();bak('Y eski fonksiyon, kapı hâlâ açık (yanlış sıra): kayıt kapalı',r[0]==0,r);bak('Y   o sırada Google',goog('a')==20)
    r=dos('geri-alma-kapi.sql');bak('Y kapı geri alması, silme yetkisi yok',r[:2]==(0,'t|f'),r);r=esk();bak('Y eski fonksiyon + sayaç SQL kurulu',r[0]==40,r);bak('Y   o sırada Google',goog('b')==20)
    x.temiz();r=[x.ham('POST',json.dumps({'nick':'F%05d'%i,'password':'parola-123'}),{'content-type':'application/json','x-forwarded-for':'203.0.113.200'})[0] for i in range(12)];bak('Y eski fonksiyonun kendi sınırı',r==[200]*10+[429]*2,r);x.temiz()
    r=dos('geri-alma-sayac.sql');bak('Y sayaç geri alması, silme yetkisi yok',r[:2]==(0,'t|t'),r);r=esk();bak('Y eski fonksiyon + her şey geri alınmış',r[0]==40,r);x.temiz()
    fn(NY);x.IZ.clear();r=yeni();bak('Y yeni fonksiyon açık unutulursa kayıt kapalı kalıyor',r[0]==0,r);bak('Y   o sırada Google',goog('c')==20)
    r=dos('misafir-kapi.sql');bak('Y kapı, sayaç yokken kurulmuyor',r[0]!=0,r[2])
    r=(dos('misafir-sayac.sql'),dos('misafir-kapi.sql'));bak('Y yeniden kurulum',r[0][:2]==(0,'t|t|f|t') and r[1][:2]==(0,'t'),r);r=yeni();a=x.q('select count(*) from auth.users')[0][0];z=u.c('POST','/signup',{'email':mep('Kapi9'),'password':'parola-123','data':{'nick':'Kapi9'}})[0];bak('Y yeniden kurulunca sınır ve kapı çalışıyor',r[0]==10 and z==500 and x.q('select count(*) from auth.users')[0][0]==a,r)
    # tablonun sahibi olan rolle: tetikleyiciler gerçekten siliniyor
    r=(_p(x.db,dosya=BU+'geri-alma-kapi.sql'),_p(x.db,dosya=BU+'geri-alma-sayac.sql'));bak('Y silme yetkisi varsa',r==('t|t','t|t') and x.q("select count(*) from pg_trigger where tgrelid='auth.users'::regclass and tgname like 'misafir%%'")[0][0]==0,r)
finally:
    if o:o.kapat()
    print('SONUÇ Y: %d tamam, %d hata'%tuple(SY))
