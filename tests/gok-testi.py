# Canlı menü arka planı (js/gok.js), maçın vakti ve kar şeritleri (v7.12). Gerçek ekran kartı yoktur, yazılımla çizilir: hız değil davranış denenir.
# Kullanım: python3 -I tests/gok-testi.py [1 2 3 4 5]   (parçalar yan yana çalışabilir)
import sys,os,functools,http.server,threading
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
SAAT="h=>{const n=gkGun(Date.now());GKS=n.b+h*36e5-Date.now()}"
SAY="()=>GOK.say||0"
class S:
    def __init__(o,b,gl=1,ek='',gqs=1,otr=1):
        o.c=b.new_context(viewport={'width':932,'height':430},has_touch=True,service_workers='block');o.g=g=o.c.new_page();o.er=[]
        g.on('pageerror',lambda e:o.er.append(str(e)[:200]));g.on('response',lambda r:o.er.append('%d %s'%(r.status,r.url[-60:])) if r.status>399 and '127.0.0.1' in r.url else 0)
        g.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6}',content_type='application/json') if 'version.json' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        g.add_init_script("%s%slocalStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tk7','1');%s%s"%('window.__gkZor=1;' if gl else '',"localStorage.setItem('sb-test-auth-token','0123456789');" if otr else '',"localStorage.setItem('fa_gqs','1');" if gqs else '',ek))
        g.goto(U);g.wait_for_function("()=>document.querySelector('#menu.mm .mi[data-k=new]')" if otr else "()=>document.querySelector('#gir #grm')",timeout=30000)
    def bek(o,js,ms=15000):
        try:o.g.wait_for_function(js,timeout=ms);return True
        except Exception:return False
    def ciz(o,ms=1200):a=o.g.evaluate(SAY);o.g.wait_for_timeout(ms);return o.g.evaluate(SAY)-a
    def mac(o,m4=False):
        g=o.g;g.evaluate("m=>{document.querySelectorAll('.ovl').forEach(e=>e.remove());M4REQ=m;M4ON=false;$('menu').style.display='none';DF=1;start()}",m4)
        for _ in range(40):
            if g.evaluate("()=>{const r=$('jrnd'),a=$('jgo');if(M4&&ARMA[0]<0){const q=document.querySelectorAll('.arp button')[4];q&&q.click()}if(r)r.click();if(a)a.click();return document.querySelectorAll('#ord .oc').length>=(M4?4:3)&&!document.querySelector('.jsel')&&document.querySelectorAll('#bar .sc').length>=(M4?4:3)}"):return True
            g.wait_for_timeout(300)
        return False
    def son(o,ad):bak(ad+': sayfa hatası ve bulunamayan dosya yok',not o.er,o.er);o.c.close()
