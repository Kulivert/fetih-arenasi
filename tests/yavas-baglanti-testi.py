#!/usr/bin/env python3
"""Online maçta bir oyuncunun bağlantısı yavaşsa ya da kısa süre koparsa (v7.17).

Kullanım: python3 -I tests/yavas-baglanti-testi.py [sikli] [ortak] [sayi] [secim] [harita] [kopma] [kayip] [bos] [cizim]   (boşsa hepsi; her bölüm bağımsızdır, yan yana çalışabilir)
           [--kok=/başka/sürüm]
  sikli   soru 5 sn geç gelir, oyuncu kendi ekranında 2 sn kala doğru şıkka basar: cevap sayılır, bölge el değiştirmez
  ortak   aynısı herkesin birlikte yanıtladığı soruda
  sayi    aynısı tahmin sorusunda
  secim   saldıracağı bölgeyi 3 sn kala seçer: o bölgeye saldırılır
  harita  seçim sürerken gecikmiş harita bilgisi gelir: sayaç ve seçilebilir bölgeler kapanmaz
  kopma   bağlantı tam soru gönderilirken ve tam cevap verilirken 3 sn kopar: soru gelir, cevap sayılır
  kayip   iletilerin üçte biri kaybolur: hepsi karşıya bir kez ve sırayla ulaşır
  bos     saldırı seçiminde süre dolar: rastgele bölgeye saldırılır; oyuncu hiçbir şeye dokunmazsa ikincisinde sıra geçer
  cizim   haritadaki bir değişiklik bütün sayfayı yeniden hesaplatmaz (zayıf telefonda donma)
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK); gecikme, kopma ve kayıp kanalda uygulanır.
"""
import os,sys,re
KOK=next((a[6:] for a in sys.argv[1:] if a.startswith('--kok=')),os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOL=['sikli','ortak','sayi','secim','harita','kopma','kayip','bos','cizim'];SEC=[a for a in sys.argv[1:] if not a.startswith('--')] or BOL;assert all(x in BOL for x in SEC),BOL
F=KOK+'/tests/online-testi.py';sys.argv=[sys.argv[0]];exec(open(F,encoding='utf-8').read().split('def oyun(')[0].replace('__file__',repr(F)))
HATA=[]
def bak(ad,ok,ek=''):
    print('TAMAM ' if ok else 'HATA  ',ad,'' if ok else ek,flush=True);ok or HATA.append(ad)
# kanal: __GEC tek yön gecikme (ms, sıra bozulmaz), __KAY kayıp olasılığı, __cut tam kopma
a='yolla(ev,pl){if(!window.__cut&&iz.yaz){';assert MOCK.count(a)==1
MOCK=MOCK.replace(a,'yolla(ev,pl){if(window.__SAY)__SAY.push(pl&&pl.t);if(window.__KAY&&Math.random()<__KAY)return;if(window.__GEC&&!window.__ic){const t=Math.max(window.__ot||0,Date.now()+__GEC);window.__ot=t;setTimeout(()=>{window.__ic=1;try{this.yolla(ev,pl)}finally{window.__ic=0}},t-Date.now());return}if(!window.__cut&&iz.yaz){')
a='bc.onmessage=e=>{if(bit||window.__cut)return;const p=e.data;';assert MOCK.count(a)==1
MOCK=MOCK.replace(a,'const G=e=>{if(bit||window.__cut)return;const p=e.data;');i=MOCK.index('const G=e=>');j=MOCK.index('o.al&&o.al(p.ev,p.pl)};',i)+len('o.al&&o.al(p.ev,p.pl)};')
MOCK=MOCK[:j]+'bc.onmessage=e=>{if(!window.__GEC||e.data.ev=="?"||e.data.ev=="+")return G(e);const t=Math.max(window.__it||0,Date.now()+__GEC);window.__it=t;setTimeout(()=>G(e),t-Date.now())};'+MOCK[j:]
U={'u-a':'Ali','u-b':'Berk','u-c':'Cem'};Q1=["Deneme sorusu hangisidir?","Doğru şık","Yanlış bir","Aykırı iki","Zor üç"]
AC="t=>{const q=document.querySelector('#q');return q&&q.style.display!='none'&&!window.__spk&&!!document.querySelector(t)}"
BAS="s=>{const b=[...document.querySelectorAll('#qa button')].find(b=>b.dataset.a==s&&!b.disabled);if(b)b.click();return !!b}"
KAL="()=>+(document.querySelector('#q .tm')||{}).textContent"
def kur(pw,u):
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--no-sandbox','--mute-audio','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']);x=b.new_context(viewport={'width':844,'height':390});P=[]
    for k,n in U.items():
        p=x.new_page();w=p.wait_for_function;p.wait_for_function=lambda js,w=w,**k:w(js,polling=100,**k)# arka plandaki sekmede kare çizilmeyebilir
        p.on('pageerror',lambda e,n=n:'accounts.google.com' in (e.stack or '') or bak('sayfa hatası yok ('+n+')',False,str(e)[:300]));p.goto(u);p.wait_for_function("()=>typeof OLH!='undefined'&&typeof OLH.open=='function'&&window.FA_SRV",timeout=15000);p.wait_for_timeout(700);p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo,#gir').forEach(e=>e.remove())");p.evaluate(MOCK,[k,n,U]);P.append(p)
    h,a,c=P;T=lambda p,t:p.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.includes(t));x&&x.click();return !!x}",t)
    h.evaluate("()=>OLH.open()");h.wait_for_timeout(700);T(h,'Oda Kur');h.wait_for_timeout(600);T(h,'Odayı Aç');h.wait_for_timeout(900);kod=h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
    for p in(a,c):p.evaluate("()=>OLH.open()");p.wait_for_timeout(400);p.evaluate("c=>OLH.join(c,'')",kod);p.wait_for_function("()=>OL.g&&OL.G>0",timeout=9000)
    h.wait_for_timeout(500);T(h,'Oyunu Başlat')
    for p in P:p.wait_for_function("()=>document.querySelector('.jsel .jtl')",timeout=15000);p.evaluate("()=>{document.getElementById('jrnd').click();document.getElementById('jgo').click()}")
    h.wait_for_function("()=>!document.querySelector('.jsel')&&!document.querySelector('.girs')",timeout=20000)
    # savaş kurulur, akış durdurulur; Cem'in koltuğu 2
    h.evaluate("()=>{GID++;busy=true;stopSel();clearInterval(window.QI);ph='war';round=2;document.querySelectorAll('.atm,.atr').forEach(e=>e.remove());RG.forEach((r,i)=>{r.o=i%3;r.cap=false;r.v=400});$('q').style.display='none';elim=[false,false,false];draw();OLH.snap()}")
    for p in(a,c):p.evaluate("()=>{$('q').style.display='none'}")
    h.wait_for_timeout(1500);return b,h,a,c
