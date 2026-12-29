# Maç haritasının görünüşü (v7.13): kar nerede durur, komşu adları ve pusula ekranda nasıl kalır, şehir ışıkları ne zaman yanar.
# Kullanım: python3 -I tests/harita-testi.py [1 2 3 4]   (parçalar yan yana çalışabilir, ~40 sn)
import sys,os,re,functools,http.server,threading,json,math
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
# komşu adlarının yeri harita.py'den okunur: (ad, x, y, yazı boyu, açı, harf arası)
ADL=[(a,*map(float,k.split(','))) for a,k in re.findall(r"\('([A-ZİÜ ]+)',([-\d.,]+)\)",re.search(r'ul=\[(.*?)\]\n',open(KOK+'/tools/harita/harita.py',encoding='utf-8').read())[1])]
ULK=json.load(open(KOK+'/tests/ulke-sinirlari.json',encoding='utf-8')) # Natural Earth (kamu malı) sınırlarının sade hâli, harita biriminde
def cerceve(a,x,y,s,r,ls):  # yazının çevresindeki noktalar
    w=len(a)*.68*s+(len(a)-1)*ls;c,n=math.cos(math.radians(r)),math.sin(math.radians(r));return[(x+u*c-v*n,y+u*n+v*c) for v in(-.36*s,.36*s) for u in[w*(i/24-.5) for i in range(25)]]
def icinde(P,x,y):
    o=False
    for(a,b),(c,e)in zip(P,P[1:]+P[:1]):
        if(b>y)!=(e>y) and x<(c-a)*(y-b)/(e-b)+a:o=not o
    return o
def sayfa(b,en,boy,cep=0):
    c=b.new_context(viewport={'width':en,'height':boy},has_touch=True,service_workers='block');g=c.new_page()
    g.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6}',content_type='application/json') if 'version.json' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tk7','1');localStorage.setItem('fa_gqs','1')")
    g.goto(U);g.wait_for_function("()=>document.querySelector('#menu.mm .mi[data-k=new]')&&document.querySelector('#ter image')",timeout=30000)
    if cep:c.new_cdp_session(g).send('Emulation.setSafeAreaInsetsOverride',{'insets':{'left':59,'leftMax':59,'right':59,'rightMax':59,'bottom':21,'bottomMax':21,'top':0,'topMax':0}})
    return g
def mac(g,m4,saat=12):
    g.evaluate("h=>{const n=gkGun(Date.now());GKS=n.b+h*36e5-Date.now()}",saat)
    g.evaluate("m=>{document.querySelectorAll('.ovl').forEach(e=>e.remove());M4REQ=m;M4ON=false;$('menu').style.display='none';DF=1;start()}",m4)
    for _ in range(40):
        if g.evaluate("()=>{const r=$('jrnd'),a=$('jgo');if(M4&&ARMA[0]<0){const q=document.querySelectorAll('.arp button')[4];q&&q.click()}if(r)r.click();if(a)a.click();return RG.filter(r=>r.cap).length>=(M4?4:3)&&!document.querySelector('.jsel')&&document.querySelectorAll('#bar .sc').length>=(M4?4:3)}"):break
        g.wait_for_timeout(300)
    g.wait_for_timeout(3000);g.evaluate("()=>{window.__pause&&__pause();document.querySelectorAll('.ovl').forEach(e=>e.remove());$('q').style.display='none';document.body.classList.remove('qo');ph='war';round=2;turn=0;draw();glow()}");g.wait_for_timeout(700)
R="r=>[r.left,r.top,r.right,r.bottom].map(Math.round)"
def yerler(g):  # ad kutuları, sıra şeridi, pusula, maçtaki kar şeritlerinin sayısı (ekran pikseli)
    K=[(a,x-(len(a)*.66*s+(len(a)-1)*ls)/2,y-s*.72,len(a)*.66*s+(len(a)-1)*ls,s*.72) for a,x,y,s,r,ls in ADL]
    return g.evaluate("""K=>{const R=%s,E=(x,y,w,h)=>{const e=document.createElementNS('http://www.w3.org/2000/svg','rect');for(const[k,v]of Object.entries({x,y,width:w,height:h,fill:'none'}))e.setAttribute(k,v);$('ter').appendChild(e);const q=R(e.getBoundingClientRect());e.remove();return q},P=document.querySelector('#ter .pus');
      return{ad:Object.fromEntries(K.map(([a,...k])=>[a,E(...k)])),ord:R($('ord').getBoundingClientRect()),pus:P&&getComputedStyle(P).visibility=='visible'?R(P.getBoundingClientRect()):null,ek:[innerWidth,innerHeight],
      kar:document.querySelectorAll('#top .krs,#bar .krs,#go .krs,#ord .krs,#tkp .krs').length+[...document.querySelectorAll('#tkp,#ord .rd')].filter(e=>/url/.test(getComputedStyle(e,'::after').backgroundImage)).length}}"""%R,K)
