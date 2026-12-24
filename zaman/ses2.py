# ses yaşam döngüsü: python3 -I ses2.py KÖK [a|b|c]
import sys,re,json,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
K=sys.argv[1];P=sys.argv[2] if len(sys.argv)>2 else 'abc'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
U='http://127.0.0.1:%d/index.html'%sv.server_address[1]
R=[]
def ok(ad,k,b=''):R.append((bool(k),ad,b));print('TAMAM' if k else 'HATA ',ad,b,flush=True)
DUR="""()=>({ac:AC&&AC.state,mw:MW,mn:MN,cal:!!MG,sb:Object.keys(SB).sort(),mb:Math.round(Object.values(SB).reduce((t,b)=>t+b.length*b.numberOfChannels*4,0)/104857.6)/10,mute,MV,SV})"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def yeni(ayar=None,kes=None):
        c=b.new_context(viewport={'width':932,'height':430},service_workers='block');N=[]
        c.route(re.compile('^https://'),lambda r:r.abort())
        if kes:c.route(re.compile(kes),lambda r:(N.append('KES '+r.request.url.split('/')[-1].split('?')[0]),r.abort()))
        c.add_init_script("""window.__sn=0;(()=>{const o=BaseAudioContext.prototype.decodeAudioData;BaseAudioContext.prototype.decodeAudioData=function(...a){window.__sn++;return o.apply(this,a)};const A=window.AudioContext;window.__acn=0;window.AudioContext=class extends A{constructor(...a){super(...a);window.__acn++}}})();try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');%s}catch(e){}"""%("localStorage.setItem('fa_set',%s)"%json.dumps(json.dumps(ayar)) if ayar else ''))
        g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:200]));g.on('request',lambda r:'data/' in r.url and N.append(r.url.split('/')[-1].split('?')[0]))
        g.goto(U);g.wait_for_timeout(2600);g.N=N
        g.evaluate("()=>{document.querySelectorAll('.gr,#gir,.ovl,#tut,.coach').forEach(e=>e.remove());}");return g
    if 'a' in P:
        g=yeni();d=g.evaluate(DUR);print('  ',d)
        ok('açılışta kısa efektler hazır',len([x for x in d['sb'] if x not in('menu','game')])==13,len(d['sb']));ok('uzun sesler ve giriş sesleri çözülmedi',not any(x in d['sb'] for x in('tik_tak','zafer','game','gir_anka')),d['mb'])
        ok('giriş sesi dosyası inmedi','gir.js' not in g.N,g.N)
        g.mouse.click(5,200);g.wait_for_timeout(1500);d=g.evaluate(DUR);ok('dokununca menü müziği',d['ac']=='running' and d['mn']=='menu' and d['cal'],d['ac'])
        g.evaluate("()=>{document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},200)},600)}");g.wait_for_timeout(3500);d=g.evaluate(DUR);print('  ',d)
        ok('maçta maç müziği, menü müziği bırakıldı',d['mn']=='game' and 'menu' not in d['sb'] and 'game' in d['sb'],d['mb']);ok('uzun maç sesleri hazır',all(x in d['sb'] for x in('tik_tak','zafer','yenilgi','elenme','baskent')),'');ok('çalmayan ses çözülmedi','kazandi_duello' not in d['sb'],'')
        # duraklatma
        g.evaluate("()=>gameMenu()");g.wait_for_timeout(500);d=g.evaluate(DUR);ok('oyun menüsünde ses durur',d['ac']=='suspended',d['ac'])
        k=g.evaluate("()=>{const e=[...document.querySelectorAll('.ovl')].pop().getBoundingClientRect();return [e.x+4,e.y+4]}")
        g.evaluate("()=>{window.__tk=0;document.addEventListener('pointerup',()=>window.__tk++,true)}")
        kb=g.evaluate("()=>{const e=document.getElementById('gvs').getBoundingClientRect();return [e.x+e.width/2,e.y+e.height/2]}");g.mouse.click(kb[0],kb[1]);g.wait_for_timeout(500);d=g.evaluate(DUR);ok('duraklatmada dokunuş sesi uyandırmaz',d['ac']=='suspended' and g.evaluate('()=>__tk')>0,[d['ac'],g.evaluate('()=>__tk')])
        g.evaluate("()=>{const r=document.getElementById('grm');r.value=60;r.dispatchEvent(new Event('input',{bubbles:true}))}");g.wait_for_timeout(700);d=g.evaluate(DUR);ok('ses ayarı yapılırken duyulur',d['ac']=='running' and d['MV']==.6,d['ac']);g.wait_for_timeout(2700);d=g.evaluate(DUR);ok('ayardan sonra yeniden susar',d['ac']=='suspended',d['ac'])
        g.evaluate("()=>{const r=document.getElementById('grm');r.value=0;r.dispatchEvent(new Event('input',{bubbles:true}))}");g.wait_for_timeout(3000);d=g.evaluate(DUR);ok('duraklatmada müzik kapatılınca bırakılır','game' not in d['sb'],d['mb'])
        g.evaluate("()=>{const r=document.getElementById('grm');r.value=100;r.dispatchEvent(new Event('input',{bubbles:true}))}");g.wait_for_timeout(300);g.evaluate("()=>{document.getElementById('gok').click()}");g.wait_for_timeout(1500);d=g.evaluate(DUR);ok('devam edince müzik sürer',d['ac']=='running' and d['mn']=='game' and not g.evaluate('()=>__paused()'),[d['ac'],d['mn']])
        # menüye dönüş
        g.evaluate("()=>{abortGame();showMenu()}");g.wait_for_timeout(3000);d=g.evaluate(DUR);print('  ',d);ok('menüde maç sesleri bırakıldı',d['mn']=='menu' and not any(x in d['sb'] for x in('game','tik_tak','zafer')),d['mb'])
        g.evaluate("()=>{music('game');music('menu');music('game');music('menu')}");g.wait_for_timeout(3000);d=g.evaluate(DUR);ok('hızlı geçişte menü müziği kalır',d['mn']=='menu' and d['cal'] and 'game' not in d['sb'],d['mb'])
        g.evaluate("()=>{music('game')}");g.wait_for_timeout(700);g.evaluate("()=>{music('menu')}");g.wait_for_timeout(200);g.evaluate("()=>{music('game')}");g.wait_for_timeout(200);g.evaluate("()=>{music('menu')}");g.wait_for_timeout(3000);d=g.evaluate(DUR);ok('yarım kalan geçişler',d['mn']=='menu' and d['cal'] and 'game' not in d['sb'] and 'menu' in d['sb'],[d['mn'],d['mb']])
        ok('tek ses aygıtı',g.evaluate('()=>__acn')==1,g.evaluate('()=>__acn'));print('  çözme sayısı',g.evaluate('()=>__sn'),g.N);ok('sayfa hatası yok',not g.er,g.er);ok('yutulan hata yok',not g.evaluate('()=>(__ce.a||[]).filter(x=>!/fetch|network/i.test(x.m))'),g.evaluate('()=>__ce.a||[]'))
        # giriş gösterisi
        g.evaluate("()=>{window.__vp=[];const o=window.vicPlay;window.vicPlay=i=>{__vp.push(i);return o(i)};girPlay([{k:'kt_fetih',lk:null,n:'A',un:'',c:'#3b82f6'}])}");g.wait_for_timeout(330);d=g.evaluate(DUR);ok('giriş sesi zamanında hazır','gir_fetih' in d['sb'] and 'gir_kilic' in d['sb'] and not g.evaluate('()=>__vp').count('mu_gir'),[x for x in d['sb'] if x[:4]=='gir_']);g.wait_for_timeout(500);ok('ortak giriş sesi araya girmedi',not g.evaluate('()=>__vp'),g.evaluate('()=>__vp'))
        # arka plan
        g.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))}");g.wait_for_timeout(400);ok('arka planda ses durur',g.evaluate(DUR)['ac']=='suspended','');g.evaluate("()=>{play('tikla')}");g.wait_for_timeout(200);ok('arka planda efekt uyandırmaz',g.evaluate(DUR)['ac']=='suspended','')
        g.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}");g.wait_for_timeout(600);d=g.evaluate(DUR);ok('dönünce sürer',d['ac']=='running' and d['mn']=='menu',d['ac']);ok('sayfa hatası yok 2',not g.er,g.er)
    if 'b' in P:
        g=yeni({'s':0,'m':0});g.mouse.click(5,200);g.wait_for_timeout(1200);d=g.evaluate(DUR);print('  ',d,g.N);ok('hepsi kapalıyken ses aygıtı yok',d['ac'] is None and g.evaluate('()=>__acn')==0,d['ac']);ok('hepsi kapalıyken ses dosyası inmez',not any(x in g.N for x in('snd.js','mus.js','gir.js')),g.N)
        g.evaluate("()=>{MV=.8;saveSet();applyMus()}");g.mouse.click(5,210);g.wait_for_timeout(2500);d=g.evaluate(DUR);ok('müzik açılınca yüklenir ve çalar',d['mn']=='menu' and d['ac']=='running',[d['mn'],d['mb']]);ok('efekt kapalıyken efekt dosyası inmez','snd.js' not in g.N,g.N)
        g.evaluate("()=>{SV=.8;mute=false;saveSet()}");g.wait_for_timeout(1200);d=g.evaluate(DUR);ok('efekt açılınca yüklenir',len(d['sb'])==14,len(d['sb']));g.evaluate("()=>{SV=0;mute=true;saveSet()}");g.wait_for_timeout(200);d=g.evaluate(DUR);ok('efekt kapanınca bırakılır',d['sb']==['menu'],d['sb']);g.evaluate("()=>{MV=0;saveSet();applyMus()}");g.wait_for_timeout(3000);d=g.evaluate(DUR);ok('hepsi kapanınca bellek boş, aygıt durur',d['sb']==[] and d['ac']=='suspended',d);g.mouse.click(5,200);g.wait_for_timeout(300);ok('dokunuş aygıtı uyandırmaz',g.evaluate(DUR)['ac']=='suspended','');ok('sayfa hatası yok 3',not g.er,g.er)
        g=yeni({'s':1,'m':0});g.mouse.click(5,200);g.wait_for_timeout(1200);d=g.evaluate(DUR);ok('müzik kapalı: müzik dosyası inmez','mus.js' not in g.N and len(d['sb'])==13,[d['mb'],g.N])
    if 'c' in P:
        g=yeni(None,r'data/mus\.js');t=time.time();g.mouse.click(5,200);g.wait_for_timeout(34000);n=g.N.count('KES mus.js');ok('müzik inmezse 4 denemede bırakır',n==4,n);d=g.evaluate(DUR);ok('efektler yine çalışır',len(d['sb'])==13,d['mb']);g.evaluate("()=>music('game')");g.wait_for_timeout(500);ok('yeni istekte yeniden dener',g.N.count('KES mus.js')==5,g.N.count('KES mus.js'));ok('sayfa hatası yok 4',not g.er,g.er)
    b.close()
print('SONUÇ:',sum(1 for x in R if x[0]),'tamam',sum(1 for x in R if not x[0]),'hata')
