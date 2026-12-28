# İstemci profil tablosundan e-postayı yalnızca yönetici için ister; ödül kartı uyumsuz sonucu doğru yazar.
# Kullanım: python3 -I tests/profil-testi.py
import functools,http.server,os,sys,threading
from playwright.sync_api import sync_playwright
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/'%srv.server_address[1]
# sahte sunucu: hangi tablodan hangi sütunun istendiğini yazar
SB="""window.__SEC=[];(()=>{const me='00000001-0000-4000-8000-00000000abcd';const user={id:me,email:'ben@ornek.test',user_metadata:{nick:'Deneme'},app_metadata:{},identities:[]};const ses={user,access_token:'x',expires_at:9e9};
const q=t=>{const o={select(s){window.__SEC.push([t,s]);return o},then(f,r){return Promise.resolve({data:[{id:me,nick:'Deneme',email:'ben@ornek.test',status:'approved',created_at:'2026-01-01'}],error:null}).then(f,r)}};['eq','in','order','limit','insert','update','upsert','delete','single','maybeSingle','gte','neq'].forEach(k=>o[k]=()=>o);return o};
const ch=()=>{const c={on:()=>c,subscribe:()=>c,unsubscribe(){},send:async()=>'ok',track:async()=>'ok',presenceState:()=>({})};return c};
window.supabase={createClient:()=>({from:q,rpc:async n=>({data:n=='is_admin'?!!window.__YON:null,error:null}),channel:ch,removeChannel(){},realtime:{setAuth(){}},auth:{getSession:async()=>({data:{session:ses},error:null}),getUser:async()=>({data:{user},error:null}),onAuthStateChange:()=>({data:{subscription:{unsubscribe(){}}}}),refreshSession:async()=>({data:{session:ses},error:null}),signOut:async()=>({})}})}})();"""
HATA=[]
def bak(ad,ok,ek=''):
    print(('TAMAM ' if ok else 'HATA  ')+ad,'' if ok else ek,flush=True)
    if not ok:HATA.append(ad)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    for yon in(False,True):
        c=b.new_context(viewport={'width':932,'height':430},service_workers='block');g=c.new_page()
        c.route('**/*',lambda r:r.fulfill(body=SB,content_type='text/javascript') if 'vendor/supabase' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        g.add_init_script("window.__YON=%s;try{localStorage.setItem('fa_tut','1')}catch(e){}"%('true' if yon else 'false'))
        g.goto(U);g.wait_for_function("()=>window.FA_SRV&&typeof showEnd=='function'");g.wait_for_timeout(300)
        r=g.evaluate("""async()=>{const db=await FA_SRV.use('db'),us=await FA_SRV.use('user');__SEC.length=0;
          const s=await db.collection('players').get();const a=__SEC.splice(0);await us.profiles(['x']);return{a,b:__SEC.splice(0),d:s.docs[0].data()}}""")
        s=[x[1] for x in r['a'] if x[0]=='profiles'];ad='yönetici' if yon else 'sıradan oyuncu'
        bak(ad+': oyuncu listesi '+('e-postayla' if yon else 'e-postasız')+' istenir',bool(s) and all(('email' in x)==yon for x in s),r)
        bak(ad+': profil adları e-postasız istenir',r['b']==[['profiles','id,nick']],r['b'])
        c.close()
    b.close()
print('SONUÇ:','TAMAM' if not HATA else '%d HATA'%len(HATA));sys.exit(1 if HATA else 0)
