# Hesaptan çıkınca giriş seçenekleri hemen gelir, "Giriş yapılıyor" yazısında kalınmaz (v7.15). Sunucu yerine tests/sahte-istemci.js çalışır.
# Kullanım: python3 -I tests/cikis-testi.py [hemen eski ad bag misafir engel donus]   (parçalar yan yana çalışabilir, her biri ~15 sn)
import sys,os,re,json,base64,functools,http.server,threading
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/'%srv.server_address[1]
from playwright.sync_api import sync_playwright
HT=0
def bak(ad,ok,ek=''):
    global HT
    if ok:print('TAMAM',ad,flush=True)
    else:HT+=1;print('HATA ',ad,str(ek)[:500],flush=True)
SAHTE=open(KOK+'/tests/sahte-istemci.js',encoding='utf-8').read()
SUN=re.sub(r'const GCID="[^"]*";','const GCID="123-test.apps.googleusercontent.com";',open(KOK+'/js/sunucu.js',encoding='utf-8').read(),count=1)
def belge(sub,ep):
    b=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=');return b({'alg':'none'})+'.'+b({'sub':sub,'email':ep,'picture':'','name':'Deneme'})+'.x'
def kisi(i,ep,ad,g=''):return{'id':i,'email':ep,'pw':'x','user_metadata':{'nick':ad},'app_metadata':{'providers':['google'] if g else ['email']},'identities':[{'provider':'google','id':g,'identity_data':{'sub':g,'email':ep,'picture':''}}] if g else []}
def sayfa(b,K=(),ot=None,ek=''):
    g=b.new_context(viewport={'width':844,'height':390},service_workers='block').new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:200]))
    g.route('**/*',lambda r:(lambda u:r.fulfill(body=SAHTE,content_type='application/javascript') if '/supabase.js' in u else r.fulfill(body=SUN,content_type='application/javascript') if '/js/sunucu.js' in u else r.fulfill(body='{"v":"1","apk":6,"google":1}',content_type='application/json') if 'version.json' in u else r.continue_() if '127.0.0.1' in u else r.abort())(r.request.url))
    st={'users':{k['id']:k for k in K},'profiles':{k['id']:{'nick':k['user_metadata']['nick']} for k in K},'looks':{}};s={'access_token':'at-'+ot['id'],'refresh_token':'r','user':ot} if ot else None
    g.add_init_script("for(const[k,v]of Object.entries({fa_rn:'9999',fa_tut:'1',fa_shopnews2:'1',fa_gqs:'1',fa_egt:'1',fa_tk7:'1'}))localStorage.setItem(k,v);window.FetihNative={lv:()=>1e6,pv:()=>'1',playUpdate(){},gsi(){setTimeout(()=>window.faGsi('ok',window.__gtk||''),40)},gsOut(){}};"
      "if(!sessionStorage.getItem('__sd')){sessionStorage.setItem('__sd','1');localStorage.setItem('__fk',%s);localStorage.setItem('__fks',%s)}%s"%(json.dumps(json.dumps(st)),json.dumps(json.dumps(s)),ek))
    g.goto(U);return g
SEC="#gir[data-s=sec]:not(.son):not(.adk) .gr-a button";MENU="()=>document.querySelector('#menu.mm .mi[data-k=new]')&&!document.getElementById('gir')"
# ekranda ne olduğunu 60 ms'de bir yazar: [saniye, durum]
IZ="()=>{const L=window.__L=[],b=performance.now();let e='';const f=()=>{const g=document.getElementById('gir'),v=g&&!g.classList.contains('son')?g.dataset.s+(document.getElementById('gacv')?'+pencere':'')+(g.classList.contains('adk')?'+gizli':''):getComputedStyle(document.getElementById('menu')).display!='none'?'menü':'-';if(v!=e){e=v;L.push([+((performance.now()-b)/1e3).toFixed(1),v])}setTimeout(f,60)};f()}"
def google(g,sub,ep):g.evaluate("t=>{window.__gtk=t}",belge(sub,ep));g.wait_for_selector(SEC,timeout=15000);g.wait_for_timeout(900);g.click('#gsb')
def cik(g):g.evaluate('showSettings()');g.wait_for_timeout(500);g.click('#cks');g.wait_for_selector('.cfm .go');g.evaluate(IZ);g.click('.cfm .go')
def son(g,ad):
    try:g.wait_for_selector(SEC,timeout=5000)
    except Exception:pass
    g.wait_for_timeout(2500);L=g.evaluate('window.__L');v=[x[1] for x in L];bak(ad+': giriş seçenekleri geliyor, bekleme yazısı görünmüyor',v[-1]=='sec' and 'yuk' not in v and 'yuk+gizli' not in v,L)
    bak(ad+': düğmeler basılabilir',g.evaluate("()=>{const e=document.getElementById('grm');if(!e)return false;const r=e.getBoundingClientRect(),q=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return !!q&&e.contains(q)&&+getComputedStyle(e.closest('.gr-a')).opacity>.9}"),L);bak(ad+': sayfa hatası yok',not g.er,g.er);g.context.close()
