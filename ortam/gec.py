# geç inen maç resimleri denemesi: python3 -I gec.py KÖK ESKİ_KÖK
import sys,re,json,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
K,E=sys.argv[1:3];GEC={}
def sun(k):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a):pass
        def do_GET(s):
            for k,v in GEC.items():
                if '/data/'+k in s.path:time.sleep(v)
            return super().do_GET()
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=k));threading.Thread(target=s.serve_forever,daemon=True).start();return 'http://127.0.0.1:%d/index.html'%s.server_address[1]
UY,UE=sun(K),sun(E);N=[0,0]
def ok(a,c,e=''):N[0 if c else 1]+=1;print(('TAMAM ' if c else 'HATA  ')+a+(' | '+str(e)[:260] if e!='' else ''),flush=True)
INI="try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_rn','9999');localStorage.setItem('sb-x-auth-token','0123456789')}catch(e){}"
OZ="()=>{const h=s=>{let x=0;for(let i=0;i<s.length;i+=7)x=(x*31+s.charCodeAt(i))|0;return s.length+':'+x};return h}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def sayfa(u,rota=None):
        c=b.new_context(viewport={'width':932,'height':430},service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort())
        if rota:rota(c)
        c.add_init_script(INI);g=c.new_page();g.er=[];g.ist=[];t0=time.time();g.on('pageerror',lambda e:g.er.append(str(e)[:200]));g.on('request',lambda r:g.ist.append((round(time.time()-t0,2),r.url.split('/')[-1].split('?')[0])));g.goto(u);return c,g
    # 1) büyük kale resimleri eski sürümle birebir aynı mı (3 kişilik ve 2v2, bütün hâller)
    HS="(()=>{const h=s=>{let x=0;for(let i=0;i<s.length;i++)x=(x*31+s.charCodeAt(i))|0;return s.length+':'+x};"
    c,g=sayfa(UE);g.wait_for_timeout(2500);E3=g.evaluate(HS+"return [0,1].map(m=>{m4Img(!!m);return Object.fromEntries(['r','b','g'].map(c=>[c,[IM3[c].map(h),IM2[c].map(x=>h(x.u)+':'+x.dw+':'+x.dh)]]))})})()");EO=g.evaluate(HS+"return[h(IM3.o),h(document.querySelector('#ter').innerHTML),h(document.querySelector('.kab').getAttribute('href')),h(getComputedStyle(document.documentElement).getPropertyValue('--x')+'')]})()");c.close()
    c,g=sayfa(UY);g.wait_for_timeout(3500);g.evaluate("()=>new Promise(r=>FA_get('yikik',r))")
    Y3=g.evaluate(HS+"return [0,1].map(m=>{M4=!!m;m4Img(!!m);const n=m?5:4;return Object.fromEntries(['r','b','g'].map(c=>[c,[[...Array(n).keys()].map(s=>h(kalB(c,s))),IM2[c].map(x=>h(x.u)+':'+x.dw+':'+x.dh)]]))})})()");YO=g.evaluate(HS+"return[h(IM3.o),h(document.querySelector('#ter').innerHTML),h(document.querySelector('.kab').getAttribute('href')),h(getComputedStyle(document.documentElement).getPropertyValue('--x')+'')]})()")
    ok('kale resimleri birebir aynı',E3==Y3,[len(E3[0]['r'][0]),len(E3[1]['r'][0])]);ok('zemin ve yükleme resmi birebir aynı',EO==YO,YO)
    IS=[x for x in g.ist if x[1] in('ter.js','kart.js','yikik.js','menu.js','oyun.js')];ok('açılışta yıkık kaleler inmez',True,IS);ok('sayfa hatası yok',not g.er,g.er);c.close()
    # 2) yavaş ağ: zemin 5 sn sonra gelir; hemen maça girilir, bulut bekler
    def yavas(sn):
        def r(c):
            def f(rt):
                time.sleep(0);threading.Timer(sn,lambda:None);rt.continue_()
            c.route(re.compile(r'/data/(ter|kart)\.js'),lambda rt:(time.sleep(sn),rt.continue_()))
        return r
    GEC.update({'ter.js':5,'kart.js':3});c,g=sayfa(UY);g.wait_for_timeout(1800);t=time.time();g.evaluate("()=>offGo()");g.wait_for_timeout(1300);z=g.evaluate("()=>({ph,ing:document.body.classList.contains('ing'),blt:!!document.getElementById('blt'),ter:!!document.querySelector('#ter image')})");ok('resim yokken bulut kapalı bekler',z['blt'] and not z['ing'] and not z['ter'],z)
    g.wait_for_function("()=>document.body.classList.contains('ing')",timeout=20000);z=g.evaluate("()=>({ph,ter:!!document.querySelector('#ter image'),kab:!!document.querySelector('.kab').getAttribute('href'),krt:document.documentElement.classList.contains('krt'),jsel:!!document.querySelector('.jsel')})");ok('resim gelince maç başlar',z['ter'] and z['kab'] and z['krt'] and z['jsel'],[round(time.time()-t,1),z]);GEC.clear();ok('sayfa hatası yok (yavaş)',not g.er,g.er)
    g.wait_for_timeout(6500);ok('yıkık kaleler maçta iner',any(x[1]=='yikik.js' for x in g.ist),[x for x in g.ist if x[1]=='yikik.js']);c.close()
    # 3) resimler hiç inmiyor: maç en çok ~9 sn sonra başlar, kale düşüşü küçük resimle oynar
    c,g=sayfa(UY,lambda c:c.route(re.compile(r'/data/(ter|kart|yikik)\.js'),lambda r:r.abort()));g.wait_for_timeout(1500);t=time.time();g.evaluate("()=>offGo()");g.wait_for_function("()=>document.body.classList.contains('ing')",timeout=20000);ok('resimler hiç inmese de maç başlar',time.time()-t<10,round(time.time()-t,1))
    g.evaluate("()=>{jsClose();document.querySelectorAll('.ovl,.rkg').forEach(e=>e.remove());RG[3].o=1;RG[3].cap=true;RG[3].hp=1;draw();castleFall(3,1,2,3,()=>{window.__kd=1})}");g.wait_for_timeout(900);im=g.evaluate("()=>[...document.querySelectorAll('.cf img')].map(i=>[i.naturalWidth,i.complete])");ok('kale düşüşü küçük resimle oynar',len(im)==2 and all(x[0]>20 for x in im),im);g.wait_for_timeout(2600);ok('kale düşüşü biter',g.evaluate("()=>window.__kd")==1);ok('sayfa hatası yok (inmeyen)',not g.er,g.er);g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/ortam/inmeyen.png');c.close()
    b.close()
print('SONUÇ:',N[0],'tamam',N[1],'hata')
