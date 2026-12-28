#!/usr/bin/env python3
"""Isınma testi (v6.48): maçın bekleme anlarında ekran durulmalı, sürekli oynayan akıcı bir şey kalmamalı.

Kullanım: python3 -I tests/isi-testi.py [parça numaraları, boşsa hepsi: 1-6] [--kok=/başka/sürüm]
1: 3 kişilik seçim, soru, yaralı kale   2: son tur, rakibin sorusu, maç sonu   3: 2v2   4: satın alınan kart, çerçeve ve unvanlar, deniz kuralı
5: maç dışı: ana menü, Seri Modu, eğitim, rakip arama; online maçtaki "bekleniyor" yazısı (v6.49)
6: sayaç, çubuk ve kale dumanı saniyede kaç adım ilerliyor: telefonda 20, bilgisayarda (fare) ekranın hızında (v6.51)
Her an oturduktan sonra iki şeye bakar:
 - çalışan animasyonlar: 2 sn'den uzun sürecek olan hepsi steps() ile adımlı olmalı (akıcı animasyon ekranı saniyede 60-120 kez çizdirir),
 - saniyede çizilen kare: en çok 34 (v6.47'de her anda 60'tı), soru beklerken en çok 24 (süre halkası saniyede 20 adım).
Parçalar birbirinden bağımsızdır, ayrı ayrı ve aynı anda çalışabilir.
"""
import os,sys,threading,functools,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
KOK=next((a[6:] for a in sys.argv[1:] if a.startswith('--kok=')),os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAR=[a for a in sys.argv[1:] if a.isdigit()] or list('123456');HATA=[];KARE=34;SORU=24 # soruda halka saniyede 20 adım atar (tbRun, v6.51)
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=KOK));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1]
INIT="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');Object.defineProperty(window,'devicePixelRatio',{get:()=>3});" # sayaç adım sıklığını piksel yoğunluğuna göre seçer (tbRun): telefonunki
BASLA="m4=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=m4;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const a=document.querySelector('.arp button:not(.al)');a&&a.click();const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},900)}"
# maçı istenen ana getirir: kalelerin canı, tur, sıra
KUR="""([hp,tur,sira])=>{GID++;try{stopSel()}catch(e){}clearInterval(window.QI);try{stopTick()}catch(e){}document.querySelectorAll('.ovl,.jsel,.cfm,.atm,.atr,.fta').forEach(e=>e.remove());$('q').style.display='none';odakSil();
 const P=M4?2:3,f=M4?[9,4]:[9,4,11];RG.forEach((r,i)=>{r.o=i%P;r.cap=false;r.v=200;r.hz=0});f.forEach((k,p)=>{RG[k].o=p;RG[k].cap=true;RG[k].v=1000;RG[k].hp=hp});
 ph='war';round=tur;ord=sira;oi=0;busy=false;elim=OWN().map(()=>false);renderOrd();draw();clr();step()}"""
SOR="()=>getComputedStyle($('q')).display!='none'&&!!document.querySelector('#q .sq-c,#q .sq-k')"
# 2 sn'den uzun sürecek, adımlı olmayan, görünen animasyonlar
AKICI="""()=>{const R={};for(const a of document.getAnimations()){if(a.playState!='running'||!a.effect||!a.effect.target)continue;const t=a.effect.getComputedTiming(),k=t.endTime-(a.currentTime||0);if(!(k>2000))continue;
 const F=a.effect.getKeyframes(),ad=x=>/^steps?\\b|^step-/.test(x||'');if(ad(t.easing)||F.length<2||F.slice(0,-1).every(x=>ad(x.easing)||x.easing==='step-end'))continue;
 const e=a.effect.target,r=e.getBoundingClientRect();if(r.right<=0||r.left>=innerWidth||r.bottom<=0||r.top>=innerHeight)continue;
 const n=(a.animationName||a.transitionProperty||'animate')+' '+(e.id?'#'+e.id:String(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className||e.tagName).slice(0,40))+(a.effect.pseudoElement||'');R[n]=(R[n]||0)+1}return R}"""
DURUK="()=>document.querySelectorAll('#q .pfa').length>0&&!document.getAnimations().some(a=>a.playState=='running'&&a.effect&&a.effect.target&&a.effect.target.matches('#q .pfa,#ord .pfa'))"
def bak(ok,ad,ek=''):
    print('%s  %s%s'%('TAMAM' if ok else 'HATA ',ad,'  '+str(ek) if ek!='' else ''),flush=True)
    if not ok:HATA.append(ad)