def gec(c,ms):c.evaluate("g=>{window.__GEC=g}",ms)
def bekKal(c,n):
    """oyuncunun kendi sayacında n saniye kalana dek bekler"""
    c.wait_for_function("n=>+(document.querySelector('#q .tm')||{}).textContent<=n",arg=n,timeout=25000)
def sikli(pw,u):
    b,h,a,c=kur(pw,u);gec(c,2500)# gidiş ve gelen ayrı ayrı gecikir: soru 2,5 sn, cevap 2,5 sn yolda; toplam 5 sn
    h.evaluate("q=>{window.__r=null;onceQ(q,5,0,2,(r,d)=>{window.__r=[!!r,d]})}",Q1);h.wait_for_function(AC,arg='#qa');h.wait_for_timeout(300);h.evaluate(BAS,'Doğru şık')
    c.wait_for_function(AC,arg='#qa',timeout=20000);bekKal(c,2);ok=c.evaluate(BAS,'Doğru şık');h.wait_for_function("()=>window.__r||window.NST&&!NST.done",timeout=40000);r=h.evaluate("()=>window.__r")
    bak('sikli: 2 sn kala verilen cevap sayıldı',ok and not(r and r[0]),[ok,r]);b.close()
def ortak(pw,u):
    b,h,a,c=kur(pw,u);gec(c,2500);h.evaluate("q=>{window.__r=null;groupMC([0,1,2],q,r=>{window.__r=r})}",Q1)
    for p in(h,a):p.wait_for_function(AC,arg='#qa');p.evaluate(BAS,'Yanlış bir')
    c.wait_for_function(AC,arg='#qa',timeout=20000);bekKal(c,2);ok=c.evaluate(BAS,'Doğru şık');h.wait_for_function("()=>window.__r",timeout=40000);r=h.evaluate("()=>window.__r")
    bak('ortak: 2 sn kala verilen cevap sayıldı',ok and r.get('2') is True and not r.get('0'),[ok,r]);b.close()
def sayi(pw,u):
    b,h,a,c=kur(pw,u);gec(c,2500);h.evaluate("()=>{window.__r=null;askN(2,'Deneme sayısı kaçtır?',(v,ms)=>{window.__r=[v,ms]},42,{r:'a',a:0,d:2})}")
    c.wait_for_function(AC,arg='#np',timeout=20000);bekKal(c,2)
    for k in '42':c.keyboard.press(k)
    c.keyboard.press('Enter');h.wait_for_function("()=>window.__r",timeout=40000);r=h.evaluate("()=>window.__r");bak('sayi: 2 sn kala verilen tahmin sayıldı',r[0]==42,r);bak('sayi: süre sınırı aşılmış görünmüyor',r[1]<=20000,r);b.close()
