# misafir-kayit yerel testleri: ortak araçlar. Yalnızca bu bilgisayardaki sunucularla çalışır, canlıya bağlanmaz.
# Ortam: MISAFIR_ORTAM klasöründe "auth" (Supabase Auth çalıştırılabilir dosyası) ve "fn/node_modules" (@supabase/supabase-js) bulunur.
# EK_SQL (isteğe bağlı): sayaçtan sonra çalıştırılacak dosyalar, iki nokta ile ayrılır.
# PGSOKET ve PGPORT yerel Postgres'i, DENO deno yolunu gösterir. Şablon veritabanı "gt0" sablon.py ile kurulur.
import json,subprocess,os,time,threading,urllib.parse as up,http.client,sys,shutil,hmac,hashlib,base64,random,queue
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from concurrent.futures import ThreadPoolExecutor as T
import psycopg2
M=os.environ['MISAFIR_ORTAM'].rstrip('/')+'/';DN=os.environ.get('DENO','deno');A=dict(host=os.environ.get('PGSOKET','/tmp'),port=int(os.environ.get('PGPORT','5432')),user='postgres')
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/';SQL=KOK+'supabase/sql/misafir-sayac.sql'
GZ='yerel-deneme-gizlisi-yerel-deneme-gizlisi';b6=lambda b:base64.urlsafe_b64encode(b).rstrip(b'=').decode()
def jwt(**k):
    h=b6(b'{"alg":"HS256","typ":"JWT"}')+'.'+b6(json.dumps(dict({'iss':'supabase','role':'service_role','iat':1700000000,'exp':2100000000},**k)).encode());return h+'.'+b6(hmac.new(GZ.encode(),h.encode(),hashlib.sha256).digest())
def psql(db,*a,dosya=None):
    r=subprocess.run(['psql','-h',A['host'],'-p',str(A['port']),'-U','postgres','-X','-qAt','-v','ON_ERROR_STOP=1','-d',db]+(['-f',dosya] if dosya else [])+[x for c in a for x in('-c',c)],capture_output=True,text=True)
    assert not r.returncode,r.stderr[-900:];return r.stdout.strip()
def genv(db,P):return dict({k:v for k,v in os.environ.items() if 'proxy' not in k.lower()},GOTRUE_JWT_SECRET=GZ,GOTRUE_JWT_EXP='3600',GOTRUE_JWT_AUD='authenticated',GOTRUE_JWT_DEFAULT_GROUP_NAME='authenticated',GOTRUE_JWT_ADMIN_ROLES='supabase_admin,service_role',GOTRUE_DB_DRIVER='postgres',DB_NAMESPACE='auth',DATABASE_URL='postgres://supabase_auth_admin:root@/%s?host=%s&port=%d'%(db,A['host'],A['port']),API_EXTERNAL_URL='http://127.0.0.1:%d'%P,GOTRUE_API_HOST='127.0.0.1',PORT=str(P),GOTRUE_SITE_URL='http://127.0.0.1',GOTRUE_MAILER_AUTOCONFIRM='false',GOTRUE_EXTERNAL_EMAIL_ENABLED='true',GOTRUE_LOG_LEVEL='warn',GOTRUE_DB_MAX_POOL_SIZE='15',GOTRUE_DB_MIGRATIONS_PATH=os.environ.get('GMIG',''))
def bos_kapi(o):
    # 10'luk kapı aralığını dosya kilidiyle ayırır: aynı anda koşan testler birbirinin sunucusuna bağlanamaz
    import fcntl
    os.makedirs(M+'kapi',exist_ok=True)
    for i in random.sample(range(300),300):
        f=open(M+'kapi/%d'%i,'w')
        try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except OSError:f.close();continue
        o.kf=f;return 12000+i*10
