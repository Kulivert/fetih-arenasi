# botlu maçta sayfa arkaya geçince durma denemesi: python3 -I gizli.py KÖK
import sys,re,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
K=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
OTO=open('/tmp/claude-0/s/974029130000/scratchpad/ortam/olcum.py',encoding='utf-8').read().split('OTO="""')[1].split('"""')[0]
N=[0,0]
def ok(a,c,e=''):
    N[0 if c else 1]+=1;print(('TAMAM ' if c else 'HATA  ')+a+' | '+str(e)[:200],flush=True)
INI="""(()=>{let h=false;Object.defineProperty(document,'hidden',{get:()=>h,configurable:true});Object.defineProperty(document,'visibilityState',{get:()=>h?'hidden':'visible',configurable:true});window.__giz=v=>{h=v;document.dispatchEvent(new Event('visibilitychange'))};
const r=requestAnimationFrame.bind(window),s=setTimeout.bind(window),i=setInterval.bind(window);window.__S={raf:0,to:0,iv:0};window.requestAnimationFrame=f=>r(t=>{__S.raf++;f(t)});window.setTimeout=(f,t,...a)=>s(typeof f=='function'?(...x)=>{__S.to++;f(...x)}:f,t,...a);window.setInterval=(f,t,...a)=>i(typeof f=='function'?(...x)=>{__S.iv++;f(...x)}:f,t,...a);window.__rst=s;
try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1')}catch(e){}})();"""
W=lambda g,ms:g.evaluate("ms=>new Promise(r=>__rst(r,ms))",ms)
HAL="()=>({p:__paused(),ph,turn,rnd:round,q:$('q').style.display,sc:[0,1,2].map(p=>SC(p)),ac:typeof AC!='undefined'&&AC?AC.state:'yok',S:{...__S},own:RG.map(r=>r.o).join()})"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':932,'height':430},service_workers='block')
    c.route(re.compile('^https://'),lambda r:r.abort());c.add_init_script(INI);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
    g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(2500)
    g.evaluate("()=>{const m=document.getElementById('gir');m&&m.remove()}")
    # menüde gizlenince durmaz
    g.evaluate("()=>__giz(true)");W(g,300);ok('menüde oyun durdurulmaz',not g.evaluate(HAL)['p']);g.evaluate("()=>__giz(false)")
    g.evaluate("()=>{ac().resume()}");g.evaluate(OTO);W(g,9000)
    # 1) soru açık değilken gizle
    for _ in range(80):
        z=g.evaluate(HAL)
        if z['ph'] in('setup','war') and z['q']=='none':break
        W(g,120)
    g.evaluate("()=>{window.__oto=0;__giz(true)}");W(g,350);a=g.evaluate(HAL);W(g,6000);d=g.evaluate(HAL)
    ok('gizlenince durur',a['p'],a);ok('arkada kare yok',d['S']['raf']==a['S']['raf'],[a['S'],d['S']]);ok('arkada zamanlayıcı yok (yalnız uzun aralıklar)',d['S']['to']-a['S']['to']<=1 and d['S']['iv']-a['S']['iv']<=2,[a['S'],d['S']]);ok('durum değişmez',a['own']==d['own'] and a['turn']==d['turn'],'');ok('ses arkada uyur',d['ac']!='running',d['ac'])
    g.evaluate("()=>{__giz(false);window.__oto=1}");W(g,700);e=g.evaluate(HAL);ok('dönünce sürer',not e['p'] and e['S']['to']>d['S']['to'],[d['S'],e['S']]);ok('ses geri gelir',e['ac']=='running',e['ac'])
    # 2) soru açıkken gizle: süre işler, kapanınca durur
    g.evaluate("()=>{window.__oto=0}")
    for _ in range(900):
        z=g.evaluate(HAL)
        if z['q']!='none' and g.evaluate("()=>!![...document.querySelectorAll('#q button')].filter(e=>e.offsetParent).length"):break
        g.evaluate("()=>{let r=[...document.querySelectorAll('svg path.can')];if(r.length)r[0].dispatchEvent(new MouseEvent('click',{bubbles:true}))}");W(g,300)
    ok('soru açıldı',z['q']!='none',z['q']);g.evaluate("()=>__giz(true)");W(g,900);z=g.evaluate(HAL);ok('soru açıkken durmaz',not z['p'] and z['q']!='none',z['q'])
    t=0
    while t<60:
        W(g,500);t+=.5;z=g.evaluate(HAL)
        if z['p']:break
    ok('soru kapanınca durur',z['p'] and z['q']=='none',[t,z['q'],z['ph']]);x=z['S'];W(g,3000);z2=g.evaluate(HAL);ok('durduktan sonra kare yok',z2['S']['raf']==x['raf'],[x,z2['S']])
    g.evaluate("()=>{__giz(false);window.__oto=1}");z3=z2;t=0
    while t<20 and [z3['own'],z3['turn'],z3['q'],z3['rnd']]==[z2['own'],z2['turn'],z2['q'],z2['rnd']]:W(g,400);t+=.4;z3=g.evaluate(HAL)
    ok('dönünce maç ilerler',not z3['p'] and t<20,[round(t,1),z2['turn'],z3['turn'],z3['q'],z3['S']])
    # 3) oyun menüsü açıkken gizle ve dön: duraklama sürer
    g.evaluate("()=>{window.__oto=0}")
    for _ in range(100):
        z=g.evaluate(HAL)
        if z['q']=='none' and z['ph'] in('setup','war'):break
        W(g,200)
    g.evaluate("()=>gameMenu()");W(g,300);a=g.evaluate(HAL);g.evaluate("()=>__giz(true)");W(g,300);g.evaluate("()=>__giz(false)");W(g,400);d=g.evaluate(HAL)
    ok('oyun menüsü duraklaması bozulmaz',a['p'] and d['p'],[a['p'],d['p']]);ok('menüde ses uyanmaz',d['ac']!='running',d['ac'])
    g.evaluate("()=>{const x=document.getElementById('gok');x&&x.click()}");W(g,700);ok('Devam ile sürer',not g.evaluate(HAL)['p'])
    # 4) online ve eğitimde durmaz
    g.evaluate("()=>{OL.on=1;__giz(true)}");W(g,400);ok('online maç durmaz',not g.evaluate(HAL)['p']);g.evaluate("()=>{__giz(false);OL.on=0}")
    g.evaluate("()=>{TUT.on=1;__giz(true)}");W(g,400);ok('eğitim durmaz',not g.evaluate(HAL)['p']);g.evaluate("()=>{__giz(false);TUT.on=0}")
    # 5) art arda aç kapa: kareler katlanmaz
    W(g,500);a=g.evaluate(HAL);W(g,2000);d=g.evaluate(HAL);n0=(d['S']['raf']-a['S']['raf'])/2
    for _ in range(12):g.evaluate("()=>__giz(true)");W(g,60);g.evaluate("()=>__giz(false)");W(g,60)
    a=g.evaluate(HAL);W(g,2000);d=g.evaluate(HAL);n1=(d['S']['raf']-a['S']['raf'])/2;ok('12 kez aç kapa sonrası kareler katlanmaz',n1<=max(n0,60)*1.6+5,[n0,n1])
    ok('sayfa hatası yok',not er,er);b.close()
print('SONUÇ:',N[0],'tamam',N[1],'hata')