HED="()=>{window.__s=null;const o=battle;battle=(k,p)=>{window.__s=[k,p]};adv=()=>{window.__s=window.__s||'gecti'};turn=%d;oi=ord.indexOf(turn);busy=false;step=()=>{};window.__t=targets(turn);%s}"
def secim(pw,u):
    b,h,a,c=kur(pw,u);gec(c,2500);h.evaluate(HED%(2,"OLH.sel(2,__t,'atk')"));c.wait_for_function("()=>OLH.cursel().length>0&&!busy",timeout=20000);k=c.evaluate("()=>OLH.cursel()[0]")
    c.wait_for_function("()=>{const s=document.querySelector('#st>span:last-child');return s&&+s.textContent<=3}",timeout=20000);c.evaluate("k=>pick(k)",k);h.wait_for_function("()=>window.__s",timeout=25000);r=h.evaluate("()=>window.__s")
    bak('secim: 3 sn kala seçilen bölgeye saldırıldı',r==[k,2],[k,r]);b.close()
def harita(pw,u):
    """seçim sürerken gecikmiş harita bilgisi gelir: şerit, sayaç ve seçilebilir bölgeler açık kalır"""
    b,h,a,c=kur(pw,u);h.evaluate(HED%(2,"OLH.sel(2,__t,'atk')"));c.wait_for_function("()=>OLH.cursel().length>0&&!busy",timeout=20000);c.wait_for_timeout(600)
    D="()=>[$('st').style.display,document.querySelectorAll('svg .can').length,OLH.cursel().length]"
    c.evaluate("n=>{oi=(n+1)%3}",h.evaluate("()=>oi"))# oyuncunun bildiği sıra eski kalmış olsun
    once=c.evaluate(D);h.evaluate("()=>{RG[5].v+=100;OLH.snap()}");c.wait_for_function("v=>RG[5].v==v",arg=h.evaluate("()=>RG[5].v"),timeout=9000);c.wait_for_timeout(500);g=c.evaluate(D);bak('harita: gecikmiş harita bilgisi seçimi kapatmıyor',once[0]=='flex' and once[1]>0 and g==once,[once,g]);b.close()
def kopma(pw,u):
    b,h,a,c=kur(pw,u);kes=lambda ms:c.evaluate("ms=>{window.__cut=1;setTimeout(()=>{window.__cut=0},ms)}",ms)
    kes(3000);h.evaluate("q=>{window.__r=null;onceQ(q,5,0,2,(r,d)=>{window.__r=[!!r,d]})}",Q1);h.wait_for_function(AC,arg='#qa');h.evaluate(BAS,'Doğru şık')
    try:c.wait_for_function(AC,arg='#qa',timeout=9000);g=1
    except Exception:g=0
    bak('kopma: kopukken gönderilen soru bağlantı dönünce geldi',g)
    if g:
        c.wait_for_timeout(1500);kes(3000);c.evaluate(BAS,'Doğru şık');h.wait_for_function("()=>window.__r||window.NST&&!NST.done",timeout=40000);r=h.evaluate("()=>window.__r");bak('kopma: kopukken verilen cevap sayıldı',not(r and r[0]),r)
        bak('kopma: sonuç oyuncunun ekranına geldi',c.evaluate("()=>!window.__spk&&!!document.querySelector('#qa .good')||!document.querySelector('#qa')"))
    b.close()
def kayip(pw,u):
    b,h,a,c=kur(pw,u)
    # görünür ileti yerine sayaç: "bk" iletisi konukta "hz" ile yanıtlanır; ikisi de sayılı gider
    for p in(h,c):p.evaluate("()=>{window.__KAY=.33;window.__al=[]}")
    c.evaluate("()=>{window.__g=[];window.CHATSHOW=(w,k,i)=>{window.__g.push(i)}}");h.evaluate("()=>{window.__g=[];window.CHATSHOW=(w,k,i)=>{window.__g.push(i)}}")
    h.evaluate("()=>{let i=0;const t=setInterval(()=>{OLH.chatSend('p',i++);if(i>=60)clearInterval(t)},60)}");c.evaluate("()=>{let i=0;const t=setInterval(()=>{OLH.chatSend('e',i++);if(i>=60)clearInterval(t)},60)}")
    for ad,p in(('oda sahibinden konuğa',c),('konuktan oda sahibine',h)):
        try:p.wait_for_function("()=>window.__g.length>=60",timeout=25000)
        except Exception:pass
    h.wait_for_timeout(1500)
    for ad,p in(('oda sahibinden konuğa',c),('konuktan oda sahibine',h)):
        g=p.evaluate("()=>window.__g");bak('kayip: %s 60 ileti bir kez ve sırayla geldi'%ad,g==list(range(60)),g)
    b.close()
