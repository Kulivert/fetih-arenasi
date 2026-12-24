# yeni duraklatma sarmalayıcısının ayrıntılı denemesi: python3 -I dur2.py KÖK
import sys,re,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
K=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430})
    c.route(re.compile('^https://'),lambda r:r.abort());c.add_init_script("window.__pn=performance.now.bind(performance);window.__st=setTimeout.bind(window);window.__dn=Date.now")
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:160]));g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(2500)
    R=g.evaluate("""async()=>{const W=ms=>new Promise(r=>__st(r,ms)),S=[],ok=(ad,k,b)=>S.push([ad,!!k,b]);
    // 1) zamanlayıcı kalan süresi: 600 ms, 200'de dur, 400 bekle, devam -> 400 ms sonra bir kez
    {let t=0,n=0;const a=__pn();setTimeout(()=>{n++;t=__pn()-a},600);await W(200);__pause();await W(400);ok('durunca çalışmaz',n==0,n);__resume();await W(250);ok('erken çalışmaz',n==0,n);await W(300);ok('bir kez çalışır',n==1,n);ok('toplam süre ~1000',Math.abs(t-1000)<60,Math.round(t))}
    // 2) iki kez üst üste duraklatma
    {let t=0,n=0;const a=__pn();setTimeout(()=>{n++;t=__pn()-a},500);await W(100);__pause();await W(100);__resume();await W(100);__pause();await W(100);__resume();await W(450);ok('iki duraklama toplam ~700',n==1&&Math.abs(t-700)<70,[n,Math.round(t)])}
    // 3) aralıklı: 200 ms, 300. ms'de dur (faz 100), 250 bekle, devam -> 100 ms sonra, sonra 200'er
    {const L=[];const a=__pn();const I=setInterval(()=>L.push(Math.round(__pn()-a)),200);await W(300);__pause();const p=__pn()-a;await W(250);__resume();const r=__pn()-a;await W(560);clearInterval(I);const n=L.length;const d=L.filter(x=>x>r).map(x=>x-r);ok('faz korunur',Math.abs(d[0]-(200-(p-200)))<45,[Math.round(p),d]);ok('aralık sürer',d.length>=2&&Math.abs(d[1]-d[0]-200)<45,d);await W(450);ok('temizlenince durur',L.length==n,L.length-n)}
    // 4) aralıklı zamanlayıcı ilk ara vuruşta kendini temizler
    {let n=0;const I=setInterval(()=>{n++;clearInterval(I)},300);await W(100);__pause();await W(100);__resume();await W(900);ok('ara vuruşta temizleme',n==1,n)}
    // 5) duraklatmada temizlenen zamanlayıcı geri gelmez
    {let n=0;const t=setTimeout(()=>n++,300),I=setInterval(()=>n++,300);await W(50);__pause();clearTimeout(t);clearInterval(I);await W(50);__resume();await W(700);ok('duraklatmada temizlenen',n==0,n)}
    // 6) kareler
    {let n=0,y=[];const f=x=>{n++;y.push(x-performance.now());if(n<1e4)q=requestAnimationFrame(f)};let q=requestAnimationFrame(f);await W(200);__pause();const a=n;await W(400);ok('duraklatmada kare yok',n==a,n-a);__resume();await W(200);ok('kareler sürer',n>a+4,n-a);cancelAnimationFrame(q);const b=n;await W(100);ok('kare iptali',n==b,n-b);ok('kare damgası oyun saati',y.every(z=>Math.abs(z)<60),[Math.round(Math.min(...y)),Math.round(Math.max(...y))])}
    {let s=[];requestAnimationFrame(()=>s.push(1));__pause();requestAnimationFrame(()=>s.push(2));const z=requestAnimationFrame(()=>s.push(3));cancelAnimationFrame(z);await W(80);ok('duraklatmada istenen bekler',s.length==0,s);__resume();await W(80);ok('sırayla ve bir kez',s.join()=='1,2',s)}
    {let n=0;let b;requestAnimationFrame(()=>cancelAnimationFrame(b));b=requestAnimationFrame(()=>n++);await W(80);ok('aynı karede iptal',n==0,n)}
    // 7) saatler
    {const d=Date.now()-__dn(),p0=performance.now();__pause();const p1=performance.now();await W(500);ok('oyun saati durur',performance.now()==p1,performance.now()-p1);ok('gerçek saat işler',Math.abs(Date.now()-__dn()-d)<3,Date.now()-__dn()-d);__resume();const p2=performance.now();ok('oyun saati sıçramaz',p2-p1<8,p2-p1)}
    // 8) duraklatmada kurulan zamanlayıcı gerçek zamanla ve bir kez; devamda ikinci kez kurulmaz
    {let n=0,m=0;__pause();setTimeout(()=>n++,120);const I=setInterval(()=>m++,100);await W(250);const n1=n,m1=m;__resume();await W(300);clearInterval(I);const m2=m;await W(300);ok('duraklatmada kurulan bir kez',n1==1&&n==1,[n1,n]);ok('aralığı düzgün',m1==2&&m2-m1==3||Math.abs(m2-5)<=1,[m1,m2]);ok('temizlenince biter',m==m2,m-m2)}
    // 9) uzun aralık (canlı bağlantı) durmaz: yapı üzerinden
    // 10) canlandırmalar
    {const e=document.createElement('div');document.body.appendChild(e);const a=e.animate([{opacity:0},{opacity:1}],{duration:600}),x=document.createElement('div');document.body.appendChild(x);const ax=x.animate([{opacity:0},{opacity:1}],{duration:600,iterations:Infinity});await W(150);__pause();const c0=a.currentTime;await W(300);ok('canlandırma durur',Math.abs(a.currentTime-c0)<34&&a.playState=='paused',[a.playState,Math.round(a.currentTime-c0)]);ax.cancel();x.remove();__resume();await W(120);ok('canlandırma sürer',a.playState=='running'&&a.currentTime>c0,a.playState);ok('iptal edilen geri gelmez',ax.playState=='idle',ax.playState);e.remove()}
    // 11) işlev olmayanlar ve yanlış numaralar
    {window.__zz=0;setTimeout('window.__zz=1',10);await W(60);ok('metinli setTimeout',window.__zz==1,window.__zz);clearTimeout();clearTimeout(null);clearInterval(5);cancelAnimationFrame(undefined);ok('boş temizleme sorunsuz',true,0)}
    return S}""");b.close()
kt=[x for x in R if not x[1]]
for x in R:print('TAMAM' if x[1] else 'HATA ',x[0],x[2])
print('SONUÇ:',len(R)-len(kt),'tamam',len(kt),'hata | sayfa hatası:',er)