def p1(b): # ne zaman çizer
    s=S(b);g=s.g;bak('menü arka planı ekran kartıyla açılıyor',s.bek("()=>GOK.hz&&document.querySelector('#menu>.anm-c')&&!document.querySelector('#menu .anm-s')"));bak('menüde sürekli çiziliyor',s.ciz()>5)
    g.evaluate("()=>showSettings()");g.wait_for_timeout(300);n=s.ciz();bak('alt sayfada çizilmiyor',n==0,n)
    x=g.evaluate("()=>[...document.querySelectorAll('#menu .sr')].map(e=>e.innerText.replace(/\\s+/g,' ')).find(t=>/Görsel/.test(t))||''");bak('ayarın adı "Görsel Efektler", seçenekleri "Sade" ve "Tam"',x.strip()=='Görsel Efektler Sade Tam',x)
    g.evaluate("()=>showMenu()");bak('menüye dönünce yeniden çiziliyor',s.ciz()>5)
    g.evaluate("()=>{gqOto.p=1}");g.wait_for_timeout(100);n=s.ciz(700);g.evaluate("()=>{gqOto.p=0}");bak('ilk açılıştaki hız ölçümü sürerken çizilmiyor',n==0,n);bak('ölçüm bitince sürüyor',s.ciz()>5)
    g.evaluate("()=>document.body.classList.add('low')");g.wait_for_timeout(300);n=s.ciz(1500);bak('"Sade" ayarında durgun',n<=1,n);g.evaluate("()=>{document.body.classList.remove('low');gkBas()}")
    g.evaluate("()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}");n=s.ciz(700);bak('uygulama arkadayken çizilmiyor',n==0,n);g.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}");bak('öne gelince sürüyor',s.ciz()>3)
    g.evaluate("()=>{const e=document.createElement('div');e.id='ortu';e.style.cssText='position:fixed;inset:0;z-index:99999;background:#0008';document.body.appendChild(e)}");g.wait_for_timeout(600);n=s.ciz(1500);bak('önünde pencere açıkken çizilmiyor',n==0,n);g.evaluate("()=>document.getElementById('ortu').remove()");g.wait_for_timeout(400);bak('pencere kapanınca sürüyor',s.ciz()>5)
    g.evaluate("()=>document.body.classList.add('egm')");g.wait_for_timeout(600);n=s.ciz(1500);bak('eğitim açıkken çizilmiyor',n==0,n);g.evaluate("()=>document.body.classList.remove('egm')")
    g.evaluate("()=>{GOK.dk=Date.now()-21e3;GOK.kd=0}");g.wait_for_timeout(300);n=s.ciz(2000)/2;bak('20 saniye dokunulmayınca saniyede en çok 30 kare',0<n<=33,n);SU="()=>document.getAnimations().filter(a=>a.playState=='running'&&a.effect.getTiming().iterations==Infinity&&$('menu').contains(a.effect.target)).map(a=>a.animationName)";x=g.evaluate(SU);bak('dokunulmayınca küçük süsler de bekliyor',not x,x);g.touchscreen.tap(466,120);g.wait_for_timeout(500);x=g.evaluate(SU);bak('dokununca süsler sürüyor',len(x)>0,x);s.son('menü')
    s=S(b);g=s.g;s.bek("()=>GOK.hz&&GOK.kl");g.wait_for_timeout(400) # kaleler: arka plan hafifletilse de tam çözünürlükte ve durgun
    K="""()=>{const dp=Math.min(devicePixelRatio,3);return GOK.kl.map(k=>{const c=k.q,r=c.getBoundingClientRect(),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0,kz=0,mv=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>250){n++;if(i<d.length/2){kz+=d[i];mv+=d[i+2]}}return[Math.abs(c.width-r.width*dp)<1.5,n/(c.width*c.height),mv/kz]})}"""
    for kd in(0,2):
        g.evaluate("k=>{GOK.kd=k;gkCiz(1)}",kd);x=g.evaluate(K);bak('çözünürlük basamağı %d: üç kale ekranın gerçek çözünürlüğünde'%kd,len(x)==3 and all(q[0] and q[1]>.3 for q in x),x)
    g.evaluate("()=>{GOK.kd=0;gkCiz(1);window.__pi=0;const f=CanvasRenderingContext2D.prototype.putImageData;CanvasRenderingContext2D.prototype.putImageData=function(...a){window.__pi++;return f.apply(this,a)}}");n=s.ciz(1500);bak('kaleler kare başına yeniden yazılmıyor',n>5 and g.evaluate("()=>window.__pi")==0,n)
    L=[]
    for sa in(12,1):g.evaluate("h=>{const n=new Date(Date.now()+108e5);GKS=(h-n.getUTCHours()-n.getUTCMinutes()/60)*36e5;gkCiz(1)}",sa);L.append(g.evaluate(K)[2][2])
    bak('gece kalenin üst yarısı öğlene göre maviye dönüyor',L[1]>L[0]*1.2,L);s.son('kaleler')
