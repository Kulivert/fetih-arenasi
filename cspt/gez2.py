# CSP denemesi 2: girişli hesapla menüdeki HER düğme, mağaza bölümleri, giriş ekranı, giriş uçuşu, eğitim: python3 -I gez2.py KÖK
import sys,re,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
K=sys.argv[1];N=[0,0];G='/tmp/claude-0/s/974029130000/scratchpad/giris'
FAKE=open(G+'/sahte.js',encoding='utf-8').read()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%sv.server_address[1]
def ok(a,c,e=''):N[0 if c else 1]+=1;print(('TAMAM ' if c else 'HATA  ')+a+(' | '+str(e)[:700] if e!='' else ''),flush=True)
IHL="window.__ih=[];document.addEventListener('securitypolicyviolation',e=>__ih.push([e.effectiveDirective,String(e.blockedURI).slice(0,90),(e.sourceFile||'').split('/').pop()+':'+e.lineNumber]));"
A="try{localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_shopnews2','1')}catch(e){}"
def ac(b,ek):
    c=b.new_context(viewport={'width':932,'height':430},service_workers='block');g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)[:200]))
    g.route('**/vendor/supabase/supabase.js*',lambda r:r.fulfill(body=FAKE,content_type='application/javascript'));g.route('**/version.json*',lambda r:r.fulfill(body='{"v":"6.92","apk":6,"google":1}',content_type='application/json'))
    g.add_init_script(IHL+A+ek);g.goto(U);g.wait_for_timeout(3500);return c,g
IH="()=>{const a=__ih.slice();__ih.length=0;return a}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
    ACC=json.dumps({'st':1})
    # 1) giriş ekranı -> misafir girişi -> uçuş -> menü
    c,g=ac(b,"localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');");print('giriş ekranı:',g.evaluate("()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>(b.innerText||'').trim().replace(/\\s+/g,' ').slice(0,30))"))
    ok('giriş ekranı: ihlal yok',not (z:=[x for x in g.evaluate(IH)]),z)
    g.click('#grm');g.wait_for_timeout(300);g.fill('#nk','Deneme_Bir');g.click('#gro')
    f=0
    for i in range(30):
        g.wait_for_timeout(300);v=g.evaluate("()=>{const v=document.querySelector('video');return v?[v.readyState,v.currentTime,v.error&&v.error.code,(v.currentSrc||'').slice(0,12)]:null}")
        if v and v[1]>0.2:f=v
    g.wait_for_timeout(1500);print('  film:',f,'menü:',g.evaluate("()=>document.getElementById('menu').className+' '+document.getElementById('menu').style.display"));ok('giriş uçuşu ve menü: ihlal yok',not (z:=g.evaluate(IH)),z);ok('sayfa hatası yok (giriş)',not g.er,g.er)
    # 2) menüdeki her düğme
    D=g.evaluate("()=>[...document.querySelectorAll('#menu.mm button')].filter(b=>b.offsetParent).map((b,i)=>[i,b.dataset.k||b.id||'',(b.innerText||b.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,24)])");print('menü düğmeleri:',D)
    ez=[]
    for i,k,t in D:
        g.evaluate("()=>{document.querySelectorAll('.cfm,.ovl,#pvo').forEach(e=>e.remove());showMenu()}");g.wait_for_timeout(250)
        try:g.evaluate("i=>[...document.querySelectorAll('#menu.mm button')].filter(b=>b.offsetParent)[i].click()",i)
        except Exception as e:print('  atlandı',k,t,str(e)[:80]);continue
        g.wait_for_timeout(700);z=g.evaluate(IH);n=g.evaluate("()=>document.body.innerText.length")
        ez.append((k or t,n))
        if z:ok('menü '+(k or t)+': ihlal yok',False,z)
        # sayfanın içindeki sekmeler
        T=g.evaluate("()=>[...document.querySelectorAll('#menu:not(.mm) button')].filter(b=>b.offsetParent&&!b.disabled&&!/satın|sil|çık|vazgeç|geri|dön|yeniden|gönder|reddet|kaldır/i.test(b.innerText||'')).length")
        for j in range(min(T,14)):
            try:g.evaluate("j=>{const L=[...document.querySelectorAll('#menu:not(.mm) button')].filter(b=>b.offsetParent&&!b.disabled&&!/satın|sil|çık|vazgeç|geri|dön|yeniden|gönder|reddet|kaldır/i.test(b.innerText||''));L[j]&&L[j].click()}",j)
            except Exception:break
            g.wait_for_timeout(130)
        z=g.evaluate(IH)
        if z:ok('menü '+(k or t)+' içi: ihlal yok',False,z)
        g.evaluate("()=>{try{abortGame()}catch(e){}}")
    print('gezilen:',ez);ok('menüdeki %d düğme ve içleri: ihlal yok'%len(ez),N[1]==0 and len(ez)>=10);ok('sayfa hatası yok (menü)',not g.er,g.er[:3]);c.close()
    # 3) eğitim
    c,g=ac(b,"localStorage.setItem('fa_nick','Deneme');localStorage.setItem('sb-x-auth-token','0123456789');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');")
    g.evaluate("()=>{startTut()}");g.wait_for_timeout(5000);ok('eğitim açıldı, ihlal yok',not (z:=g.evaluate(IH)) and g.evaluate("()=>document.body.classList.contains('egm')"),z);ok('sayfa hatası yok (eğitim)',not g.er,g.er);c.close();b.close()
print('SONUÇ:',N[0],'tamam',N[1],'hata')
