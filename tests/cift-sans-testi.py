# Çift Şans jokeri: ilk cevabın sonucu hemen ve okunur biçimde görünür (kullanıcı bildirdi, v7.16).
# Kullanım: python3 -I tests/cift-sans-testi.py [--resim KLASÖR]
#  1) joker rozeti bilgi yazısını, düğmeleri ve şıkları kapatmaz (bütün ekran boyları)
#  2) birlikte yanıtlanan online soruda ilk cevap doğruysa rakip beklenmeden yeşil olur; yanlışsa kırmızı olur ve ikinci hak açılır (oda sahibi ve konuk)
import sys
RES=sys.argv[sys.argv.index('--resim')+1] if '--resim' in sys.argv else None
F=__file__.replace('cift-sans-testi','online-testi');exec(open(F,encoding='utf-8').read().split('def oyun(')[0].replace('__file__',repr(F)))
def bak(ad,ok,ek=''):
    if ok:print('  TAMAM',ad)
    else:bad(ad+(' | '+str(ek)[:500] if ek!='' else ''))
s=serve();URL='http://127.0.0.1:%d/index.html'%s.server_address[1];U={'u-a':'Ali','u-b':'Berk'}
SOR=["Deneme sorusu hangisidir?","Doğru şık","Yanlış bir","Aykırı iki","Zor üç"]
TIK="a=>{const b=[...document.querySelectorAll('#q button')].find(b=>b.dataset.a===a&&!b.disabled);window.__tk=performance.now();if(b)b.click();return !!b}"
JOK="k=>{window.WOWN=()=>true;const b=[...document.querySelectorAll('#q .sq-j')].find(b=>b.title===JKD[k].s);if(b)b.click();return !!b}"
AC="()=>{const q=document.querySelector('#q');return q&&q.style.display!='none'&&q.querySelectorAll('button[data-a]').length==4&&!window.__spk}"
# basılan şıkkın aldığı sınıflar, basıştan sonraki süreyle; çalan sesler
IZ="""a=>{window.__iz=[];window.__ses=[];if(!window.__sf){window.__sf=sfx;sfx=function(k){__ses.push([Math.round(performance.now()-(window.__tk||0)),k]);return __sf.apply(this,arguments)}}
 const q=document.querySelector('#q');window.__mo&&__mo.disconnect();const f=()=>{const b=[...document.querySelectorAll('#qa button[data-a]')].find(b=>b.dataset.a===a),o=(b?['lock','ilkd','good','bad'].filter(c=>b.classList.contains(c)).join('+'):'')+(q.style.display=='none'?'kapandı':''),l=__iz[__iz.length-1];if(o&&(!l||l[1]!==o))__iz.push([Math.round(performance.now()-(window.__tk||0)),o])};
 __mo=new MutationObserver(f);__mo.observe(q,{subtree:true,attributes:true,childList:true})}"""