def p2(b): # ekran kartı yoksa ya da bozulursa
    s=S(b,0,"{const f=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return/webgl/.test(t)?null:f.call(this,t,...a)}}");g=s.g;bak('ekran kartı yoksa durgun sahne görünüyor',s.bek("()=>{const e=document.querySelector('#menu .anm-s.hz>img');return GOK.yok&&e&&e.naturalWidth>1000}"));x=g.evaluate("()=>[...document.querySelectorAll('#menu .anm-s i img')].filter(i=>i.naturalWidth>100).length");bak('durgun sahnede üç kale var',x==3,x);s.son('ekran kartı yok')
    s=S(b);g=s.g;s.bek("()=>GOK.hz");g.wait_for_timeout(300);g.evaluate("()=>GOK.gl.getExtension('WEBGL_lose_context').loseContext()");bak('ekran kartı elden alınınca durgun sahneye dönülüyor',s.bek("()=>{const e=document.querySelector('#menu .anm-s.hz>img');return !GOK.hz&&e&&e.naturalWidth>1000}",4000));bak('sonra canlı arka plan geri geliyor',s.bek("()=>GOK.hz&&document.querySelector('#menu>.anm-c')",12000) and s.ciz()>3);s.son('ekran kartı kaybı')
def p3(b): # güneş ve vakitler
    s=S(b);g=s.g;s.bek("()=>GOK.hz&&GOK.yol")
    for ad,t,d0,b0 in (('28 Aralık','2026-12-28T09:00:00Z',8.10,17.50),('21 Haziran','2027-06-21T09:00:00Z',5.33,20.33),('21 Mart','2027-03-21T09:00:00Z',6.95,19.10)):
        d,q=g.evaluate("t=>{const n=gkGun(Date.parse(t));return[n.d,n.s]}",t);bak('%s: Ankara doğuş %.2f, batış %.2f'%(ad,d,q),abs(d-d0)<.12 and abs(q-b0)<.12,(d0,b0))
    x=g.evaluate("""()=>{const n=gkGun(Date.now()),L=[];for(let m=0;m<=1440;m+=5){const A=gkAn(n.b+m*6e4);L.push([A.a,A.b,A.w,A.r.every(isFinite),A.al,...(A.al>-3?gkGunes(gkK(A.p,-1.2,1.2),A.sb):[0,0])])}
     const G=L.filter(q=>q[4]>0),v=[];for(let i=1;i<G.length;i++)v.push(Math.hypot(G[i][5]-G[i-1][5],G[i][6]-G[i-1][6]));let sic=0;for(let i=1;i<L.length;i++){const r=(q,k)=>(GKV[q[0]][k]*(1-q[2])+GKV[q[1]][k]*q[2]);sic=Math.max(sic,Math.abs(r(L[i],0)-r(L[i-1],0)))}
     return{adlar:[...new Set(L.flatMap(q=>[q[0],q[1]]))].filter(k=>!GKV[k]),iyi:L.every(q=>q[3]),sag:G.every((q,i)=>!i||q[5]<G[i-1][5]),hiz:[Math.min(...v),Math.max(...v)],ilk:G[0][5],son:G[G.length-1][5],sic}}""")
    bak('günün her anı geçerli bir ışık veriyor',not x['adlar'] and x['iyi'],x);bak('güneş gün boyu tek yönde, sağdan sola gidiyor',x['sag'] and x['ilk']>900 and x['son']<380,x);bak('güneşin hızı gün boyu eşit',x['hiz'][1]/x['hiz'][0]<1.25,x['hiz'])
    h=[]
    for sa in (3,7.3,8.3,10,13,16,17.4,18.2,19,21):
        g.evaluate(SAAT,sa)
        if not s.bek("()=>{const A=gkAn();return GOK.T[A.a]&&GOK.T[A.b]}",9000):h.append(sa)
    bak('on vaktin sahneleri iniyor',not h,h);n=g.evaluate("()=>Object.keys(GOK.T).length");bak('bellekte en çok üç sahne duruyor',n<=3,n);bak('alt sayfaların arka planı da vakte uyuyor',g.evaluate("()=>GKZ")in('gece','aksam'),g.evaluate("()=>GKZ"));s.son('vakitler')