class Mac:
    def __init__(o,b,m4=False,w=932,h=430):
        o.b=b;o.m4=m4;c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=True,service_workers='block');o.g=g=c.new_page();o.c=c;o.er=[]
        g.on('pageerror',lambda e:o.er.append(str(e)[:200]));c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());g.add_init_script(INIT);g.goto(U);g.wait_for_timeout(2500)
        # en ağır hâl: bütün rakiplerin çerçevesi hareketli (soru ekranında ve sıra şeridinde durmalı, v6.50)
        g.evaluate("()=>RK.forEach((r,i)=>r.fr=i%2?'gok':'anka')");g.evaluate(BASLA,m4);o.bek("()=>!!document.querySelector('.jsel')",12000);g.wait_for_timeout(1500)
        o.cd=b.new_browser_cdp_session();o.ev=[];o.bit=[];o.cd.on('Tracing.dataCollected',lambda e:o.ev.extend(e['value']));o.cd.on('Tracing.tracingComplete',lambda e:o.bit.append(1))
    def bek(o,js,ms=20000):
        t=time.time()
        while time.time()-t<ms/1000:
            if o.g.evaluate(js):return True
            o.g.wait_for_timeout(120)
        return False
    def kur(o,hp,tur,rakip=False):o.g.evaluate(KUR,[hp,tur,([1,2,3,0] if rakip else [0,1,2,3]) if o.m4 else ([1,2,0] if rakip else [0,1,2])])
    def secim(o):return o.bek("()=>!!document.querySelector('#svg .can')&&!document.querySelector('.ovl')")
    def saldir(o):
        o.g.evaluate("()=>{const r=[...document.querySelectorAll('#svg .can')];r[r.length>>1].dispatchEvent(new MouseEvent('click',{bubbles:true}))}");return o.bek(SOR)
    def kare(o,sn=2):
        o.ev.clear();o.bit.clear();o.cd.send('Tracing.start',{'traceConfig':{'includedCategories':['viz'],'excludedCategories':['*']},'transferMode':'ReportEvents'});o.g.wait_for_timeout(sn*1000);o.cd.send('Tracing.end')
        for _ in range(200):
            if o.bit:break
            o.g.wait_for_timeout(50)
        return sum(e['name']=='DirectRenderer::DrawFrame' for e in o.ev)/sn
    # soru ve bekleme anlarında birkaç ölçümün en küçüğü: araya giren kısa bir olay (cevap işareti, kare sayan bekçi) sonucu bozmasın
    def durgun(o,en):
        k=99
        for _ in range(4):
            k=min(k,o.kare())
            if k<=en:break
        return k
    def olc(o,ad,geldi,bekle,en=KARE):
        if not geldi:return bak(False,ad,'bu ana gelinemedi')
        o.g.wait_for_timeout(bekle);a=o.g.evaluate(AKICI);k=o.kare() if en==KARE or en>=30 else o.durgun(en);a={**a,**o.g.evaluate(AKICI)};bak(not a and k<=en,ad,'%.0f kare/sn%s'%(k,' | sürekli akıcı: '+', '.join(list(a)[:8]) if a else ''))
    def son(o,ad):bak(not o.er,ad+': sayfa hatası yok',o.er[:2] or '');o.c.close()
def p1(b):
    m=Mac(b);m.kur(3,2);m.olc('bölge seçimi',m.secim(),6500);ok=m.saldir();m.g.wait_for_timeout(900);bak(ok and m.g.evaluate(DURUK),'soruda ve sıra şeridinde küçük resimlerin çerçevesi durur');m.olc('soru',ok,3600,SORU);m.olc('sorunun son saniyeleri',m.bek("()=>!!document.querySelector('#q .tm.lo')",15000),400,30);m.kur(1,2);m.olc('yaralı kaleyle seçim',m.secim(),6500,36);m.olc('seçimin son saniyeleri',m.bek("()=>!!document.querySelector('#st.lo')",12000),400,38);m.son('1')
def p2(b):
    m=Mac(b);m.kur(1,6);m.olc('son tur seçimi',m.secim(),6500);m.kur(3,2,True);m.olc('rakibin sorusu',m.bek("()=>getComputedStyle($('q')).display!='none'&&!!document.querySelector('#q .sq-cs')"),1700)
    m.g.evaluate("()=>{GID++;try{stopSel()}catch(e){}clearInterval(window.QI);$('q').style.display='none';document.querySelectorAll('.ovl').forEach(e=>e.remove());ph='over';showEnd(0,SC(0))}")
    m.olc('maç sonu, 15 sn sonra',m.bek("()=>!!document.querySelector('.ovl.end,.ovl .msn,.msnk')",6000),15000,5);m.son('2')
def p3(b):
    m=Mac(b,True);m.kur(2,2);m.olc('2v2 bölge seçimi',m.secim(),6500);m.olc('2v2 soru',m.saldir(),4500,SORU);m.kur(1,6);m.olc('2v2 son tur seçimi',m.secim(),6500);m.son('3')
