# ortak deneme ortamı: statik sunucu + yerel Postgres köprüsü + tarayıcı. Kullanım: O=Ortam(KÖK,ŞABLON); g=O.sayfa(ctx,uid)
import json,re,threading,functools,subprocess,random,time,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
B=os.path.dirname(os.path.abspath(__file__));P=['psql','-h','/tmp/pgv292','-p','5498','-U','postgres','-X','-q','-A','-t']
UID=lambda i:'00000000-0000-4000-8000-%012d'%i
def lit(v):
    if v is None:return 'null'
    if isinstance(v,bool):return str(v).lower()
    if isinstance(v,(int,float)):return str(v)
    s=json.dumps(v) if isinstance(v,(dict,list)) else str(v)
    return '$qz$%s$qz$'%s.replace('$qz$','')
class Ortam:
    def __init__(s,kok,tpl):
        s.kok=kok;s.db='o%d'%random.randrange(10**7);s.ist=[];s.kes=None;s.hata=[]
        subprocess.run(P+['-d','postgres','-c','create database %s template %s'%(s.db,tpl)],check=True,capture_output=True)
        s.q("insert into auth.users(id,email,raw_user_meta_data) select ('00000000-0000-4000-8000-'||lpad(i::text,12,'0'))::uuid,'k'||i||'@x.invalid',jsonb_build_object('nick','Kisi'||i) from generate_series(31,60) i on conflict do nothing")
        o=s
        class H(SimpleHTTPRequestHandler):
            def log_message(self,*a):pass
            def do_POST(self):
                d=json.loads(self.rfile.read(int(self.headers['content-length'])));o.ist.append((time.time(),d.get('u'),d.get('k'),d.get('f') or d.get('t')))
                if o.kes and o.kes(d):self.send_response(599);self.end_headers();return
                b=json.dumps(o.yap(d)).encode();self.send_response(200);self.send_header('content-type','application/json');self.send_header('content-length',str(len(b)));self.end_headers();self.wfile.write(b)
        s.srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=kok));threading.Thread(target=s.srv.serve_forever,daemon=True).start();s.url='http://127.0.0.1:%d/index.html'%s.srv.server_port
    def q(s,x):
        r=subprocess.run(P+['-d',s.db],input=x,capture_output=True,text=True);return r.stdout.strip(),r.stderr.strip()
    def yap(s,d):
        u=d.get('u');k=d['k']
        if k=='user':
            o,_=s.q("select json_build_object('id',id,'email',email,'user_metadata',raw_user_meta_data,'app_metadata',json_build_object('providers',json_build_array('google')),'identities',json_build_array(json_build_object('provider','google','id','1','identity_data',json_build_object('sub','1','email',email)))) from auth.users where id='%s'"%u)
            return {'data':json.loads(o) if o else None,'error':None}
        if k=='meta':s.q("update auth.users set raw_user_meta_data=coalesce(raw_user_meta_data,'{}')||%s::jsonb where id='%s'"%(lit(d['d']),u));return {'data':{},'error':None}
        if k=='rpc':sql="select replace(coalesce(json_agg(z),'[]')::text,chr(10),' ') from (select public.%s(%s) z) y"%(d['f'],','.join('%s=>%s'%(a,lit(v) if not (isinstance(v,list)) else "%s"%(lit(v) if d['f'] in('match_join','report_match','report_match4') else "array(select jsonb_array_elements_text(%s::jsonb))::uuid[]"%lit(v))) for a,v in d['a'].items()))
        else:
            t='public.'+d['t'];w=' and '.join('%s %s'%(a,'= '+lit(v) if op=='eq' else '<> '+lit(v) if op=='neq' else '> '+lit(v) if op=='gt' else 'in (%s)'%(','.join(lit(x) for x in v) or 'null')) for a,op,v in d['f']);w=' where '+w if w else ''
            if d['op']=='select':sql='select replace(coalesce(json_agg(y),\'[]\')::text,chr(10),chr(32)) from (select %s from %s%s%s%s) y'%(d.get('c') or '*',t,w,(' order by '+','.join(a+('' if up else ' desc') for a,up in d['o'])) if d['o'] else '',' limit %d'%d['n'] if d.get('n') else '')
            elif d['op']=='delete':sql='with x as (delete from %s%s returning 1) select to_json(count(*)) from x'%(t,w)
            elif d['op']=='update':sql='with x as (update %s set %s%s returning 1) select to_json(count(*)) from x'%(t,','.join('%s=%s'%(a,lit(v)) for a,v in d['b'].items()),w)
            else:
                R=d['b'] if isinstance(d['b'],list) else [d['b']];c=list(R[0]);sql='insert into %s(%s) values %s%s'%(t,','.join(c),','.join('(%s)'%','.join(lit(r.get(a)) for a in c) for r in R),' on conflict do nothing' if d['op']=='upsert' else '')
        o,e=s.q("select set_config('request.jwt.claim.sub','%s',false);set role %s;%s"%(u or '','authenticated' if u else 'anon',sql));L=o.split('\n')
        if e:
            m=e.split('\n')[0].replace('ERROR:  ','')
            if 'does not exist' in e and 'function' in e:m='Could not find the function public.%s in the schema cache'%d.get('f')
            else:s.hata.append((d.get('f') or d.get('t'),m))
            return {'data':None,'error':{'message':m}}
        r=[x for x in L[1:] if x!=''] if u else [x for x in L if x!=''];v=json.loads(r[0]) if r else None
        if k=='rpc':
            # küme döndüren işlevler dizi olarak gelir
            n,_=s.q("select proretset from pg_proc p join pg_namespace n on n.oid=pronamespace where nspname='public' and proname='%s' limit 1"%d['f'])
            if n!='t':v=v[0] if v else None
        return {'data':v,'error':None}
    INIT="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_shopnews2','1');"
    def sayfa(s,c,u,init='',bekle=2500,ac=True):
        g=c.new_page();g.__dict__['hata']=[];g.on('pageerror',lambda e:g.__dict__['hata'].append(str(e)[:300]))
        g.route(re.compile('^https://'),lambda r:r.abort());g.route(re.compile(r'/supabase/supabase\.js'),lambda r:r.fulfill(path=B+'/sahte2.js',content_type='text/javascript'))
        g.add_init_script(("window.__UID=%s;"%json.dumps(u) if u else '')+s.INIT+init)
        if ac:g.goto(s.url);g.wait_for_timeout(bekle)
        return g
    def kapat(s):s.srv.shutdown();subprocess.run(P+['-d','postgres','-c','drop database %s with (force)'%s.db],capture_output=True)
