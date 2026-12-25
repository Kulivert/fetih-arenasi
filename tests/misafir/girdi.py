# Girdi, adres ve ad kuralları: python3 girdi.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
o=O('i',N=2)
try:
    print('veritabanı dil ayarı:',o.q("select datcollate,datctype from pg_database where datname=current_database()"))
    A5=['IRMAK','ırmak','irmak','İRMAK','Irmak']
    print('I/İ: satır alınmışken sütun istenirse');print('          '+''.join('%-9s'%x for x in A5))
    for a in A5:
        L=[]
        for b in A5:
            o.q('delete from auth.users');o.temiz();o.ist(nick=a);r=o.ist(nick=b);n=o.q("select count(*) from public.profiles where nick=%s",(b,))[0][0];L.append('alınmış' if r==409 else 'açılır' if r==200 and n>=1 else '%s ad değişti'%r)
        print('%-9s '%a+''.join('%-9s'%x for x in L))
    o.q('delete from auth.users');o.temiz();o.IZ.clear()
    o.dalga(lambda i:o.ist('198.51.100.%d'%(i+1),['IRMAK','irmak'][i%2]));print('IRMAK ve irmak aynı anda, 80 istek:',o.ozet(),o.q("select nick from public.profiles"),o.dur())
    def t(ad,f,bek,n=80):
        o.temiz();h=o.hes();o.IZ.clear();o.dalga(f,n);bak('I '+ad,o.hes()-h==bek,'→ %d istek, %d hesap | %s'%(n,o.hes()-h,o.ozet()))
    t('aynı IPv4',lambda i:o.ist('203.0.113.9'),10);t('aynı IPv6 /64, 80 adres',lambda i:o.ist('2001:db8:1:2::%x'%(i+1)),10)
    Y=['2001:db8:1:3::9','2001:DB8:1:3::9','2001:db8:1:3:0:0:0:9','2001:0db8:0001:0003:0000:0000:0000:0009'];t('aynı IPv6, 4 yazılış',lambda i:o.ist(Y[i%4]),10);t('80 farklı /64',lambda i:o.ist('2001:db8:%x::1'%(i+50)),80);t('80 farklı IPv4',lambda i:o.ist('198.51.100.%d'%(i+1)),80)
    t('IP başlığı yok',lambda i:o.ist(None),10)
    def xf(i):
        O.N+=1;r=o.ham('POST',json.dumps({'nick':'X%06d'%(O.N+i*1000),'password':'parola-123'}),{'content-type':'application/json','x-forwarded-for':'1.2.3.%d'%i,'x-real-ip':'1.2.4.%d'%i});o.IZ.append(str(r[0]));return r[0]
    t('sahte x-forwarded-for, cf yok',xf,10)
    o.temiz();h=o.hes();H={'content-type':'application/json','cf-connecting-ip':'198.51.109.1'}
    for ad,b,k in(('bozuk JSON','{',400),('boş gövde','',400),('null','null',400),('boş nesne','{}',400),('ad HTML','{"nick":"<b>x</b>","password":"123456"}',400),('3 KB','{"x":"'+'a'*3000+'"}',413),('5 MB','{"x":"'+'a'*5000000+'"}',413)):
        try:r=o.ham('POST',b,H)[0]
        except (BrokenPipeError,ConnectionResetError):r='bağlantı kesildi'
        bak('I '+ad,r==k,r)
    r=o.ham('POST',json.dumps({'nick':'Fazlalık','password':'123456','id':'11111111-1111-4111-8111-111111111111','role':'service_role','email':'x@y.z'}),H);bak('I fazladan alanlar (id, role, email) yok sayılıyor',r[0]==200 and o.q("select count(*) from auth.users where role='authenticated' and id<>'11111111-1111-4111-8111-111111111111' and email like 'm-%%'")[0][0]==o.hes())
    bak('I sayaçta düz IP yok',o.q("select count(*) from public.guest_signup_log where ip !~ '^[0-9a-f]{32}$'")[0][0]==0)
finally:o.kapat();print('SONUÇ I: %d tamam, %d hata'%tuple(SY))
