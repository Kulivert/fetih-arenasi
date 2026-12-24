# site kopyası, girişli hesap, gerçek fare/dokunma: /oyna/ -> pencereler -> 3 Kişilik -> seçim -> maç. python3 -I site3.py SİTE_KÖKÜ ŞABLON GxY
import sys,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
O=m.Ortam(sys.argv[1],sys.argv[2]);O.url=O.url.replace('/index.html','/oyna/');vw,vh=map(int,sys.argv[3].split('x'))
I="window.__v=[];document.addEventListener('securitypolicyviolation',e=>__v.push(e.violatedDirective+' '+e.blockedURI+' '+e.lineNumber));"
BUL="""([sec,yazi])=>{const L=[...document.querySelectorAll(sec)].filter(x=>x.offsetParent&&x.getBoundingClientRect().width>4&&(!yazi||x.innerText.replace(/\\s+/g,' ').includes(yazi)));const x=L[L.length-1];if(!x)return null;const r=x.getBoundingClientRect(),X=r.left+r.width/2,Y=r.top+r.height/2,e=document.elementFromPoint(X,Y);return{X,Y,ad:x.innerText.replace(/\\s+/g,' ').slice(0,30),ust:!!e&&(x.contains(e)||e.contains(x)),e:e&&(e.className||e.tagName)}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':vw,'height':vh},has_touch=vw<1000);V=[]
    g=O.sayfa(c,m.UID(31),init=I,bekle=7000);g.on('console',lambda k:V.append(k.text[:200]) if 'Refused' in k.text or 'Content Sec' in k.text else None);f=[x for x in g.frames if '/oyun/' in x.url][0]
    R=g.evaluate("()=>{const f=document.getElementById('o');if(!f)return{l:0,t:0,w:innerWidth,h:innerHeight,iw:innerWidth,ih:innerHeight,zoom:1,tr:'',k:'doğrudan '+location.pathname};const r=f.getBoundingClientRect();return{l:r.left,t:r.top,w:r.width,h:r.height,iw:f.contentWindow.innerWidth,ih:f.contentWindow.innerHeight,zoom:f.style.zoom,tr:f.style.transform,k:window.__faKeskin}}");kx,ky=R['w']/R['iw'],R['h']/R['ih'];print(vw,vh,'çerçeve',{k:(round(v,2) if isinstance(v,float) else v) for k,v in R.items()},'oran',round(kx,3),round(ky,3))
    def bas(sec,yazi=''):
        q=f.evaluate(BUL,[sec,yazi])
        if not q:return None
        x,y=R['l']+q['X']*kx,R['t']+q['Y']*ky
        if vw<1000:g.touchscreen.tap(x,y)
        else:g.mouse.click(x,y)
        g.wait_for_timeout(1300);print('  basıldı:',q['ad'],'| üstte mi',q['ust'],'' if q['ust'] else q['e']);return q
    for _ in range(6):
        if not f.evaluate("()=>[...document.querySelectorAll('.cfm,.ovl')].some(x=>x.offsetParent||getComputedStyle(x).position==='fixed')"):break
        nw=f.evaluate("()=>!!document.querySelector('.ovl')")
        if not (bas('.ovl button','') if nw else bas('.cfm button','Sonra')):break
    g.screenshot(path='sm_%d.png'%vw);a=bas('#menu button','3 Kişilik');g.wait_for_timeout(700);t=f.evaluate("()=>[...document.querySelectorAll('#menu button')].filter(x=>x.offsetParent).map(x=>x.innerText.replace(/\\s+/g,' ').slice(0,22))");print('  seçim ekranı:',t);g.screenshot(path='ss_%d.png'%vw)
    bas('#menu button','OYNA');g.wait_for_timeout(2500)
    for _ in range(4):
        if f.evaluate("()=>!!(typeof ph!=='undefined'&&ph)"):break
        t=f.evaluate("()=>[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&!x.closest('#bar')).map(x=>x.innerText.replace(/\\s+/g,' ').slice(0,22))");print('  ekran:',t[:14])
        y=[k for k in('Maça Başla','Savaşı Başlat','Başlat','Başla','Oyna','Devam') if any(x.startswith(k) or x==k for x in t)]
        if not y or not bas('button',y[0]):break
        g.wait_for_timeout(1800)
    g.wait_for_timeout(7000);g.screenshot(path='sx_%d.png'%vw);print('  maç',f.evaluate("()=>[ph,round,document.body.className.slice(0,40),OL.on]"),'| ihlal',f.evaluate('()=>__v'),V[:2],'| hata',g.hata);b.close()
O.kapat()
