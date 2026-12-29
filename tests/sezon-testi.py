# Sezon yazıları: günü belli olmayan sezonda "Çok yakında", günü belliyken geri sayım, sezon açıkken satış (v7.09).
# Kullanım: python3 -I tests/sezon-testi.py [932 667 568] ; --resim KLASÖR ekran görüntüsü bırakır
import sys
RES=sys.argv[sys.argv.index('--resim')+1] if '--resim' in sys.argv else None
EN=[int(a) for a in sys.argv[1:] if a.isdigit()] or [932,667,568]
P0=__file__.replace('sezon-testi','isi-testi');t=open(P0,encoding='utf-8').read();sys.argv=[P0];g={'__name__':'x','__file__':P0};exec(compile(t[:t.index('class Mac:')],'t','exec'),g)
from playwright.sync_api import sync_playwright
HT=0
# modülün içindeki işlevler yalnızca denemede dışarı açılır
IC=open(__file__.replace('tests/sezon-testi.py','js/cevrimici.js'),encoding='utf-8').read();assert IC.count('return api})();')==1
IC=IC.replace('return api})();','window.__I={SZI,catSet,catLoad,anmSz,vitrinScreen,rankScreen,cat:()=>CAT};return api})();')
def bak(ad,ok,ek=''):
    global HT
    if ok:print('TAMAM',ad)
    else:HT+=1;print('HATA ',ad,str(ek)[:700])
# ad, sezon numarası, başlangıç (null: 2099), bitiş
D=[('günü belli değil',1,"Date.parse('2099-01-01T00:00:00+03:00')","Date.parse('2099-03-01T00:00:00+03:00')",'yakin'),
 ('SQL çalışmadan önce',1,"Date.parse('2027-01-01T00:00:00+03:00')","Date.parse('2027-03-01T00:00:00+03:00')",'yakin'),
 ('günü belli, 10 gün var',1,"Date.now()+10.5*864e5","Date.now()+70*864e5",'sayim'),
 ('sezon açık',2,"Date.now()-864e5","Date.now()+58.5*864e5",'acik')]
SAHTE="""([sz,sf,st,oncesi])=>{const n=oncesi?Date.parse('2026-12-28T12:00:00Z'):Date.now(),I=x=>new Date(x).toISOString();sf=eval(sf);st=eval(st);
 const it={};SHOP.forEach(x=>it[x[0]]=[x[4]||100,0,__I.SZI.includes(x[0])?4:1]);const son=sz==1?sf:st;
 const ist={cups:1315,tier:'gumus',rank:4,games:42,wins:23,streak:2,best_streak:4,best_cups:1342,season:sz,season_end:I(son),now:I(n),nick:'Deneme',badges:[]};
 const S={session:async()=>({user:{id:'u1',email:'a@b.c',app_metadata:{provider:'google',providers:['google']}}}),shopState:async()=>({items:it,deals:[],now:I(n),day_end:I(n+36e5),season_from:I(sf),season_to:I(st),set_off:20}),
  wallet:async()=>({gold:9000,admin:false,owned:[],equipped:{}}),myStats:async()=>ist,friends:async()=>[],friendBoard:async()=>({season:sz,season_end:I(son),now:I(n),rows:[],me:null}),msgMine:async()=>[]};
 window.FA_SRV=Object.assign(window.FA_SRV||{},{__supa:new Proxy(S,{get:(o,k)=>k in o?o[k]:typeof k=='string'&&k!='then'?async()=>null:undefined})});
 return __I.catLoad(1).then(()=>!!__I.cat())}"""