def p1(b):  # katmanların kendisi
    g=sayfa(b,932,430)
    r=g.evaluate("""async ADL=>{const oku=async(h)=>{const i=new Image();i.src=h;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);return{w:c.width,h:c.height,d:x.getImageData(0,0,c.width,c.height).data}};
      const I=document.querySelectorAll('#ter>image'),k=await oku(KAB.getAttribute('href')),t=await oku(I[1].getAttribute('href')),c=await oku(I[0].getAttribute('href')),p=(m,x0,y0,W,H,x,y)=>{const i=Math.round((x-x0)/W*m.w),j=Math.round((y-y0)/H*m.h),o=[0,0,0,0];let n=0;for(let a=-2;a<3;a++)for(let b=-2;b<3;b++){const q=((j+b)*m.w+i+a)*4;for(let z=0;z<4;z++)o[z]+=m.d[q+z];n++}return o.map(v=>Math.round(v/n))};
      let ken=0,dis=0,kar=0,kr=0;for(let y=0;y<k.h;y++)for(let x=0;x<k.w;x++){const q=(y*k.w+x)*4,A=k.d[q+3];if((!x||!y||x==k.w-1||y==k.h-1)&&A>ken)ken=A;const T=t.d[(Math.min(t.h-1,Math.round(y/k.h*t.h))*t.w+Math.min(t.w-1,Math.round(x/k.w*t.w)))*4+3];if(T>200)kr++;const K=A>110&&k.d[q]+k.d[q+1]+k.d[q+2]>555;if(K){if(T<40)dis++;else kar++}}
      const Kb=(x,y)=>p(k,-20,-16,1040,456,x,y),C=(x,y)=>p(c,-240,-360,1480,920,x,y);return{su:ADL.map(([a,N])=>[a,N.filter(([x,y])=>{const v=C(x,y);return v[2]-v[0]>45}).length]),ken,dis,oran:kar/kr*100,dag:{'Ağrı':Kb(931,170),'Erciyes':Kb(510,241),'Kaçkar':Kb(781,99),'Cilo':Kb(916,304)},alcak:{'Rodos':Kb(154,381),'Van Gölü':Kb(864,237),'Karacadağ':Kb(718,291),'Konya Ovası':Kb(420,280),'Harran':Kb(690,330)},sinir:{'Bulgaristan':C(85,29.4),'Gürcistan':C(845,55)}}}""",[[k[0],cerceve(*k)] for k in ADL])
    bak('kar katmanı kenarda kesilmiyor',r['ken']<8,r['ken']);bak('kar Türkiye dışına taşmıyor',r['dis']<40,r['dis']);bak('kar ölçülü: Türkiye topraklarının yüzde 4-9 arası',4<r['oran']<9,r['oran'])
    for a,v in r['dag'].items():bak(a+' karlı',v[3]>110 and sum(v[:3])>450,v)
    for a,v in r['alcak'].items():bak(a+' karsız',not(v[3]>70 and sum(v[:3])>450),v)
    for a,v in r['sinir'].items():bak(a+' sınırında arada deniz görünmüyor',v[2]-v[0]<25,v)
    # her ülke adı kendi sınırlarının içinde, denize ve komşuya taşmaz (v7.15, kullanıcı istedi)
    su=dict(r['su']);bak('beklenen ülkelerin hepsinin adı var',set(ULK)==set(k[0] for k in ADL),set(ULK)^set(k[0] for k in ADL))
    for k in ADL:
        n=[p for p in cerceve(*k) if not icinde(ULK[k[0]],*p)] if k[0] in ULK else[0];bak(k[0]+' yazısı kendi ülkesinin içinde',not n and not su[k[0]],(len(n),n[:2],'denizde',su[k[0]]))
    bak("Kıbrıs'ı ayıran çizgi haritada",g.evaluate("()=>[...document.querySelectorAll('#ter path[stroke-dasharray]')].some(e=>{const q=e.getBBox();return q.x>375&&q.x<385&&q.width>55&&q.width<70&&q.y>435&&q.height<15})"))
    g.context.close()
def telefon(b,m4):
    for en,boy,cep in((932,430,1),(844,390,1),(667,375,0)):
        g=sayfa(b,en,boy,cep);mac(g,m4);r=yerler(g);ad='%dx%d%s'%(en,boy,' 2v2' if m4 else '');o=r['ord']
        for a in('SURİYE','IRAK'):
            k=r['ad'][a];bak('%s: %s yazısı bütünüyle görünüyor'%(ad,a),k[2]<=o[0]+2 or k[3]<=o[1]-2,(k,o))
        bak(ad+': pusula yarım kalmıyor',not r['pus'] or(r['pus'][3]<=r['ek'][1] and r['pus'][0]>=0),(r['pus'],r['ek']));bak(ad+': kartlarda, menü tuşunda, puan kutusunda ve sıra şeridinde kar yok',r['kar']==0,r['kar']);g.context.close()
def p2(b):telefon(b,False)
def p3(b):telefon(b,True)
def p4(b):  # tablet ve ışıklar
    g=sayfa(b,1180,820);mac(g,False);r=yerler(g);bak('tablette pusula bütün görünüyor',r['pus'] and r['pus'][3]<=820 and r['pus'][0]>=0,r['pus']);k=r['ad']['IRAK'];bak('tablette IRAK ekrana sığıyor',k[2]<=1180,k)
    I="()=>{const e=document.querySelector('#svg .mvk image');return e?+e.getAttribute('opacity'):0}"
    for h,ad,f in((12,'öğlen ışık yok',lambda v:v==0),(17.2,'gün batımında ışık yok',lambda v:v==0),(22,'gece ışıklar tam yanıyor',lambda v:v>.95)):
        g.evaluate("h=>{const n=gkGun(Date.now());GKS=n.b+h*36e5-Date.now();macVakit()}",h);g.wait_for_timeout(2500);v=g.evaluate(I);bak(ad,f(v),v)
    g.context.close()
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--mute-audio'])
        for n in(sys.argv[1:] or '1234'):{'1':p1,'2':p2,'3':p3,'4':p4}[n](b)
        b.close()
    print('SONUÇ:','TAMAM' if not HT else '%d HATA'%HT);sys.exit(HT>0)
