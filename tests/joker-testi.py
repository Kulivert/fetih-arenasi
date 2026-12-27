# Joker seçme ekranı: açıklama hiçbir jokerin üstünü kapatmaz ve yazı yerine sığar (kullanıcı bildirdi, v7.07).
# Kullanım: python3 -I tests/joker-testi.py [2v2|3]   ; --resim KLASÖR ekran görüntüsü bırakır
import sys
RES=sys.argv[sys.argv.index('--resim')+1] if '--resim' in sys.argv else None
SEC=[a for a in sys.argv[1:] if a in('2v2','3')] or ['2v2','3']
P0=__file__.replace('joker-testi','isi-testi');t=open(P0,encoding='utf-8').read();sys.argv=[P0];g={'__name__':'x','__file__':P0};exec(compile(t[:t.index('class Mac:')],'t','exec'),g)
from playwright.sync_api import sync_playwright
HT=0
def bak(ad,ok,ek=''):
    global HT
    if ok:print('TAMAM',ad)
    else:HT+=1;print('HATA ',ad,str(ek)[:600])
OLC="""()=>{const O=[];let n=0;for(const L of[0,1]){if(M4)jinKap();const Y0=document.querySelector('.jsel .jtl').getBoundingClientRect().top;window.WOWN=()=>!!L;OJG=-1;ojInit();jsRefresh();document.querySelectorAll('.jsel .jtl').forEach(t=>{n++;t.querySelector('.jif').click();
 const i=document.querySelector('.jinf'),r=i.getBoundingClientRect(),x=i.querySelector('.jtx'),q=x.getBoundingClientRect(),d=i.querySelector('.jshp'),y=[];
 if(!r.width||!r.height||+getComputedStyle(i).opacity<.1&&!i.classList.contains('on'))y.push('görünmüyor');
 for(const[ad,k]of[['açıklama',r],['yazı',q]])if([...document.querySelectorAll('.jsel .jtl,.jsel .jch,.jsel .jft>*,.jsel .arp,.jsel .jbk,.jsel .jtm,.jsel .jcn')].some(e=>{const b=e.getBoundingClientRect();return b.width&&b.top<k.bottom-1&&b.bottom>k.top+1&&b.left<k.right-1&&b.right>k.left+1}))y.push(ad+' bir şeyin üstünde');
 if(x.scrollWidth>x.clientWidth+1&&getComputedStyle(x).display!='inline')y.push('yazı kesik');
 if(q.top<r.top-1.5||q.bottom>r.bottom+1.5)y.push('yazı taşıyor '+Math.round(q.height)+'/'+Math.round(r.height));
 if(d&&d.getBoundingClientRect().right>r.right+1)y.push('düğme taşıyor');
 if(q.left<0||q.right>innerWidth||r.top<0)y.push('ekran dışında');if(Math.abs(document.querySelector('.jsel .jtl').getBoundingClientRect().top-Y0)>.6)y.push('jokerler kayıyor');if(y.length)O.push([L?'açık':'kilitli',t.querySelector('b').textContent,y])})}return[n,O]}"""