def bos(pw,u):
    b,h,a,c=kur(pw,u);say=lambda p,js:(h.evaluate(HED%(p,js)),h.wait_for_function("()=>window.__s",timeout=25000),h.evaluate("()=>[window.__s,window.__t]"))[2]
    r,t=say(0,"hl(__t);selTimer(2500)");bak('bos: oda sahibinin süresi dolunca rastgele bölgeye saldırıldı',isinstance(r,list) and r[0] in t and r[1]==0,[r,t])
    r,t=say(0,"hl(__t);selTimer(2500)");bak('bos: hiç dokunmadan ikinci kez dolunca sıra geçti',r=='gecti',r)
    h.evaluate("()=>act(0,targets(0)[0])");r,t=say(0,"hl(__t);selTimer(2500)");bak('bos: kendisi seçtikten sonra yine rastgele bölge veriliyor',isinstance(r,list) and r[0] in t,r)
    r,t=say(2,"OLH.sel(2,__t,'atk')");bak('bos: konuğun süresi dolunca rastgele bölgeye saldırıldı',isinstance(r,list) and r[0] in t and r[1]==2,[r,t]);b.close()
def cizim(pw,u):
    s=open(KOK+'/css/oyun.css',encoding='utf-8').read();k=[x.strip()[:90] for x in re.findall(r'[^{}]*\{',s) if re.search(r':has\([^{]*\[style',x)];bak('cizim: stile bakan :has kuralı yok',not k,k[:3])
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--no-sandbox','--mute-audio']);x=b.new_context(viewport={'width':844,'height':390});p=x.new_page();p.add_init_script("localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1')");p.goto(u);p.wait_for_timeout(1500)
    p.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo,#gir').forEach(e=>e.remove());M4REQ=false;document.getElementById('menu').style.display='none';start()}");p.wait_for_function("()=>document.getElementById('jrnd')",timeout=15000);p.evaluate("()=>{document.getElementById('jrnd').click();document.getElementById('jgo').click()}");p.wait_for_function("()=>!document.querySelector('.jsel')&&!document.querySelector('.girs')",timeout=20000)
    p.evaluate("()=>{GID++;stopSel();clearInterval(window.QI);document.querySelectorAll('.ovl,.cfm,.atm,.atr').forEach(e=>e.remove());$('q').style.display='none';RG.forEach((r,i)=>{r.o=i%3;r.cap=false;r.v=400});ph='war';round=2;busy=true;turn=0;draw()}");p.wait_for_timeout(2500)
    c=x.new_cdp_session(p);ev=[];d=[];c.on('Tracing.dataCollected',lambda e:ev.extend(e['value']));c.on('Tracing.tracingComplete',lambda e:d.append(1));c.send('Tracing.start',{'categories':'devtools.timeline','transferMode':'ReportEvents'});p.evaluate("()=>{RG[5].o=(RG[5].o+1)%3;draw()}");p.wait_for_timeout(2500);c.send('Tracing.end')
    while not d:p.wait_for_timeout(50)
    L=[e for e in ev if e['name']=='UpdateLayoutTree' and e.get('ph')=='X'];n=sum(e['args'].get('elementCount',0) for e in L);T=p.evaluate("()=>document.querySelectorAll('*').length");tam=sum(1 for e in L if e['args'].get('elementCount',0)>T*.6)
    print('   biçim hesabı: %d kez, toplam %d öğe (sayfada %d öğe var), bütün sayfa %d kez'%(len(L),n,T,tam));bak('cizim: bölge el değiştirince bütün sayfa yeniden hesaplanmıyor',tam<=3,tam);b.close()
s=serve();u='http://127.0.0.1:%d/index.html'%s.server_address[1]
with sync_playwright() as pw:
    for k in SEC:
        try:globals()[k](pw,u)
        except Exception as e:import traceback;bak(k+': deneme tamamlandı',False,str(e)[:200]+' satır '+str([f.lineno for f in traceback.extract_tb(e.__traceback__) if 'yavas-baglanti' in f.filename]))
s.shutdown();print('SONUÇ:','%d HATA'%len(HATA) if HATA else 'TAMAM');sys.exit(1 if HATA else 0)
