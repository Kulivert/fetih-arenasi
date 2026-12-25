# SQL doğrudan: yalıtım, bozuk değer, süresi dolan bilet ile aynı anda açılan hesap, bitmemiş işlem
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
import uuid
psql('postgres','drop database if exists g4_sql with (force)','create database g4_sql template gt0');psql('g4_sql',dosya=SQL)
AG='[[600,10],[86400,30]]';GN='[[600,100],[86400,2000]]';K='a'*32
def bag(iso=None):
    c=psycopg2.connect(dbname='g4_sql',**A)
    if iso:c.set_isolation_level(iso)
    return c
def cag(q,a=(),iso=None,rol='service_role',c=None,bitir=1):
    c=c or bag(iso)
    try:
        k=c.cursor();k.execute('set role '+rol) if rol else None;k.execute(q,a);r=k.fetchone()[0] if k.description else k.rowcount
        if bitir:c.commit()
        return r
    except psycopg2.Error as e:c.rollback();return 'HATA '+str(e).split('\n')[0][:70]
    finally:
        if bitir:c.close()
izin=lambda k=K,ag=AG,gn=GN,ad='Ornek',**z:cag('select public.misafir_izin(%s,%s,%s,%s)',(k,ag,gn,ad),**z);bitir=lambda b:cag('select public.misafir_bitir(%s)',(b,))
def hesap(b,c=None,**z):return cag("insert into auth.users(id,email,raw_user_meta_data,raw_app_meta_data,created_at) values(%s,%s,'{\"nick\":\"N\"}','{}',now())",(b,'m-'+uuid.uuid4().hex+'@misafir.fetiharenasi.app'),rol=None,c=c,**z)
su=lambda q,a=():cag(q,a,rol=None);temiz=lambda:su('delete from public.guest_signup_log');say=lambda L:sum(1 for x in L if isinstance(x,dict) and 'bilet' in x)
dur=lambda b:cag('select durum from public.guest_signup_log where bilet=%s',(b,),rol=None)
with T(40) as t:
    m=[]
    for _ in range(8):temiz();m.append(say(t.map(lambda _:izin(),range(200))))
    bak('Q1 aynı ağ, 200 çağrı, 40 bağlantı, 8 tur',max(m)==min(m)==10,str(m))
    temiz();n=say(t.map(lambda i:izin('%032x'%i),range(400)));bak('Q2 400 farklı ağ',n==100,n)
    temiz();L=list(t.map(lambda _:izin(iso=2),range(80)));bak('Q3 "repeatable read" düzeyinde yer verilmiyor',say(L)==0,L[0])
    for a,b in(('[[600]]','[[600]]'),(None,None),('[[600,null]]','[[600,null]]'),('[[8640000,10]]',GN)):temiz();L=list(t.map(lambda _:izin(ag=a,gn=b),range(80)));bak('Q4 bozuk sınır %s'%a,say(L)==0,L[0])
    temiz();B=izin()['bilet'];L=list(t.map(lambda _:hesap(B),range(80)));bak('Q5 aynı biletle 80 eşzamanlı hesap',L.count(1)==1,'→ %d hesap, %s'%(L.count(1),dur(B)))
    # bitir ile hesap yarışı
    temiz();s=[];
    for i in range(80):
        B=izin('%032x'%i)['bilet'];f=t.submit(hesap,B);h=t.submit(bitir,B);s.append((f.result()==1,h.result()))
    bak('Q6 hesap ile iptal aynı anda, 80 yarış',all((a and b=='acildi') or (not a and b=='iptal') for a,b in s),'→ %s'%{x:s.count(x) for x in set(s)})
temiz();B=izin()['bilet'];su("update public.guest_signup_log set at=clock_timestamp()-interval '31 seconds'");bak('Q7 süresi geçmiş biletle hesap',str(hesap(B)).startswith('HATA'),hesap(B))
for son in('commit','rollback'):
    # bilet 29,5 sn'lik: hesap işlemi başlıyor (geçerli), bitmeden bilet süresi doluyor ve başka istek sayım yapıyor
    temiz();B=izin(ag='[[600,1]]')['bilet'];su("update public.guest_signup_log set at=clock_timestamp()-interval '29.5 seconds'");c=bag();r=hesap(B,c=c,bitir=0);time.sleep(1)
    with T(2) as t:
        f=t.submit(izin,ag='[[600,1]]');time.sleep(1);bek=not f.done();getattr(c,son)();z=f.result()
    c.close();bak('Q8 hesap yazılırken bilet süresi doluyor, işlem %s'%son,r==1 and bek and (('dolu' in z)==(son=='commit')),'→ sayım işlemi bekledi: %s, sonuç %s'%(bek,'dolu' if 'dolu' in z else 'yer verdi'))
temiz();B=izin()['bilet'];c=bag();hesap(B,c=c,bitir=0)
r=bitir(B);c.commit();bak('Q9 hesap işlemi takılı kalmışken iptal',str(r).startswith('HATA') and dur(B)=='acildi','→ %s; sonra bilet: %s'%(r,dur(B)));c.close()
bak('Q10 geri alma dosyasıyla uyum',hesap(str(uuid.uuid4()))==1);bak('Q11 iptal edilen bilet',bitir(izin('b'*32)['bilet'])=='iptal');bak('Q12 olmayan bilet',bitir(str(uuid.uuid4()))=='yok')
for r in('anon','authenticated'):
    for q in("select public.misafir_izin('a','[]','[]','Ornek')","select public.misafir_bitir('11111111-1111-4111-8111-111111111111')","select count(*) from public.guest_signup_log"):x=cag(q,rol=r);bak('Q13 %s çağıramaz'%r,'permission denied' in str(x),x)
print(psql('g4_sql',dosya=SQL),'(ikinci çalıştırma)')
psql('postgres','drop database if exists g4_sql with (force)');print('SONUÇ sql: %d tamam, %d hata'%tuple(SY))