def p4(b): # maç
    for ad,sa,kat,m4 in (('gündüz',12.5,0,False),('gece',22,2,True)):
        s=S(b);g=s.g;s.bek("()=>GOK.hz");g.evaluate(SAAT,sa);bak(ad+': maç başlıyor',s.mac(m4));g.wait_for_timeout(3200)
        x=g.evaluate("()=>[document.querySelectorAll('.mvk').length,!!VKL,document.querySelectorAll('#bar .sc>.krs').length,!!document.querySelector('#go>.krs'),document.querySelectorAll('#ord .oc>.krs').length,NM.length,GOK.cv.width]")
        bak(ad+': haritanın ışığı vakte uyuyor',x[0]==kat and x[1]==(kat>0),x);bak(ad+': oyuncu kartlarında, menü tuşunda ve sıra şeridinde kar yok',x[5]==(4 if m4 else 3) and not x[2] and not x[3] and not x[4],x);bak(ad+': maçta tuval belleği bırakılıyor',x[6]==1,x)
        n=s.ciz(800);bak(ad+': maçta arka plan çizilmiyor, kar yağmıyor',n==0 and not g.evaluate("()=>{const c=document.querySelector('.anm-c');return !!(c&&c.offsetHeight)}"),n)
        g.evaluate("()=>showMenu()");bak(ad+': menüye dönünce arka plan geri geliyor',s.bek("()=>GOK.cv.width>300&&document.querySelector('#menu>.anm-c')",4000) and s.ciz()>3);s.son(ad)
def p5(b): # açılış ve giriş ekranı
    SA="{const d=Date.now.bind(Date),n=d(),g=Math.floor((n+108e5)/864e5)*864e5-108e5+%f*36e5-n;Date.now=()=>d()+g}window.__ara=0;{const f=()=>{const h=document.documentElement;if(h&&h.classList.contains('rdy')&&!document.getElementById('gir')&&!window.__bit)__ara++;requestAnimationFrame(f)};requestAnimationFrame(f)}"
    for ad,sa,sn in (('gündüz',12,'acd'),('gün batımı',17.4,'acb'),('gece',22,'acn')):
        s=S(b,ek=SA%sa,otr=0);g=s.g;x=g.evaluate("()=>[document.documentElement.className,__ara]");bak(ad+': açılış göğü vakte uyuyor, giriş ekranı gelmeden kalkmıyor',sn in x[0].split() and x[1]==0,x)
        bak(ad+': giriş ekranında menünün canlı arka planı var',s.bek("()=>GOK.hz&&document.querySelector('#gir>.gr-n>.anm-c')&&!document.querySelector('#gir .anm-s')") and s.ciz()>5)
        x=g.evaluate("""()=>{const c=GOK.cv,k=()=>{const r=c.getBoundingClientRect();return[r.x,r.y,r.width,r.height].map(Math.round).join()},a=k(),A=gkAn();window.__bit=1;localStorage.setItem('sb-test-auth-token','0123456789');const e=document.getElementById('gir');e.classList.add('son');showMenu();setTimeout(()=>e.remove(),750);
         return[a===k(),GOK.cv===c&&c.parentNode===document.getElementById('menu'),c.getAnimations().length,A.a+A.b===gkAn().a+gkAn().b]}""");bak(ad+': girişten sonra aynı sahne yerinden oynamadan menüde kalıyor',x[0] and x[1] and x[2]==0 and x[3],x)
        g.wait_for_timeout(900);bak(ad+': menüde çizim sürüyor',s.ciz()>5 and not g.evaluate("()=>!!document.getElementById('gir')"));s.son(ad)
    s=S(b,0,"{const f=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return/webgl/.test(t)?null:f.call(this,t,...a)}}",otr=0);bak('ekran kartı yoksa girişte durgun sahne görünüyor',s.bek("()=>{const e=document.querySelector('#gir .anm-s.hz>img');return GOK.yok&&e&&e.naturalWidth>1000}"));s.son('kartsız giriş')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for k in [int(a) for a in sys.argv[1:] if a.isdigit()] or [1,2,3,4,5]:[p1,p2,p3,p4,p5][k-1](b)
    b.close()
print('SONUÇ:','hepsi geçti' if not HT else '%d hata'%HT);sys.exit(1 if HT else 0)