KT={"altin":("a-nef pr","sultan"),"kutup":("a-nef dn","kutup"),"firtina":("a-sim dn","firtina"),"deniz":("d2 dr","okyanus"),"gece":("a-par dr","ay"),"col":("a-nef dr","firavun"),"demir":("a-ate up","demir"),"ejder":("a-ate up","ejder"),"fetih":("fl up","fatih"),"anka":("a-nef up","anka"),"":("","gok"),"-":("","ates")}
def p4(b):
    m=Mac(b);g=m.g;m.kur(3,2);m.secim();g.wait_for_timeout(2500);g.evaluate("()=>{GID++;try{stopSel()}catch(e){}document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove())}");L=list(KT.items())
    for i in range(0,len(L),3):
        # üç plakaya üç set: kart, çerçeve ve unvan; plakalar "sırası gelmiş" durumda
        g.evaluate("""L=>{[...document.getElementById('bar').children].forEach((e,k)=>{e.querySelectorAll('.kt').forEach(x=>x.remove());e.classList.remove('act');if(!L[k])return;const[n,[c,f]]=L[k];if(c){const s=document.createElement('span');s.className='kt kt-'+n+' '+c+' on';e.prepend(s);e.classList.add('hk')}
          const p=e.querySelector('.pfa');if(p)p.className='pfa fr-'+f;void e.offsetWidth;e.classList.add('act')})}""",L[i:i+3])
        m.olc('plaka: '+', '.join((k if len(k)>1 else v[1]) for k,v in L[i:i+3]),True,8000)
    ort="()=>document.documentElement.classList.contains('ort')";bak(g.evaluate(ort),'telefonda haritanın altındaki deniz durur');m.son('4')
    m=Mac(b,False,1366,1024);m.g.wait_for_timeout(1500);bak(not m.g.evaluate(ort) and m.g.evaluate("()=>getComputedStyle(document.body,'::before').top.startsWith('-')||parseFloat(getComputedStyle(document.body,'::before').top)<innerHeight/2"),'geniş tablette kenarda görünen deniz çizilir');m.kur(3,2);m.olc('tablette bölge seçimi, deniz görünürken',m.secim(),6500);m.son('4, tablet')
class Sayfa(Mac):
    # maça girmeden açılan sayfa: menü, Seri, eşleşme
    def __init__(o,b):
        c=b.new_context(viewport={'width':932,'height':430},device_scale_factor=1,has_touch=True,service_workers='block');o.g=g=c.new_page();o.c=c;o.er=[]
        g.on('pageerror',lambda e:o.er.append(str(e)[:200]));c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort());g.add_init_script(INIT);g.goto(U);g.wait_for_timeout(2500)
        o.cd=b.new_browser_cdp_session();o.ev=[];o.bit=[];o.cd.on('Tracing.dataCollected',lambda e:o.ev.extend(e['value']));o.cd.on('Tracing.tracingComplete',lambda e:o.bit.append(1))
def p5(b):
    # menüdeki parıltı 4 kez oynayıp biter (~20 sn); düğmeye gerçekten basılır
    m=Sayfa(b);g=m.g;m.olc('ana menü, canlı arka planla, 20 sn dokunulmayınca',True,20500,34);g.evaluate("()=>[...document.querySelectorAll('#menu .mi')].find(x=>/^\\s*Seri/.test(x.innerText)).click()")
    m.olc('Seri sorusu',m.bek("()=>!!document.querySelector('.srl .sq-c')"),2500,15);m.olc('Seri sonucu',m.bek("()=>!!document.querySelector('.srl .sre')"),1500,3)
    g.evaluate("()=>document.querySelector('.srl .sg2').click()");g.wait_for_timeout(600);bak(g.evaluate("()=>{const m=$('menu');return !document.querySelector('.srl')&&getComputedStyle(m).visibility=='visible'&&m.getAnimations({subtree:true}).some(a=>a.playState=='running')}"),'Seri kapanınca menü geri gelir ve canlanır')
    g.wait_for_timeout(1500);g.evaluate("()=>[...document.querySelectorAll('#menu .mi')].find(x=>/^\\s*Eğitim/.test(x.innerText)).click()");m.olc('eğitim, komutan beklerken',m.bek("()=>!!document.querySelector('.eg-p.on')",15000),17000,35);g.evaluate("()=>document.querySelector('.eg-a').click()");m.bek("()=>!document.body.matches('.egm,.tutm')&&$('menu').style.display=='flex'",9000)
    F=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'online-testi.py'),encoding='utf-8').read();g.evaluate(F.split('MOCK = r"""')[1].split('"""')[0],['u-ev','Ali',{'u-ev':'Ali'}]);g.evaluate("()=>OLH.open()")
    ok=m.bek("()=>!!document.querySelector('#menu [data-a=\"q3\"]')",9000);g.evaluate("()=>document.querySelector('#menu [data-a=\"q3\"]').click()");ok=ok and m.bek("()=>!!document.querySelector('.san-b i')",9000)
    # satın alınan hareketli çerçeveyle beklerken
    n=g.evaluate("()=>{const L=[...document.querySelectorAll('.san .pfa')];L.forEach(e=>e.className='pfa fr-anka');return L.length}");m.olc('rakip arama, hareketli çerçeveyle',ok and n>0,2500,35);m.son('5')
    m=Mac(b);m.kur(3,2);ok=m.secim();m.g.wait_for_timeout(3500);m.g.evaluate("()=>document.body.appendChild(Object.assign(document.createElement('div'),{className:'wtb',textContent:'⏳ Emre soruyu yanıtlıyor'}))");m.olc('online maçta bekleme yazısı',ok,2500)
    ok=m.saldir();m.g.wait_for_timeout(1200);bak(ok and m.g.evaluate("()=>{const c=getComputedStyle(document.querySelector('.wtb'));return !document.querySelector('#q.qth')||c.opacity=='0'&&c.animationName=='none'}"),'soru açıkken bekleme yazısı gizli ve durgun');m.son('5, online yazısı')