class O:
    N=0
    def __init__(o,ad,index=None,sql=None,N=3,env={},degis=(),genv2={},ek=None):
        o.GEC=0;o.db='g4_'+ad.lower();y=psycopg2.connect(dbname='postgres',**A);y.autocommit=True;o.yb=y.cursor();o.yb.execute('drop database if exists %s with (force)'%o.db);o.yb.execute('create database %s template gt0'%o.db)
        o.hav=queue.Queue();[o.hav.put(None) for _ in range(15)];o.AU=None;o.RPC=None;o.NICK=None;o.IST=0;o.kl=threading.Lock();o.n=0;o.IZ=[];o.BOT=None;o.BOTG=set();o.BOTN=0
        psql(o.db,dosya=sql or SQL)
        for f in (os.environ.get('EK_SQL','').split(':') if ek is None else ek):
            if f:psql(o.db,dosya=f)
        B=bos_kapi(o);o.GP=B
        o.D=M+o.db+'/';shutil.rmtree(o.D,ignore_errors=True);shutil.copytree(M+'fn/',o.D)
        t=open(index or KOK+'supabase/functions/misafir-kayit/index.ts',encoding='utf-8').read()
        o.gp=subprocess.Popen([M+'auth','serve'],cwd=o.D,env=dict(genv(o.db,B),**genv2),stdout=open(o.D+'auth.log','w'),stderr=subprocess.STDOUT)
        class H(BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def log_message(s,*a):pass
            def yan(s,k,b=None,h={},ham=None):
                d=ham if ham is not None else b'' if b is None else json.dumps(b).encode();s.send_response(k);[s.send_header(x,y) for x,y in h.items()];s.send_header('content-type','application/json');s.send_header('content-length',str(len(d)));s.end_headers();s.wfile.write(b'' if s.command=='HEAD' else d)
            def kop(s):s.close_connection=True;s.connection.shutdown(2)
            def ilet(s,p,g):
                c=http.client.HTTPConnection('127.0.0.1',o.GP,timeout=60);c.request(s.command,p,g,{k:v for k,v in s.headers.items() if k.lower() not in('host','content-length','connection','accept-encoding')});r=c.getresponse();d=r.read();c.close();return r.status,d
            def is_(s):
                n=int(s.headers.get('content-length') or 0);g=s.rfile.read(n) if n else None;u=up.urlparse(s.path);Q=dict(up.parse_qsl(u.query));p=u.path
                try:
                    if o.GEC:time.sleep(o.GEC)
                    if p.startswith('/auth/v1'):
                        q=s.path[8:];kay=p.endswith('/admin/users') and s.command=='POST';m=None
                        if kay:
                            with o.kl:o.IST+=1
                            m=o.AU() if callable(o.AU) else o.AU
                        m=m or ('',0)
                        if m[0]=='kop0':return s.kop()
                        if m[0]=='sus':time.sleep(m[1]);return s.yan(504,{'msg':'gec'})
                        if m[0]=='once':time.sleep(m[1])
                        if m[0]=='kimliksiz':x=json.loads(g);x.pop('id',None);g=json.dumps(x).encode()
                        k,d=s.ilet(q,g)
                        if m[0]=='kop':return s.kop()
                        if m[0]=='500':return s.yan(500,{'code':500,'msg':'bozuk'})
                        if m[0]=='sonra':time.sleep(m[1])
                        return s.yan(k,ham=d)
                    b=json.loads(g) if g else None
                    if p=='/bot':
                        with o.kl:o.BOTN+=1
                        r=o.BOT(b)
                        return s.kop() if r=='kop' else s.yan(*r)
                    if p.startswith('/rest/v1/rpc/'):
                        f=p.split('/')[-1];z=(o.NICK if f=='nick_free' else o.RPC);z=z(f) if callable(z) else z
                        if z=='500':return s.yan(500,{'code':'XX000','message':'gecici'})
                        if z=='kop0':return s.kop()
                        assert f in('nick_free','misafir_izin','misafir_bitir')
                        r=o.q('select public.%s(%s)'%(f,','.join('"%s" => %%s'%x for x in b)),tuple(json.dumps(x) if isinstance(x,list) else x for x in b.values()),1)[0][0]
                        if z=='yaz-kop':return s.kop()
                        return s.yan(200,r)
                    if p=='/rest/v1/guest_signup_log':
                        t='public.guest_signup_log'
                        if s.command=='POST':r=o.q("insert into "+t+"(ip) values(%s) returning to_json(at)#>>'{}'",(b['ip'],),1)[0][0];return s.yan(201,{'at':r} if 'select' in Q else None)
                        k=[];v=[]
                        for a,z in Q.items():
                            if a in('ip','at','id'):op,_,x=z.partition('.');k.append(a+{'eq':'=','gte':'>=','lt':'<'}[op]+'%s');v.append(x)
                        if s.command=='HEAD':return s.yan(200,None,{'content-range':'*/%d'%o.q('select count(*) from '+t+' where '+' and '.join(k),v,1)[0][0]})
                        if s.command=='DELETE':o.q('delete from '+t+' where '+' and '.join(k),v,1);return s.yan(204)
                    s.yan(404,{'message':'yok '+s.path})
                except psycopg2.errors.UndefinedFunction as e:s.yan(404,{'code':'PGRST202','message':'Could not find the function in the schema cache'})
                except psycopg2.Error as e:s.yan(500,{'code':e.pgcode,'message':str(e).split('\n')[0]})
                except (BrokenPipeError,ConnectionResetError,OSError):pass
            do_GET=do_POST=do_HEAD=do_DELETE=do_PUT=is_
        class Sr(ThreadingHTTPServer):
            request_queue_size=1024;daemon_threads=True
            def handle_error(s,*a):pass
        o.sv=Sr(('127.0.0.1',0),H);threading.Thread(target=o.sv.serve_forever,daemon=True).start();o.SP=o.sv.server_port
        for a,b in degis:
            assert t.count(a)==1,a;t=t.replace(a,b.replace('BOTYERI','http://127.0.0.1:%d/bot'%o.SP))
        open(o.D+'index.ts','w',encoding='utf-8').write(t)
        o.env=env;o.P=[B+1+i for i in range(N)];o.PR=[];o.ac()
        for _ in range(150):
            try:c=http.client.HTTPConnection('127.0.0.1',o.GP,timeout=3);c.request('GET','/health');assert c.getresponse().status==200;break
            except Exception:time.sleep(.1)
        else:raise SystemExit('auth açılmadı: '+open(o.D+'auth.log').read()[-800:])
    def ac(o,key=None):
        [p.kill() for p in o.PR];[p.wait() for p in o.PR];o.PR=[]
        e={k:v for k,v in os.environ.items() if 'proxy' not in k.lower()}
        for P in o.P:
            v=dict(e,SUPABASE_URL='http://127.0.0.1:%d'%o.SP,SUPABASE_SERVICE_ROLE_KEY=key or jwt(),DENO_NO_UPDATE_CHECK='1',NO_COLOR='1',DENO_SERVE_ADDRESS='tcp:127.0.0.1:%d'%P,**o.env)
            o.PR.append(subprocess.Popen([DN,'run','--allow-net','--allow-env','--allow-read','--no-check',o.D+'index.ts'],cwd=o.D,env=v,stdout=open(o.D+'deno%d.log'%P,'a'),stderr=subprocess.STDOUT))
        for P in o.P:
            for _ in range(100):
                try:o.ham('GET',P=P);break
                except Exception:time.sleep(.1)
    def q(o,s,a=(),rol=0):
        c=o.hav.get()
        try:
            if c is None:c=psycopg2.connect(dbname=o.db,**A);c.autocommit=True;c.cursor().execute("set statement_timeout='8s'")
            k=c.cursor()
            if rol:k.execute('set role service_role')
            try:k.execute(s.replace('%%','%') if not a else s,a or None);return k.fetchall() if k.description else []
            finally:
                if rol:k.execute('reset role')
        finally:o.hav.put(c)
    def ham(o,m='POST',b=None,h={},P=None):
        with o.kl:o.n+=1;P=P or o.P[o.n%len(o.P)]
        c=http.client.HTTPConnection('127.0.0.1',P,timeout=90);c.request(m,'/',b,h);r=c.getresponse();t=r.read().decode();c.close();return r.status,t
    def ist(o,ip='203.0.113.7',nick=None,ek={}):
        with o.kl:O.N+=1;n=O.N
        r=o.ham('POST',json.dumps(dict({'nick':nick or 'T%06d'%n,'password':'parola-123'},**ek)),dict({'content-type':'application/json'},**({'cf-connecting-ip':ip} if ip else {})))
        try:k=json.loads(r[1]).get('kod') or ''
        except Exception:k='?'
        with o.kl:o.IZ.append('%d%s'%(r[0],' '+k if k else ''))
        return r[0]
    def hes(o):return o.q("select count(*) from auth.users where email like '%%@misafir.fetiharenasi.app'")[0][0]
    def yer(o):return o.q("select count(*) from public.guest_signup_log")[0][0]
    def dur(o):return dict(o.q("select durum,count(*) from public.guest_signup_log group by 1 order by 1"))
    def temiz(o):o.q('delete from public.guest_signup_log')
    def dalga(o,f,n=80):
        with T(n) as t:return list(t.map(f,range(n)))
    def ozet(o):r=', '.join('%s: %d'%(k,o.IZ.count(k)) for k in sorted(set(o.IZ)));o.IZ.clear();return r
    def pencere(o,w,alan='created_at'):
        L=[x[0] for x in o.q("select extract(epoch from %s)::float8 from %s order by 1"%(('created_at','auth.users') if alan=='created_at' else ('at',"public.guest_signup_log where durum='acildi'")))]
        return max([sum(1 for y in L if x<=y<x+w) for x in L] or [0])
    def giris(o,nick,pw='parola-123'):
        e='m-'+nick.lower().encode().hex()+'@misafir.fetiharenasi.app';c=http.client.HTTPConnection('127.0.0.1',o.GP,timeout=20);c.request('POST','/token?grant_type=password',json.dumps({'email':e,'password':pw}),{'content-type':'application/json'});r=c.getresponse();r.read();return r.status
    def kapat(o):
        [p.kill() for p in o.PR+[o.gp]];[p.wait() for p in o.PR+[o.gp]];o.sv.shutdown();o.kf.close();time.sleep(.2)
        for _ in range(5):
            try:o.yb.execute('drop database if exists %s with (force)'%o.db);break
            except Exception:time.sleep(.4)
SY=[0,0]
def bak(ad,ok,ek=''):SY[0 if ok else 1]+=1;print('TAMAM ' if ok else 'HATA  ',ad,ek,flush=True)
