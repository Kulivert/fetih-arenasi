# Harita işaretleri (v7.20): saldırı, bölge seçme, onarma, fetih, savunma. Üç boyutlu resimler gelir, takım rengine boyanır, oyuncu panellerini örtmez, süresinde kalkar.
# Kullanım: python3 -I tests/isaret-testi.py   (~50 sn)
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
KUR="""m4=>{document.querySelectorAll('.ovl,.updo').forEach(e=>e.remove());$('menu').style.display='none';M4REQ=m4;TUT.on=false;start();GID++;document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';clearInterval(window.QI);stopSel();
 RG.forEach((r,i)=>{r.o=i%(m4?4:3);r.cap=false;r.v=400});ph='war';round=2;turn=0;draw();$('ord').style.cssText+=';display:flex!important'}"""
SR="()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))"
def sayfa(b,en,boy,yok=False):
    c=b.new_context(viewport={'width':en,'height':boy},service_workers='block');g=c.new_page();H=[];g.on('pageerror',lambda e:H.append(str(e)))
    g.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6}',content_type='application/json') if 'version.json' in r.request.url else r.abort() if yok and 'isaret.js' in r.request.url or '127.0.0.1' not in r.request.url else r.continue_())
    g.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tk7','1');localStorage.setItem('fa_gqs','1')")
    g.goto(U);g.wait_for_function("()=>document.querySelector('#menu.mm .mi[data-k=new]')",timeout=30000);return g,H
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--mute-audio'])
    for en,boy,m4 in((844,390,False),(667,375,True),(1280,720,False)):
        ad='%dx%d%s'%(en,boy,' 2v2' if m4 else '');g,H=sayfa(b,en,boy);g.evaluate("()=>macVeri()");g.wait_for_function("()=>!!ISG",timeout=15000);g.evaluate(KUR,m4);g.wait_for_timeout(1200)
        # en üstteki bölgede bütün işaretler, son duruşlarında
        O=g.evaluate("""()=>{const k=RG.map((r,i)=>[scr(i)[1],i]).sort((a,b)=>a[0]-b[0])[0][1],alt=Math.max(...[...document.querySelectorAll('#bar .sc')].map(e=>e.getBoundingClientRect().bottom)),O={},boya=(c,k)=>{const q=document.createElement('canvas');q.width=c.width;q.height=c.height;const X=q.getContext('2d');X.drawImage(ISG[k+'_b'],0,0);const m=X.getImageData(0,0,q.width,q.height).data,D=c.getContext('2d').getImageData(0,0,q.width,q.height).data,T=[0,0,0];let n=0;for(let i=0;i<m.length;i+=4)if(m[i+3]>240&&D[i+3]>240){n++;for(let j=0;j<3;j++)T[j]+=D[i+j]}return T.map(x=>x/n)},yeni=(f,q)=>{f();return[...document.querySelectorAll(q)].pop()},
          olc=(e,ms,s)=>{const G=e.getAnimations({subtree:true});G.forEach(a=>{a.pause();a.currentTime=ms});const x=e.querySelector(s),r=x.getBoundingClientRect(),c=x.querySelector('canvas'),h=c?boya(c,x.className=='is-sn fl'?'flama':x.className=='is-sn'?'sancak':x.className=='is-kc'?'kilic':x.className=='is-ck'?'cekic':'kalkan'):0;Element.prototype.remove.call(e);return{ust:r.top,alt,boy:r.height,renk:h}};
          ph='exp';O.bayrak=olc(yeni(()=>atkMark(0,k,()=>{},'🚩'),'.atm'),1500,'.is-sn');O.fetih=olc(yeni(()=>fetihAn(k),'.fta'),900,'.is-sn');O.savun=olc(yeni(()=>savunAn(k),'.fta.sv'),900,'.is-kk');O.kilic=olc(yeni(()=>atkMark(0,k,()=>{}),'.atm'),1600,'.is-kc');O.onar=olc(yeni(()=>atkMark(0,k,()=>{},'O'),'.atm'),1100,'.is-ck');O.cv=cv(COL[0]);return O}""")
        for t in('bayrak','fetih','kilic'):bak('%s: %s işareti oyuncu panelini örtmüyor'%(ad,t),O[t]['ust']>=O[t]['alt']-9,O[t])
        bak(ad+': kalkan ve çekiç paneli en çok kenarından örtüyor',all(O[t]['ust']>=O[t]['alt']-12 for t in('savun','onar')),O)
        bak(ad+': işaretler okunacak boyda',all(O[t]['boy']>=34 for t in('bayrak','fetih','savun','kilic','onar')),O)
        R=[int(O['cv'][i:i+2],16) for i in(1,3,5)] if O['cv'][0]=='#' else [int(float(x)) for x in O['cv'][O['cv'].index('(')+1:-1].split(',')[:3]]
        bak(ad+': işaretler oyuncunun renginde',all(O[t]['renk'][:3].index(max(O[t]['renk'][:3]))==R.index(max(R)) for t in('bayrak','fetih','savun','kilic','onar')),[R,O])
        g.wait_for_timeout(2300);n=g.evaluate("()=>document.querySelectorAll('.atm,.atr,.fta').length");bak(ad+': süre dolunca hiçbir işaret kalmıyor',n==0,n);bak(ad+': sayfa hatası yok',not H,H);g.context.close()
    # zamanlama değişmedi, işlem süresinde sürer
    g,H=sayfa(b,844,390);g.evaluate("()=>macVeri()");g.wait_for_function("()=>!!ISG",timeout=15000);g.evaluate(KUR,False);g.wait_for_timeout(900)
    t=g.evaluate("()=>new Promise(r=>{ph='exp';const a=performance.now();atkMark(0,5,()=>r(performance.now()-a),'🚩')})");bak('işaretten sonra oyun 1,7 saniyede sürüyor',1650<t<2300,t)
    s=g.evaluate("()=>{const e=isr('kilic','#2da44e'),F=new Set;document.body.appendChild(e);for(const k of['bayrak','cekic','dik','kalkan'])e.appendChild(isr(k,'#2da44e'));e.getAnimations({subtree:true}).forEach(a=>a.effect.getKeyframes().forEach(q=>Object.keys(q).forEach(x=>F.add(x))));e.remove();return[...F].filter(x=>!['offset','easing','composite','computedOffset','transform','opacity'].includes(x))}")
    bak('yalnızca ekran kartında oynayan özellikler hareket ediyor',not s,s);g.context.close()
    # resim inmezse eski düz işaret çıkar, oyun sürer
    g,H=sayfa(b,844,390,True);g.evaluate("()=>{macVeri()}");g.evaluate(KUR,False);g.wait_for_timeout(900)
    r=g.evaluate("()=>new Promise(r=>{ph='exp';let n;atkMark(0,5,()=>r(n));n=[!!ISG,document.querySelectorAll('.atm svg').length];fetihAn(5);savunAn(5)})");bak('resim inmezse düz işaret çıkıyor ve oyun sürüyor',r==[False,1] and not H,[r,H]);b.close()
print('SONUÇ:','TAMAM' if not HT else '%d HATA'%HT);sys.exit(bool(HT))