ORT="""kim=>{const R=e=>{const b=e.getBoundingClientRect();return{x:b.left,y:b.top,r:b.right,b:b.bottom,w:b.width}},K=(a,b,p=1)=>a.w&&b.w&&a.x<b.r-p&&b.x<a.r-p&&a.y<b.b-p&&b.y<a.b-p,q=document.querySelector('#q'),J=[...document.querySelectorAll('.jkps .jkp')],h=q.querySelector('.sq-hs .sq-hn:last-child'),y=[];
 if(!h)return['bilgi yazısı yok'];const H=R(h);if(H.x<0||H.r>innerWidth)y.push('bilgi yazısı ekran dışında');if(kim==0&&J.length)y.push('kendi rozeti yazıyla birlikte duruyor');if(kim==1&&J.length!=1)y.push('rakibin rozeti '+J.length+' tane');
 J.forEach(j=>{const c=R(j);if(K(c,H))y.push('bilgi yazısını kapatıyor');if(c.x<0||c.r>innerWidth||c.y<0)y.push('ekran dışında '+JSON.stringify(c));
  q.querySelectorAll('.sq-us>*,.sq-j>i,.sq-j>small,#qa button').forEach(e=>{if(K(c,R(e),3))y.push('üstünde: '+(e.title||e.textContent).slice(0,30))})});return y}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.isfile('/opt/pw-browsers/chromium') else None,args=['--no-sandbox','--mute-audio']);x=b.new_context(viewport={'width':900,'height':430});P=[]
    for u,n in U.items():
        p=x.new_page();p.on('pageerror',lambda e,n=n:'accounts.google.com' in (e.stack or '') or bad(n+' sayfa hatası: '+str(e)));p.goto(URL);p.wait_for_timeout(1500);p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo,#gir').forEach(e=>e.remove())");p.evaluate(MOCK,[u,n,U]);P.append(p)
    h,g=P;T=lambda p,t:p.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.includes(t));x&&x.click();return !!x}",t)
    h.evaluate("()=>OLH.open()");h.wait_for_timeout(700);T(h,'Oda Kur');h.wait_for_timeout(600);T(h,'Odayı Aç');h.wait_for_timeout(900);kod=h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
    g.evaluate("()=>OLH.open()");g.wait_for_timeout(400);g.evaluate("c=>OLH.join(c,'')",kod);g.wait_for_function("()=>OL.g&&OL.G>0",timeout=9000)
    g.wait_for_timeout(1500);T(h,'Oyunu Başlat');h.wait_for_timeout(600);h.evaluate("()=>{const b=document.querySelector('#tmbq button');b&&b.click()}")
    for p in P:p.wait_for_function("()=>document.querySelector('.jsel .jtl')",timeout=15000);p.evaluate("()=>{document.getElementById('jrnd').click();document.getElementById('jgo').click()}")
    h.wait_for_function("()=>ph=='setup'||RG.some(r=>r.o>=0)&&!document.querySelector('.jsel')",timeout=20000)
    # oyunun kendi akışı durdurulur, sorular buradan sorulur
    h.evaluate("()=>{GID++;busy=false}")
    for p in P:p.evaluate("()=>{const q=document.querySelector('#q');if(q)q.style.display='none';window.jsClose&&jsClose();document.querySelectorAll('.jsel').forEach(e=>e.remove())}")
    h.wait_for_timeout(1500)
    KAP="()=>{document.querySelectorAll('.jkps').forEach(e=>e.remove());document.querySelector('#q').style.display='none'}"
    print('[birlikte yanıtlanan soru: saldıran oda sahibi, savunan konuk]')
    def tur(kim,ilk):
        """kim jokerini kullanıp ilk şıkka basar, diğeri 2,5 sn sonra cevaplar. Basılan şıkkın geçmişini ve sesleri döner"""
        ben,dig=(h,g) if kim=='oda sahibi' else (g,h)
        h.evaluate("()=>{JK.forEach(a=>a&&a.fill(1));window.__c=undefined}");h.evaluate("q=>onceQ(q,5,0,1,(r,d)=>{window.__c=[!!r,d]})",SOR)
        for p in P:p.wait_for_function(AC,timeout=9000)
        ben.wait_for_timeout(400);j=ben.evaluate(JOK,2);ben.wait_for_timeout(700);ben.evaluate(IZ,ilk);ben.evaluate(TIK,ilk);ben.wait_for_timeout(900)
        orta=ben.evaluate("()=>({acik:[...document.querySelectorAll('#qa button[data-a]')].filter(b=>!b.disabled).length,yazi:(document.querySelector('#q .sq-hs')||{}).textContent,qd:document.querySelector('#q').style.display,dogru:!!document.querySelector('#qa .good'),isaret:!!document.querySelector('#q .vp[data-s=\"0\"] .vm.ok')})")
        diger=dig.evaluate("()=>[...document.querySelectorAll('#qa button[data-a]')].some(b=>['ilkd','good','bad','lock'].some(c=>b.classList.contains(c)))")
        if ilk!=SOR[1]:ben.evaluate("a=>{const t=window.__tk;const b=[...document.querySelectorAll('#q button')].find(b=>b.dataset.a===a&&!b.disabled);b&&b.click()}",SOR[1])
        ben.wait_for_timeout(1600);dig.evaluate(TIK,SOR[1]);h.wait_for_timeout(700)
        iz=ben.evaluate("()=>[__iz,__ses.filter(x=>x[0]>=0&&['ok','no'].includes(x[1]))]")
        # iki doğru cevap tahmin düellosuna gider; oyun akışı burada kesilir
        h.wait_for_timeout(2300);h.evaluate("()=>{GID++;busy=false}")
        for p in P:p.evaluate(KAP)
        h.wait_for_timeout(500);return j,iz[0],iz[1],orta,diger
    for kim in('oda sahibi','konuk'):
        j,iz,ses,o,d=tur(kim,SOR[1]);t=next((a for a,c in iz if c in('ilkd','good')),None)
        bak(kim+': ilk cevap doğruysa rakip beklenmeden yeşil oluyor',j and t is not None and t<500,iz);bak(kim+': rakip cevaplayana kadar soru açık, "Rakip bekleniyor" yazıyor',o['qd']!='none' and not o['dogru'] and 'Rakip bekleniyor' in (o['yazi'] or '') and o['acik']==0,o)
        bak(kim+': kendi portresinde doğru işareti var, rakibin ekranında hiçbir şık işaretlenmiyor',o['isaret'] and not d,[o,d]);bak(kim+': rakip cevaplayınca sonuç açılıyor, doğru sesi bir kez çalıyor',iz[-1][1]=='good' and [x[1] for x in ses]==['ok'] and ses[0][0]<500,[iz,ses])
        j,iz,ses,o,d=tur(kim,SOR[2]);t=next((a for a,c in iz if c=='bad'),None)
        bak(kim+': ilk cevap yanlışsa hemen kırmızı oluyor, kalan üç şık açık',j and t is not None and t<500 and o['acik']==3 and 'İlk cevap yanlış' in (o['yazi'] or ''),[iz,o]);bak(kim+': yanlış sesi hemen çalıyor',bool(ses) and ses[0][1]=='no' and ses[0][0]<500,ses)
    # sonuç beklenirken harita işleri soruyu kapatmaz
    h.evaluate("()=>{JK.forEach(a=>a&&a.fill(1))}");h.evaluate("q=>onceQ(q,5,0,1,()=>{})",SOR);h.wait_for_function(AC,timeout=9000);h.wait_for_timeout(400);h.evaluate(JOK,2);h.evaluate(TIK,SOR[1]);h.evaluate("()=>harAc(()=>{},1)");h.wait_for_timeout(5600)
    bak('rakip beklenirken soru kendiliğinden kapanmıyor',h.evaluate("()=>document.querySelector('#q').style.display!='none'"));h.evaluate("()=>{GID++;busy=false}")
    for p in P:p.evaluate(KAP)
    print('[rozetin yeri]');h.bring_to_front()
    for w,hh in((568,320),(667,375),(740,360),(844,390),(932,430),(1024,768),(1280,720)):
        h.set_viewport_size({'width':w,'height':hh});h.wait_for_timeout(250);O=[]
        for ad,vs in(('saldırı',{'r':'a','a':0,'d':1,'s':'Altın Savaş · '}),('bölge yarışı',{'r':'g','l':[0,1,2]})):
            h.evaluate("""vs=>{GID++;clearInterval(window.QI);document.querySelectorAll('.jkps').forEach(e=>e.remove());JK[0]=JK[0].map(()=>1);const q=Q.find(q=>CATM.get(q[0])=='Edebiyat'&&q[0].length>70)||Q[3];window.__qq=q;
              askMC((vs.r=='a'?'Altın Savaş · ':'Bölge Yarışı')+'<br><span class="qq">'+q[0]+'</span>',q,()=>{},vs.r=='a'?{c:1,pk:q[2]}:{m:[{c:1,pk:q[2]},{c:2,pk:q[3]}]},null,0,{av:Array(20).fill(1),send(k){jkUse(0,k)}},vs)}""",vs)
            h.wait_for_timeout(450);h.evaluate(JOK,2);h.wait_for_timeout(420);O+=[[ad,'joker kullanınca',y] for y in h.evaluate(ORT,0)]
            h.evaluate("()=>{const b=[...document.querySelectorAll('#q button')].find(b=>b.dataset.a===__qq[2]);b.click()}");h.wait_for_timeout(300);O+=[[ad,'ilk cevap yanlış',y] for y in h.evaluate(ORT,0)];h.evaluate("()=>jkPop(1,1)");h.wait_for_timeout(420);O+=[[ad,'rakip ek süre kullanınca',y] for y in h.evaluate(ORT,1)]
            if RES and ad=='saldırı':h.screenshot(path=RES+'/cift-%d.png'%w)
        bak('%dx%d: rozet bilgi yazısını, düğmeleri ve şıkları kapatmıyor'%(w,hh),not O,O)
    b.close()
s.shutdown()
print('SONUÇ:','TAMAM' if not HATA else '%d HATA'%len(HATA));sys.exit(1 if HATA else 0)