ADIM="""([s,ms])=>new Promise(r=>{let n=0,k=0,o=null;const t0=performance.now(),f=()=>{const e=document.querySelector(s);if(!e)return r([-1,0]);const v=getComputedStyle(e).transform;if(o!==null&&v!==o)n++;o=v;k++;const d=performance.now()-t0;d<ms?requestAnimationFrame(f):r([n*1000/d,k*1000/d])};requestAnimationFrame(f)})"""
DUMAN="""ms=>new Promise(r=>{let n=0;const t0=performance.now(),P=CanvasRenderingContext2D.prototype,o=P.clearRect;P.clearRect=function(...a){if(this.canvas.classList.contains('smk'))n++;return o.apply(this,a)};let k=0;const f=()=>{k++;if(performance.now()-t0<ms)return requestAnimationFrame(f);P.clearRect=o;const d=performance.now()-t0;r([n*1000/d,k*1000/d])};requestAnimationFrame(f)})"""
def p6(b):
    for ad,k in(('telefon',dict(viewport={'width':932,'height':430},has_touch=True)),('bilgisayar',dict(viewport={'width':1280,'height':640}))):
        class B:# aynı maç, bu cihazda
            def new_context(s,**z):return b.new_context(device_scale_factor=1,service_workers='block',**k)
            def new_browser_cdp_session(s):return b.new_browser_cdp_session()
        m=Mac(B());g=m.g;yv=[0]
        def ol(v,h):return 18<=v<=23 if ad=='telefon' else 18<=v<=31 if yv[0] else v>=.8*h # geniş ekranda halka büyüktür, adımı 30'a çıkar (tbRun)
        def hiz(x):# yavaş ekran bekçisinin kararını (lite2) test verir
            yv[0]=x;g.evaluate("x=>{window.__fpsGuard=()=>{};document.body.classList.toggle('lite2',!!x)}",x)
        def bir(ek=''):
            m.kur(3,2);ok=m.secim();g.evaluate("()=>{RG.find(r=>r.cap&&r.o==0).hp=1;smkDraw()}");g.wait_for_timeout(2500);v,h=g.evaluate(ADIM,['#st .trk i',1500]);bak(ok and ol(v,h),ad+ek+': seçim çubuğu','%.0f adım/sn, ekran %.0f'%(v,h));n=g.evaluate("()=>document.querySelectorAll('.smk').length");d,h=g.evaluate(DUMAN,1500);bak(n==1 and ol(d,h),ad+ek+': yaralı kalenin dumanı','%.0f çizim/sn, ekran %.0f'%(d,h))
            ok=m.saldir();g.wait_for_timeout(1500);v,h=g.evaluate(ADIM,['#tf s:last-child u',1200]);bak(ok and ol(v,h),ad+ek+': soru halkası','%.0f adım/sn, ekran %.0f'%(v,h))
        hiz(0);bir()
        if ad=='bilgisayar':hiz(1);bir(', yavaş ekranda')
        m.son('6, '+ad)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for p in PAR:{'1':p1,'2':p2,'3':p3,'4':p4,'5':p5,'6':p6}[p](b)
    b.close()
s.shutdown();print('SONUÇ:','TAMAM' if not HATA else '%d HATA: %s'%(len(HATA),'; '.join(HATA)));sys.exit(1 if HATA else 0)