def main(b,A):
    G=kisi('g1','oyuncu@ornek.com','Kartal','sub-1')
    if A in('hemen','eski'): # Google ile girer girmez / epey sonra çıkış
        g=sayfa(b,[G]);google(g,'sub-1','oyuncu@ornek.com');g.wait_for_function(MENU,timeout=15000);g.wait_for_timeout(1200)
        if A=='eski':g.evaluate("sessionStorage.setItem('fa_gd',String(Date.now()-2e5))")
        cik(g);son(g,'Google girişinden hemen sonra çıkış' if A=='hemen' else 'sonradan çıkış')
    if A=='ad': # yeni hesap, kullanıcı adı ekranında çıkış; ardından yeniden girilebilmeli
        g=sayfa(b);google(g,'sub-9','yeni@ornek.com');g.wait_for_selector('#gacv[data-k="ad"] #glo',timeout=9000);g.wait_for_timeout(700);g.evaluate(IZ);g.click('#glo');g.wait_for_timeout(1500);g.evaluate("()=>{window.__L=window.__L.filter(x=>x[0]>.4||x[1]=='sec')}");x=g.evaluate("()=>!document.getElementById('gacv')");bak('ad ekranı: pencere kapanıyor',x)
        if g.query_selector(SEC):g.click('#gsb')
        try:g.wait_for_selector('#gacv[data-k="ad"] #glo',timeout=6000);ok=1
        except Exception:ok=0
        bak('ad ekranı: çıkıştan sonra yeniden girilebiliyor',ok);
        if ok:g.wait_for_timeout(500);g.evaluate("()=>{window.__L=[]}");g.click('#glo');g.wait_for_timeout(600);g.evaluate(IZ)
        son(g,'ad ekranında çıkış')
    if A=='bag': # eski e-posta hesabı, bağlama penceresinde çıkış
        e=kisi('e1','eski@ornek.com','Eskici');g=sayfa(b,[e],e);g.wait_for_selector('#gacv[data-k="bag"] #glo',timeout=12000);g.evaluate(IZ);g.click('#glo');son(g,'bağlama penceresinde çıkış')
    if A=='misafir':
        g=sayfa(b);g.wait_for_selector(SEC,timeout=15000);g.wait_for_timeout(900);g.click('#grm');g.wait_for_timeout(300);g.fill('#nk','Deneme77');g.click('#gro');g.wait_for_function("()=>!document.getElementById('gir')",timeout=15000);g.wait_for_timeout(1200)
        g.evaluate("()=>{try{typeof EG!='undefined'&&EG.e&&egBit()}catch(e){}}");g.wait_for_function(MENU,timeout=9000);g.wait_for_timeout(3500);g.evaluate("()=>document.querySelectorAll('.cfm').forEach(e=>e.remove())");cik(g);son(g,'misafir çıkışı')
    if A=='engel': # hesap ad ekranındayken sunucu oturumu kapatırsa
        g=sayfa(b);google(g,'sub-9','yeni@ornek.com');g.wait_for_selector('#gacv[data-k="ad"] #glo',timeout=9000);g.wait_for_timeout(600);g.evaluate("async()=>{await FA_SRV.__supa.signOut();showMenu();girSec()}");g.evaluate(IZ);son(g,'oturum sunucuda kapanınca')
    if A=='donus': # Google sayfasından dönüşte bekleme yazısı yine görünür, sonuç gelmezse seçeneklere döner
        g=sayfa(b,ek="if(!sessionStorage.getItem('__d2')){sessionStorage.setItem('__d2','1');sessionStorage.setItem('fa_gd',String(Date.now()))}document.addEventListener('DOMContentLoaded',()=>{const f=()=>{const g=document.getElementById('gir');if(g){window.__ilk=g.dataset.s}else setTimeout(f,5)};f()});");g.wait_for_selector(SEC,timeout=20000);bak("Google'dan dönüşte önce bekleme yazısı çıkıyor",g.evaluate('window.__ilk')=='yuk',g.evaluate('window.__ilk'));bak('dönüş: sayfa hatası yok',not g.er,g.er);g.context.close()
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--mute-audio'])
        for A in(sys.argv[1:] or ['hemen','eski','ad','bag','misafir','engel','donus']):main(b,A)
        b.close()
    print('SONUÇ:','TAMAM' if not HT else '%d HATA'%HT);sys.exit(HT>0)