DUR="""()=>[...document.querySelectorAll('#menu .sbn,#menu .szt,#menu .szh,#menu .vsn,#menu .wt,#anmz')].filter(e=>e.offsetWidth&&(e.scrollWidth>e.offsetWidth+1)).map(e=>e.className+'|'+e.innerText.slice(0,40)+'|'+e.scrollWidth+'>'+e.offsetWidth)"""
import re
def uygun(tur,x):
    x=re.sub(r'\s+',' ',x or '')
    if 'Ocak' in x or re.search(r'\b\d{3,} gün',x):return False
    return {'yakin':'Çok yakında' in x and 'gün' not in x,'sayim':'10 gün' in x and 'Çok yakında' not in x,'acik':'58 gün' in x and 'Çok yakında' not in x}[tur]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    for w,h in ((932,430),(667,375),(568,320)):
        if w not in EN:continue
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if RES else 1,has_touch=True,service_workers='block');p=c.new_page();er=[];p.on('pageerror',lambda e:'accounts.google.com' in (e.stack or '') or er.append((str(e)+' '+(e.stack or ''))[:600]))
        c.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6,"google":1}',content_type='application/json') if 'version.json' in r.request.url else r.fulfill(body=IC,content_type='text/javascript; charset=utf-8') if '/js/cevrimici.js' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        p.add_init_script(g['INIT']+";try{localStorage.setItem('fa_tk7','1')}catch(e){}");p.goto(g['U']);p.wait_for_timeout(1500)
        for no,(ad,sz,sf,st,tur) in enumerate(D):
            A=lambda x:'%d %s: %s'%(w,ad,x)
            def foto(k):
                p.evaluate("()=>document.querySelectorAll('.cfm,.ovl').forEach(e=>e.remove())")
                if RES:p.screenshot(path='%s/%d_%d_%s.png'%(RES,w,no,k))
            def tas(k):
                t=p.evaluate(DUR);bak(A(k+' yazıları sığıyor'),not t,t)
            if not p.evaluate(SAHTE,[sz,sf,st,no==1]):bak(A('katalog yüklendi'),0);continue
            p.evaluate("()=>{document.querySelectorAll('.ovl,.cfm').forEach(e=>e.remove());$('menu').style.display='';showMenu();__I.anmSz()}");p.wait_for_timeout(900)
            x=p.evaluate("()=>$('anmz').innerText");bak(A('ana menü'),uygun(tur,x),x);foto('menu');tas('ana menü')
            p.evaluate("()=>shopScreen('sz')");p.wait_for_timeout(700)
            x=p.evaluate("()=>document.querySelector('.szh').innerText");bak(A('koleksiyon başlığı'),uygun(tur,x),x)
            d=p.evaluate("()=>[...document.querySelectorAll('#menu .sgr .sbn')].map(e=>e.innerText.trim())")
            bak(A('koleksiyon düğmeleri'),len(d)>=5 and not any('Ocak' in y for y in d) and (all(y!='Çok yakında' for y in d) if tur=='acik' else sum(y=='Çok yakında' for y in d)>=6),d);foto('koleksiyon');tas('koleksiyon')
            p.evaluate("()=>shopScreen('on')");p.wait_for_timeout(500)
            x=p.evaluate("()=>document.querySelector('.szb').innerText");bak(A('öne çıkanlar'),uygun(tur,x),x);foto('one');tas('öne çıkanlar')
            if tur!='acik':
                x=p.evaluate("()=>{const T=toast;let m='';window.__tm=[];const o=new MutationObserver(l=>l.forEach(r=>r.addedNodes.forEach(n=>window.__tm.push(n.textContent))));o.observe(document.body,{childList:true,subtree:true});shopAsk('av_anka');return new Promise(f=>setTimeout(()=>{o.disconnect();f(window.__tm.join('|'))},300))}")
                bak(A('satın alma kapalı'),'çok yakında açılacak' in x,x)
            p.evaluate("()=>__I.vitrinScreen(null,null)" );p.wait_for_timeout(900)
            x=p.evaluate("()=>{const s=[...document.querySelectorAll('.vxt button')].find(e=>/Sezon/.test(e.innerText));s&&s.click();return new Promise(f=>setTimeout(()=>{const v=document.querySelector('.vsn');f(v?v.innerText:'yok')},400))}")
            bak(A('Kariyerim'),uygun(tur,x) and ('Sezon Öncesi' in x and 'Sezon 1: Anka' in x if sz==1 else 'Sezon 1: Anka' in x),x);foto('kariyer');tas('Kariyerim')
            p.evaluate("()=>__I.rankScreen('f',null)");p.wait_for_timeout(700)
            x=p.evaluate("()=>{const e=document.querySelector('#menu .wt small');return e?e.innerText:'yok'}")
            bak(A('Sıralama'),x=='Sezon Öncesi' if tur=='yakin' else uygun(tur,x),x);foto('siralama')
        bak('%d sayfa hatası yok'%w,not er,er);c.close()
    b.close()
print('SONUÇ:','TAMAM' if not HT else 'HATA (%d)'%HT)