# Rastgele/seçim sonrası: her jokere sırayla dokunulur (dolu türde öncekinin yerini alır), kutuların boyu ve içi bozulmaz (kullanıcı bildirdi, v7.08)
KUT="""async()=>{const bek=n=>new Promise(o=>setTimeout(o,n)),T=()=>[...document.querySelectorAll('.jsel .jtl')],R=e=>e.getBoundingClientRect(),O=[];window.WOWN=()=>true;OJG=-1;ojInit();jsRefresh();if(M4)jinKap();await bek(80);
 const H=T().map(e=>R(e).height),bk=ad=>T().forEach((e,i)=>{const a=R(e),y=[];if(Math.abs(a.height-H[i])>1)y.push('boy '+Math.round(H[i])+'>'+Math.round(a.height));if(getComputedStyle(e).display!='flex')y.push('düzen '+getComputedStyle(e).display);
  const m=a.top+a.height/2;for(const q of['.jti','b','.jif']){const k=R(e.querySelector(q));if(Math.abs(k.top+k.height/2-m)>2)y.push(q+' kaymış')}if(y.length&&O.length<6)O.push([ad,e.querySelector('b').textContent,y])});
 let n=0;for(let t=0;t<2;t++){document.getElementById('jrnd').click();await bek(60);bk('rastgele');for(const e of T()){e.click();n++;await bek(15)}await bek(650);bk('dokunuş')}
 for(let i=0;i<5;i++)document.getElementById('jrnd').click();await bek(650);bk('art arda rastgele');return[n,O]}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    for m in SEC:
        for w,h,sl,sb in ((568,320,0,0),(667,375,0,0),(740,360,0,0),(844,390,47,21),(932,430,59,21),(1280,720,0,0)):
            c=b.new_context(viewport={'width':w,'height':h},has_touch=True,service_workers='block');p=c.new_page();er=[];p.on('pageerror',lambda e:er.append(str(e)[:300]))
            c.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6,"google":1}',content_type='application/json') if 'version.json' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
            p.add_init_script(g['INIT']+";try{localStorage.setItem('fa_tk7','1')}catch(e){}");p.goto(g['U']);p.wait_for_timeout(1800)
            p.evaluate("([l,s])=>{const d=document.documentElement.style;d.setProperty('--sil',l+'px');d.setProperty('--sir',l+'px');d.setProperty('--sib',s+'px')}",[sl,sb])
            p.evaluate("m=>{try{localStorage.setItem('fa_tk7','1')}catch(e){}M4REQ=m;M4ON=false;$('menu').style.display='none';TUT.on=false;DF=1;BJ=1;start()}",m=='2v2');p.wait_for_selector('.jsel .jtl',timeout=8000);p.wait_for_timeout(900)
            n,O=p.evaluate(OLC);ad='%s %dx%d: '%(m,w,h);bak(ad+'%d açıklamanın hiçbiri jokerleri ya da düğmeleri kapatmıyor, yazı sığıyor'%n,n>=26 and not O,O)
            n,O=p.evaluate(KUT);bak(ad+'rastgele ve %d dokunuştan sonra joker kutuları düzgün'%n,n>=26 and not O,O)
            if RES:p.wait_for_timeout(400);p.screenshot(path=RES+'/joker-%s-%d.png'%(m,w))
            if m=='2v2':
                y=p.evaluate("()=>{const s=document.querySelector('.arp>span'),i=document.querySelector('.jinf'),B=document.querySelectorAll('.arl button'),g=()=>[i.offsetWidth>0,s.offsetWidth>0,B[0].offsetWidth>0],a=g();i.querySelector('.jtx').click();const o=g(),t=document.querySelector('.jst').offsetWidth>0;document.querySelector('.jsel .jif').click();B[3].click();return[a,o,t,s.textContent,ARMA[0]]}")
                bak(ad+'açıklama açıkken arma satırı olduğu gibi duruyor, dokununca açıklama kapanıyor, arma seçiliyor',y[0]==[True,True,True] and y[1]==[False,True,True] and y[2] and 'seçtin' in y[3] and y[4]==3,y)
                if w==932:
                    p.evaluate("()=>{document.querySelectorAll('.jsel .jtl.lk .jif,.jsel .jtl .jif')[0].click()}");p.wait_for_timeout(9500);z=p.evaluate("()=>[document.querySelector('.jinf').offsetWidth>0,document.querySelector('.arp>span').offsetWidth>0]");bak(ad+'açıklama kendiliğinden kapanıyor',z==[False,True],z)
            bak(ad+'sayfa hatası yok',not er,er);c.close()
    b.close()
print('SONUÇ:','TAMAM' if not HT else '%d HATA'%HT);sys.exit(1 if HT else 0)
