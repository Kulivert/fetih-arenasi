# Sınır ve arıza senaryoları: python3 sinir.py W1|W2|W3|W4|F|V|R|N|G|S|E|X|T|C|P1|P2|P3|H|L29|L31|L40 [tohum]
# P1 ve P2 önceki sürümde de koşar (karşılaştırma): python3 sinir.py P2 onceki
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
B=sys.argv[1];ESKI=sys.argv[2:]==['onceki'];random.seed(int(sys.argv[2]) if len(sys.argv)>2 and not ESKI else 3)
def onceki(f):p=M+'onceki-%d-%s'%(os.getpid(),os.path.basename(f));open(p,'w').write(subprocess.run(['git','show','b75b4c0:'+f],cwd=KOK,capture_output=True,text=True,check=True).stdout);return p
KW=dict(index=onceki('supabase/functions/misafir-kayit/index.ts'),sql=onceki('supabase/sql/misafir-sayac.sql')) if ESKI else {}
KISA=[('const DK10 = 600, GUN = 86400;','const DK10 = 12, GUN = 86400;')]
AY=lambda i:o.ist();FR=lambda i:o.ist('198.51.%d.%d'%(100+i//200,i%200+1))
o=None
def dalgalar(f,sayi,ara,n=80):
    # üst üste binen dalgalar: her "ara" saniyede n eşzamanlı istek
    H=[]
    for i in range(sayi):
        t=threading.Thread(target=o.dalga,args=(f,n));t.start();H.append(t);time.sleep(ara)
    [t.join() for t in H]
try:
    if B in('W1','W2','W3','W4'):
        o=O(B,N=2,degis=KISA)
        S_={'W1':[('gecikme yok',None),('hesap servisi 5 sn geç',('once',5))],'W2':[('hesap servisi 10 sn geç (vazgeçme anı)',('once',10))],'W3':[('hesap servisi 9,9 sn geç',('once',9.9)),],'W4':[('yanıt 5 sn geç, hesap hemen açılıyor',('sonra',5)),('gecikme rastgele 0-10 sn',lambda:('once',random.uniform(0,10)))]}[B]
        for ad,m in S_:
            o.temiz();o.q('delete from auth.users');o.AU=m;dalgalar(AY,7,3);time.sleep(1);h=o.hes();w=o.pencere(12);w2=o.pencere(12,'at')
            bak('W 12 sn pencerede en çok 10 hesap | %s, 7 dalga × 80 istek, aynı adres'%ad,w<=10 and h>=8*(m is None),'→ toplam %d hesap, bir pencerede en çok %d (sayaca göre %s) | %s'%(h,w,w2,o.ozet()))
            bak('W günlük 30 sınırı',h<=30,'%d'%h)
    if B=='F':
        # ilk dalga gecikmeli, pencere dolunca gecikmesiz istekler (10 dk yerine 6 sn)
        o=O('f',N=2,degis=[('const DK10 = 600, GUN = 86400;','const DK10 = 6, GUN = 86400;')])
        for d in(0,5,9):
            for ad,f,en in(('aynı adres',AY,10),('farklı adresler, genel sınır',lambda i:o.ist('8.%d.%d.%d'%(i%200+1,i//200,random.randint(1,250))),100)):
                n=80 if en==10 else 160
                o.temiz();o.q('delete from auth.users');o.AU=('once',d) if d else None;t0=time.time();H=[threading.Thread(target=o.dalga,args=(f,n))];H[0].start();time.sleep(max(0,6.2-(time.time()-t0)));o.AU=None
                for _ in range(5):h=threading.Thread(target=o.dalga,args=(f,n));h.start();H.append(h);time.sleep(.9)
                [h.join() for h in H];w=o.pencere(6);bak('F ilk dalga %d sn gecikmeli, sonrakiler gecikmesiz | %s'%(d,ad),w<=en,'→ 6 sn içinde en çok %d (sınır %d), toplam %d | %s'%(w,en,o.hes(),o.ozet()))
    if B=='V':
        o=O('v',N=2,degis=[('const DK10 = 600, GUN = 86400;','const DK10 = 5, GUN = 16;'),('v4: [[DK10, 10], [GUN, 30]]','v4: [[DK10, 10], [GUN, 15]]'),('GENEL = [[DK10, 100], [GUN, 2000]]','GENEL = [[DK10, 60], [GUN, 90]]')])
        for ad,f,a,b in(('aynı adres',AY,10,15),('farklı adresler, genel sınır',FR,60,90)):
            o.temiz();o.q('delete from auth.users');o.AU=lambda:('once',random.choice([0,2,4]));dalgalar(f,9,2.5,100);time.sleep(.5);w,d=o.pencere(5),o.pencere(16)
            bak('V kısa ve günlük pencere birlikte (5 sn %d, 16 sn %d) | %s'%(a,b,ad),w<=a and d<=b,'→ toplam %d, kısa %d, uzun %d | %s'%(o.hes(),w,d,o.ozet()))
    if B=='R':
        o=O('r',N=2)
        for ad,m in(('hesap açılıp bağlantı kopuyor',('kop',0)),('istek servise varmadan kopuyor',('kop0',0)),('hesap açılıp 500 dönüyor',('500',0)),('servis susuyor, istek hiç işlenmiyor',('sus',11)),('istek 12 sn sonra işleniyor (biz vazgeçtikten sonra)',('once',12)),('hesap açılıyor, yanıt 12 sn sonra',('sonra',12))):
            o.temiz();o.q('delete from auth.users');o.IST=0;o.AU=m;R=o.dalga(AY);time.sleep(4 if m[1]>=11 else .5);h=o.hes();i=o.IST;z=o.ozet();d=o.dur()
            o.AU=None;o.dalga(AY);h2=o.hes();bak('R '+ad,h<=10 and h2==10 and (h==R.count(200) or m==('sonra',12)),'→ %d hesap (%d oyuncuya "oldu" yanıtı), servise %d istek, %s | %s || servis düzelince 80 istek daha: toplam %d hesap | %s'%(h,R.count(200),i,d,z,h2,o.ozet()))
    if B=='N':
        o=O('n',N=2)
        for i in range(4):
            o.temiz();a=o.hes();o.dalga(lambda j:o.ist('198.51.100.%d'%(j+1),'Tek%d'%i));d=o.dur();s=d.get('acildi',0)+d.get('bekliyor',0)
            bak('N aynı ad, 80 farklı adres (%d)'%(i+1),o.hes()-a==1 and s==1,'→ %d hesap, sınırdan harcanan yer %d | %s'%(o.hes()-a,s,o.ozet()))
        o.temiz();a=o.hes();o.AU=lambda:random.choice([('kop',0),('500',0),None,('once',1)]);o.dalga(lambda j:o.ist('198.51.100.%d'%(j+1),'KopanAd'));s=o.dur().get('acildi',0);bak('N aynı ad + kopan yanıtlar',o.hes()-a==1 and s==1,'→ %d hesap, harcanan yer %d, giriş %d | %s'%(o.hes()-a,s,o.giris('kopanad'),o.ozet()));o.AU=None
        o.temiz();a=o.hes();o.dalga(lambda j:o.ist('198.51.%d.1'%j,'Tek0'),200);s=o.dur().get('acildi',0);bak('N alınmış adla 200 istek genel sınırı tüketmiyor',s==0,'→ harcanan %d | %s'%(s,o.ozet()))
    if B=='G':
        from google import Google,U;gx=Google();o=O('g',N=2,genv2=gx.env);uu=U(o,gx);o.dalga(lambda i:o.ist('8.%d.%d.1'%(i%200+1,i//200)),300);h=o.hes();z=o.ozet();bak('G her istekte başka adres, 300 istek',h==100,'→ %d hesap | %s'%(h,z))
        o.dalga(FR);bak('G genel sınır doluyken 80 gerçek adres',o.hes()==100,'→ %d yeni | %s'%(o.hes()-100,o.ozet()))
        goog=lambda i:uu.gjet('dolu%d'%i)[0]
        a=o.dalga(goog);bak('G genel sınır doluyken Google ile 80 yeni hesap',a.count(200)==80,'%s'%{k:a.count(k) for k in set(a)})
        L=psycopg2.connect(dbname=o.db,**A);L.cursor().execute('lock table public.guest_signup_log in access exclusive mode');a=o.dalga(lambda i:goog(i+100));bak('G sayaç tablosu kilitliyken Google ile 80 yeni hesap',a.count(200)==80,'%s'%{k:a.count(k) for k in set(a)});L.rollback()
        o.q("update public.guest_signup_log set at=at-interval '601 seconds'");o.dalga(FR);bak('G 10 dk sonra 80 gerçek adres',o.hes()==180,'→ %d yeni | %s'%(o.hes()-100,o.ozet()))
    if B=='S':
        o=O('s',N=2);o.q("create function public.zz() returns trigger language plpgsql security definer as $$ begin perform pg_sleep(2); return null; end $$");o.q('create trigger zz after insert on auth.users for each row execute function public.zz()')
        th=threading.Thread(target=o.dalga,args=(AY,));th.start();time.sleep(1.2);o.gp.kill();th.join();time.sleep(1);h=o.hes();bak('S hesaplar yazılırken Auth çöküyor',h<=10,'→ %d hesap, %s | %s'%(h,o.dur(),o.ozet()))
        o.dalga(AY);bak('S Auth kapalı',o.hes()==h,'→ %d hesap | %s'%(o.hes(),o.ozet()))
        o.q('drop trigger zz on auth.users');o.gp=subprocess.Popen([M+'auth','serve'],cwd=o.D,env=genv(o.db,o.GP),stdout=open(o.D+'auth.log','a'),stderr=subprocess.STDOUT);time.sleep(2);o.dalga(AY);bak('S Auth yeniden çalışınca',o.hes()==10,'→ toplam %d hesap | %s'%(o.hes(),o.ozet()))
        o.ac(jwt(iat=1700000001));o.dalga(AY);bak('K anahtar değişince aynı adres',o.hes()==20,'→ toplam %d hesap | %s'%(o.hes(),o.ozet()));print('       sayaçtaki farklı ağ özeti:',o.q('select count(distinct ip) from public.guest_signup_log')[0][0])
        o.dalga(lambda i:o.ist('8.%d.%d.1'%(i%200+1,i//200)),200);bak('K genel sınır anahtar değişince de tutuyor',o.hes()==100,'→ toplam %d hesap | %s'%(o.hes(),o.ozet()))
    if B=='E':
        o=O('e',N=2,degis=KISA)
        o.RPC=lambda f:random.choice(['500','kop0','yaz-kop']+[None]*9);o.NICK=lambda f:random.choice(['500','kop0']+[None]*10);o.AU=lambda:random.choice([('kop',0),('kop0',0),('500',0),('once',random.uniform(0,11)),('sonra',random.uniform(0,11)),None,None,None])
        dalgalar(AY,12,2.5,100);time.sleep(12.5);w=o.pencere(12);bak('E her şey rastgele bozuluyor, 1.200 istek, aynı adres',w<=10 and o.hes()<=30,'→ toplam %d, 12 sn içinde en çok %d, %s | %s'%(o.hes(),w,o.dur(),o.ozet()))
        o.temiz();o.q('delete from auth.users');dalgalar(FR,5,3,150);time.sleep(12.5);w=o.pencere(12);bak('E her şey rastgele bozuluyor, 750 istek, 150 adres',w<=100,'→ toplam %d, 12 sn içinde en çok %d | %s'%(o.hes(),w,o.ozet()))
    if B=='X':
        o=O('x',N=2)
        for ad,a,b in(('sayaç fonksiyonu yok','alter function public.misafir_izin(text,jsonb,jsonb,text) rename to q1','alter function public.q1(text,jsonb,jsonb,text) rename to misafir_izin'),('bilet denetimi kapatılmış','alter table auth.users disable trigger misafir_bilet','alter table auth.users enable trigger misafir_bilet'),('sayaç tablosu yok','alter table public.guest_signup_log rename to q2','alter table public.q2 rename to guest_signup_log'),('kesinleştirme fonksiyonu yok (normal kayıt)','alter function public.misafir_bitir(uuid) rename to q3','alter function public.q3(uuid) rename to misafir_bitir')):
            h=o.hes();o.q(a);o.dalga(AY);d=o.hes()-h;o.q(b);bak('X '+ad,d==(10 if 'kesin' in ad else 0),'→ %d hesap | %s'%(d,o.ozet()));o.temiz()
        L=psycopg2.connect(dbname=o.db,**A);L.cursor().execute("select pg_advisory_xact_lock(hashtext('misafir_izin'))");h=o.hes();o.dalga(AY);bak('X kilit hiç açılmıyor',o.hes()==h,'→ %d hesap | %s'%(o.hes()-h,o.ozet()));L.rollback();time.sleep(1.5);o.temiz()
        o.RPC=lambda f:'500' if f=='misafir_bitir' else None;o.AU=('kop',0);h=o.hes();o.dalga(AY);bak('X hesap açıldı, yanıt koptu, sonuç da sorulamıyor',o.hes()-h==10 and o.dur().get('acildi')==10,'→ %d hesap, %s | %s'%(o.hes()-h,o.dur(),o.ozet()));o.RPC=None;o.AU=None
        o.temiz();o.q('alter function public.nick_free(text) rename to q4');h=o.hes();o.dalga(AY);d=o.dur();bak('X ad sorgusu hatalı',o.hes()==h and not d,'→ 0 hesap, %s | %s'%(d,o.ozet()));o.q('alter function public.q4(text) rename to nick_free');o.dalga(AY);bak('X ad sorgusu düzelince',o.hes()-h==10,'→ %d hesap | %s'%(o.hes()-h,o.ozet()))
        o.temiz();o.AU=('kimliksiz',0);h=o.hes();o.dalga(AY);bak('X hesap servisi bilet kimliğini yok sayarsa',o.hes()==h,'→ kalan %d hesap | %s'%(o.hes()-h,o.ozet()));o.AU=None
    if B=='C':
        o=O('c',N=2,index=KOK+'supabase/functions/misafir-kayit/geri-alma-index.ts',degis=[]);R=[]
        for i in range(12):
            O.N+=1;R.append(o.ham('POST',json.dumps({'nick':'E%05d'%O.N,'password':'parola-123'}),{'content-type':'application/json','x-forwarded-for':'203.0.113.60'})[0])
        bak('C yeni SQL + geri alma dosyası',R==[200]*10+[429]*2,str(R))
    if B=='T':
        jl=set()
        def bot(b):
            j=b['response'];assert b['secret']=='gizli' and len(b['idempotency_key'])==36
            if j.startswith('ariza'):return 503,{'x':1}
            if j.startswith('yanlisgizli'):return 200,{'success':False,'error-codes':['invalid-input-secret']}
            with o.kl:
                k=(j,b['idempotency_key']);tekrar=any(x[0]==j and x[1]!=k[1] for x in jl);ilk=k not in jl;jl.add(k)
            if not j.startswith('iyi'):return 200,{'success':False,'error-codes':['invalid-input-response']}
            if tekrar:return 200,{'success':False,'error-codes':['timeout-or-duplicate']}
            if 'kopar' in j and ilk:return 'kop'
            return 200,{'success':True,'action':'baska' if 'eylem' in j else 'misafir'}
        o=O('b',N=2,env={'TURNSTILE_SECRET':'gizli'},degis=[('https://challenges.cloudflare.com/turnstile/v0/siteverify','BOTYERI')]);o.BOT=bot
        ip=lambda i:'198.51.100.%d'%(i+1)
        for ad,f,h,k in(('jeton yok',lambda i:o.ist(ip(i)),0,403),('uydurma jeton',lambda i:o.ist(ip(i),ek={'dogrulama':'uydurma%d'%i}),0,403),('jeton metin değil',lambda i:o.ist(ip(i),ek={'dogrulama':[1]}),0,403),('doğrulama servisi bozuk',lambda i:o.ist(ip(i),ek={'dogrulama':'ariza%d'%i}),0,503),('gizli anahtar yanlış',lambda i:o.ist(ip(i),ek={'dogrulama':'yanlisgizli%d'%i}),0,503),('başka amaçla alınmış jeton',lambda i:o.ist(ip(i),ek={'dogrulama':'iyi-eylem%d'%i}),0,403),('aynı geçerli jeton 80 kez',lambda i:o.ist(ip(i),ek={'dogrulama':'iyi-tek'}),1,200),('80 farklı geçerli jeton',lambda i:o.ist(ip(i),ek={'dogrulama':'iyi-%d'%i}),80,200),('geçerli jeton, doğrulama yanıtı bir kez kopuyor',lambda i:o.ist(ip(i),ek={'dogrulama':'iyi-kopar%d'%i}),80,200),('en uzun jeton (2.048 karakter)',lambda i:o.ist(ip(i),ek={'dogrulama':('iyi-uzun%03d'%i).ljust(2048,'x')}),80,200)):
            o.temiz();a=o.hes();o.dalga(f);d=o.dur();bak('T '+ad,o.hes()-a==h and (h or not d),'→ %d hesap, harcanan yer %d | %s'%(o.hes()-a,d.get('acildi',0),o.ozet()))
        o.temiz();a=o.hes();R=o.dalga(lambda i:o.ist('8.%d.%d.1'%(i%200+1,i//200),ek={'dogrulama':'iyi-gercek%d'%i if i%10==0 else 'uydurma%d'%i}),400);bak('T 360 bot + 40 gerçek oyuncu aynı anda',o.hes()-a==40 and all(R[i]==200 for i in range(0,400,10)),'→ %d hesap | %s'%(o.hes()-a,o.ozet()))
    if B=='P1':
        # hesap açmayan istekler kayıt bırakmaz
        o=O('p1',N=2,**KW);o.ist(nick='AlinmisAd');o.temiz();o.IZ.clear()
        def cok(f,n):
            t=time.time()
            with T(8) as h:list(h.map(f,range(n)))
            return time.time()-t
        s=cok(lambda i:o.ist(nick='AlinmisAd'),1500);bak('P alınmış ad, tek adres, 1.500 istek',o.yer()==0,'→ %.0f sn, %d kayıt | %s'%(s,o.yer(),o.ozet()));o.temiz()
        cok(lambda i:o.ist(ek={'password':'ş'*72}),300);bak('P 72 karakter ama 144 bayt şifre, 300 istek',o.yer()==0,'→ %d kayıt | %s'%(o.yer(),o.ozet()));o.temiz()
        r=o.ist(ek={'password':'ş'*36});bak('P 72 bayt şifre geçerli',r==200,r)
        # harf çeşitleri: geçerli sayılan her ad ya hesap açar ya kayıt bırakmadan döner
        H='abcçğıiİIöşüÇĞÖŞÜ019 _.-éßæøžłωЖяאبअ中日あ한ǅªº𐐀𝒜𝟘²½Ⅷ';o.IZ.clear();R=[]
        for i in range(260):
            ad=''.join(random.choice(H) for _ in range(random.randint(3,14))) if i>=len(H) else H[i]*14
            a=o.dur().get('iptal',0);r=o.ist('198.51.%d.%d'%(100+i//250,i%250+1),ad);b=o.dur().get('iptal',0)
            if b>a:R.append((ad,o.IZ[-1]))
            if i%90==89:o.q("delete from public.guest_signup_log where durum='acildi'")
        bak('P 260 çeşitli ad',not R,'→ iptal kaydı bırakan %d %s | %s'%(len(R),R[:3],o.ozet()))
        # ad değişikliğinden sonra eski ad
        o.temiz();o.ist(nick='IlkAdim');o.q("update public.profiles set nick='YeniAdim' where nick='IlkAdim'");o.temiz();s=cok(lambda i:o.ist(nick='IlkAdim'),600);n=o.yer();print('BİLGİ  P değiştirilmiş ad, 600 istek: %.0f sn, %d kayıt (10 dakika sonra silinir) | %s'%(s,n,o.ozet()))
        o.q("update public.guest_signup_log set at=at-interval '11 minutes'");k=o.yer();o.ist('198.51.100.9');bak('P 10 dakikayı geçen iptal kayıtları siliniyor',o.yer()==1+max(0,k-100),'→ %d kayıttan geriye %d'%(k,o.yer()))
    if B=='P2':
        for N_ in(0,400000,1000000):
            o=O('p2_%d'%(N_//1000),N=2,**KW);psql(o.db,"insert into public.guest_signup_log(ip,at,bilet,durum) select md5((i%%50)::text),clock_timestamp()-random()*interval '9 minutes',gen_random_uuid(),'iptal' from generate_series(1,%d) i"%N_);psql(o.db,'analyze public.guest_signup_log')
            t=time.time();o.q("select public.misafir_izin(repeat('a',32),'[[600,10]]','[[600,100]]'%s)"%('' if ESKI else ",'Olcum'"));t=(time.time()-t)*1000;o.q("delete from public.guest_signup_log where ip=repeat('a',32)")
            o.dalga(FR,60);bak('P %d iptal kaydı varken 60 gerçek oyuncu'%N_,o.hes()==60,'→ %d hesap, tek çağrı %.0f ms | %s'%(o.hes(),t,o.ozet()));o.kapat();o=None
    if B=='P3':
        o=O('p3',N=2);psql(o.db,"insert into public.guest_signup_log(ip,at,bilet,durum) select md5((i%50)::text),clock_timestamp()-interval '11 minutes'-random()*interval '9 minutes',gen_random_uuid(),'iptal' from generate_series(1,400000) i")
        t=time.time();o.dalga(FR,60);bak('P süresi geçmiş 400.000 iptal kaydı birikmişken 60 gerçek oyuncu',o.hes()==60 and o.yer()==400000-60*100+60,'→ %d hesap, %.1f sn, kalan kayıt %d | %s'%(o.hes(),time.time()-t,o.yer(),o.ozet()))
        o.temiz();b=o.q("select public.misafir_izin(repeat('a',32),'[[600,10]]','[[600,100]]','GecBilet')")[0][0]['bilet'];o.q('select public.misafir_bitir(%s)',(b,));o.q("update public.guest_signup_log set at=at-interval '9 minutes 50 seconds'");o.ist();h=o.hes();c=http.client.HTTPConnection('127.0.0.1',o.GP,timeout=20);c.request('POST','/admin/users',json.dumps({'id':b,'email':'m-6162@misafir.fetiharenasi.app','password':'parola-123'}),{'content-type':'application/json','authorization':'Bearer '+jwt()});r=c.getresponse();r.read();bak('P iptal edilen biletin isteği 9 dk 50 sn sonra gelirse',r.status!=200 and o.hes()==h,r.status)
    if B=='H':
        # yanıt süresi: veritabanı ve hesap servisine her gidiş 60 ms uzatılmış
        YE='const sayac = await cagir(admin, "misafir_izin", { k, ag: AG[a.tur], genel: GENEL, ad: nick });';AYRI='const bos = await cagir(admin, "nick_free", { n: nick }); if (bos.veri === false) return hata(ALINMIS, 409);\n'
        for ad,dg,kw in(('yeni, ad ve sınır tek çağrıda',(),{}),('ad için ayrı çağrı, sonra sınır',((YE,AYRI+YE),),{}),('önceki, iki çağrı aynı anda',(),dict(index=onceki('supabase/functions/misafir-kayit/index.ts'),sql=onceki('supabase/sql/misafir-sayac.sql')))):
            o=O('h',N=1,degis=dg,**kw);o.GEC=.06;o.ist('198.51.99.1','Dolu Ad');X=[];Z=[]
            for i in range(40):t=time.time();o.ist('198.51.100.%d'%(i+1));X.append(time.time()-t);t=time.time();o.ist('198.51.100.%d'%(i+1),'Dolu Ad');Z.append(time.time()-t)
            X.sort();Z.sort();print('ÖLÇÜM  H %s: hesap açma ortanca %.0f ms, alınmış ad ortanca %.0f ms | %s'%(ad,X[20]*1000,Z[20]*1000,o.ozet()),flush=True);o.kapat();o=None
    if B[0]=='L':
        d=int(B[1:]);o=O('l%d'%d,N=2);o.AU=('once',d);o.RPC=lambda f:'kop0' if f=='misafir_bitir' else None;t0=time.time();R=o.dalga(lambda i:o.ist());z=o.ozet();s0=o.dur();y=o.q('select extract(epoch from clock_timestamp()-min(at)) from public.guest_signup_log')[0][0];o.AU=None;o.RPC=None
        print('BİLGİ  L%d ilk yanıtlar %.1f sn sonra: %s; biletler %s (iptal isteği veritabanına hiç ulaşmadı)'%(d,time.time()-t0,z,s0),flush=True)
        time.sleep(max(0,t0+30.6-time.time()));o.dalga(lambda i:o.ist());z=o.ozet();ara=o.dur();time.sleep(max(0,t0+max(d,31)+2.5-time.time()));h=o.hes();gec=o.q("select count(*) from auth.users where created_at>to_timestamp(%s)",(t0+d-.3,))[0][0]
        log=open(o.D+'auth.log').read().count('Misafir bileti');bak('L Auth isteği %d. saniyede işliyor'%d,h==10 and o.pencere(600)<=10,'→ geç isteklerden açılan %d, 30,6. sn gelen yeni 80 istekten %s, toplam %d hesap, biletler %s, Auth günlüğünde ret %d'%(10 if d<30 else 0,z,h,o.dur(),log))
        print('       kendiliğinden düşen biletle açılmış hesap:',o.q("select count(*) from auth.users u join public.guest_signup_log g on g.bilet=u.id where g.durum<>'acildi'")[0][0])
finally:
    if o:o.kapat()
    print('SONUÇ %s: %d tamam, %d hata'%(B,*SY))
