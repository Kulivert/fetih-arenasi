#!/usr/bin/env python3
"""Online sıra testi: başkenti düşen ya da odadan ayrılan ev sahibinden sonra sıra doğru geçiyor mu (v6.37).

Kullanım: python3 -I tests/sira-testi.py [senaryo numaraları, boşsa hepsi: 1-9 ve b]
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import os,sys,threading,functools,json,re,time
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SEC=sys.argv[1:] or list('123456789b');HATA=[]
T=open(K+'/tests/online-testi.py',encoding='utf-8').read();MOCK=re.search(r'MOCK = r"""(.*?)"""',T,re.S)[1]
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1]
IZ="""()=>{window.__t0=performance.now();window.__iz=[];const w=(n,f)=>{const o=window[n];window[n]=function(...a){const r0=[Math.round(performance.now()-__t0)];try{r0.push(n,...f(a))}catch(e){}const r=o.apply(this,a);__iz.push(r0);return r}};
 const T=()=>[round,NM&&!M4?String(NM[ord[oi]]):'yuva'+oi+'/ad '+String(NM[ord[oi]])];w('step0',a=>T());w('showEnd',a=>['kazanan',a[0]===0?'Sen':a[0]]);w('elimScreen',a=>[])}"""
SON,SON4=6,5 # savaş turu: 3 kişilik ve 2v2 (turSay, js/oyun.js)
KUR="""([tur,oyn,hed])=>{// oyn: hamleyi yapan yuva, hed: başkenti düşen yuva, sıra: oyn sondan bir önce, hed son
 window.__iz&&(__iz.length=0);/* maçın kendi başlangıcı kayda girmesin */GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';
 ph='war';round=tur;ord=[3-oyn-hed,oyn,hed];oi=1;turn=oyn;elim=[false,false,false];RG.forEach((r,i)=>{r.o=i%3;r.cap=false;r.v=200;r.hz=0;r.hp=0});RG[0].cap=RG[1].cap=RG[2].cap=true;renderOrd();busy=true;draw();OLH.snap();
 window.__go=k=>{turn=ord[oi];fin(k)(1)}}"""
def ac(b,m4,ads,sec=None,iki=0):# sec: joker ekranı açıkken çağrılır (sayfalar); iki: iki kişi + bot odası (oylanan seviye Zor, bot jokeri açık)
    x=b.new_context(viewport={'width':932,'height':430});
    if iki:# hızlı eşleşmedeki oda türü; menüden açılamadığı için dosya sunulurken seçilir
        c=open(K+'/js/cevrimici.js',encoding='utf-8').read();a='H={code:room.kod,mode,pw,';assert c.count(a)==1;c=c.replace(a,'mode=2;H={df:2,bj:1,vv:{1:{df:2,bj:1}},code:room.kod,mode,pw,');x.route('**/js/cevrimici.js*',lambda r:r.fulfill(body=c,content_type='text/javascript'))
    US={'u%d'%i:a for i,a in enumerate(ads)};P=[]
    for u,a in US.items():
        p=x.new_page();p.on('pageerror',lambda e,a=a:'accounts.google.com' in (e.stack or '') or HATA.append('%s sayfa hatası: %s | %s'%(a,str(e)[:200],' '.join((getattr(e,'stack','') or '').split())[-500:])));p.goto(U);p.wait_for_timeout(1300);p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove())");p.evaluate(MOCK,[u,a,US]);p.evaluate('()=>OLH.open()');P.append(p)
    h=P[0];h.wait_for_timeout(900)
    for m in('Oda Kur','Takım Savaşı' if m4 else '3 Kişilik','Odayı Aç'):
        assert h.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')));if(x)x.click();return !!x}",m),m
        h.wait_for_timeout(700)
    k=h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
    for p in P[1:]:p.evaluate("c=>OLH.join(c,'')",k);p.wait_for_timeout(1300)
    h.evaluate("()=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.toLocaleUpperCase('tr').includes('OYUNU BAŞLAT'));x&&x.click()}");h.wait_for_timeout(700);h.evaluate("()=>{const b=document.querySelector('#tmbq button');b&&b.click()}");h.wait_for_timeout(2600)
    # joker seçim ekranı: herkes hazır olunca maç başlar
    h.wait_for_function("()=>document.querySelector('.jsel')",timeout=6000)
    if sec:sec(P)
    for p in P:p.evaluate("()=>window.jsForce&&jsForce()")
    h.wait_for_function("()=>!document.querySelector('.jsel')",timeout=6000);h.wait_for_timeout(700)
    for p in P:p.evaluate(IZ)
    return x,P
def goster(ad,P,n):
    print('==',ad)
    for p,a in zip(P,n):
        z=p.evaluate("()=>({iz:__iz,ph,round,g:OL.g,on:OL.on,el:!!document.querySelector('.ovl.el'),end:!!document.querySelector('.ovl.end')})");print('  %-5s'%a,'ELENDİN açık' if z['el'] else '','MAÇ SONU' if z['end'] else '','tur',z['round'],'ev sahibi' if z['on'] and not z['g'] else '',json.dumps(z['iz'],ensure_ascii=False))
def cik(P,js):
    e=P[0].evaluate('()=>__me');P[0].evaluate(js)
    for p in P[1:]:p.evaluate("e=>{__iz.push(['--- ev sahibi çıktı']);setTimeout(()=>{const o=window.__seen;window.__seen=new Set([e]);__left();window.__seen=o},400)}",e)
def S8(b,n):
    # v6.43: 8 = misafirin başkenti düşünce fetih işareti yalnızca kalede, 9 = misafir sırasında kalesini onarır
    x,P=ac(b,False,['Ali','Berk','Cem']);h=P[0];g=P[1]
    for p in P:p.evaluate("()=>{window.__f=[];const o=fetihAn;fetihAn=function(k){__f.push(k);return o(k)}}")
    if n=='8':
        h.evaluate(KUR,[3,2,1]);h.wait_for_timeout(500);h.evaluate('()=>__go(1)');h.wait_for_timeout(9500)
        D=[p.evaluate("()=>({f:__f,b:RG.filter(r=>r.o==turn).length,el:!!document.querySelector('.ovl.el')})") for p in P];print('== 8 misafirin başkenti düşüyor',D)
        for d,a in zip(D,('Ali','Berk','Cem')):
            if d['f']!=[1]:HATA.append('8: %s ekranında fetih işareti yalnızca kalede olmalı: %s'%(a,d['f']))
        if not D[1]['el'] or D[0]['el'] or D[2]['el']:HATA.append('8: ELENDİN ekranı yalnızca elenende açılmalı')
    else:
        h.evaluate(KUR,[3,2,0]);h.evaluate("()=>{oi=1;ord=[0,1,2];turn=1;RG[1].hp=1;RG[0].hp=RG[2].hp=3;renderOrd();draw();step()}");h.wait_for_timeout(1500)
        g.evaluate("()=>{$('onb').click();return new Promise(r=>setTimeout(()=>{RG[onK(0)].g.onclick();r()},500))}")
        g.wait_for_function("()=>$('q').style.display=='flex'&&$('qa')",timeout=9000)
        g.evaluate("()=>{const t=$('q').querySelector('.sq-t').textContent.trim(),q=Q.find(z=>z[0]===t);[...$('qa').children].find(b=>b.dataset.a===String(q[1])).click()}");t0=time.time()
        # sıra, bütün telefonlar onarımı haritada görünce geçer (v7.05): süre telefona göre uzar, takılmamalı
        try:h.wait_for_function('()=>oi==2',timeout=16000)
        except Exception:pass
        print('  onarımdan sonra sıranın geçmesi: %.1f sn'%(time.time()-t0));h.wait_for_timeout(700)
        D=[p.evaluate("()=>({hp:RG[1].hp,oi,round})") for p in P];print('== 9 misafir kalesini onarıyor',D)
        if any(d['hp']!=2 or d['oi']!=2 for d in D):HATA.append('9: kale bir kat yükselmeli ve sıra geçmeli: %s'%D)
    x.close()
def SB(b):
    # v7.02: çıkan oyuncunun yerine geçen bot her zaman orta; iki kişi + bot odasının kendi botu oylanan seviyede kalır, devralanın kişisel ayarı geri gelir
    def bak(ad,v,bek):
        print('== b',ad,v)
        if v!=bek:HATA.append('b %s: %s, beklenen %s'%(ad,v,bek))
    DU="()=>({ev:OL.on&&!OL.g,df:DF,bj:BJ,zor:[1,2].map(k=>BOT[k]?zor(k):null)})"
    x,P=ac(b,False,['Ali','Berk','Cem']);h,g,c=P
    g.evaluate("()=>{DF=2;BJ=1}");h.evaluate("()=>{DF=2}");c.evaluate("()=>showMenu()");h.wait_for_timeout(1500)
    bak('3 kişi, Cem çıktı',h.evaluate(DU),{'ev':True,'df':2,'bj':0,'zor':[None,1]});c.close()
    cik(P[:2],'()=>showMenu()');g.wait_for_function("()=>OL.on&&!OL.g",timeout=15000);g.wait_for_timeout(500)
    bak('3 kişi, ev sahibi de çıktı',g.evaluate(DU),{'ev':True,'df':1,'bj':0,'zor':[1,1]})
    g.evaluate("()=>showMenu()");g.wait_for_timeout(900);bak('menüde kişisel ayar',g.evaluate("()=>[DF,BJ]"),[2,1]);x.close()
    x,P=ac(b,False,['Ali','Berk'],iki=1);h,g=P;g.evaluate("()=>{DF=0;BJ=0}")
    bak('2 kişi + bot',h.evaluate(DU),{'ev':True,'df':2,'bj':1,'zor':[None,2]})
    cik(P,'()=>showMenu()');g.wait_for_function("()=>OL.on&&!OL.g",timeout=15000);g.wait_for_timeout(500)
    bak('2 kişi + bot, ev sahibi çıktı',g.evaluate(DU),{'ev':True,'df':2,'bj':1,'zor':[2,1]})
    g.evaluate("()=>showMenu()");g.wait_for_timeout(900);bak('menüde kişisel ayar (2)',g.evaluate("()=>[DF,BJ]"),[0,0]);x.close()
def S(b,n):
    if n in '89':return S8(b,n)
    if n=='b':return SB(b)
    A=['Ali','Berk','Cem','Deniz']
    if n in('1','2','3','4','5','6'):
        x,P=ac(b,False,A[:3]);h=P[0]
        if n=='1':ad='son tur, ev sahibi eleniyor, Menüye Dön';h.evaluate(KUR,[SON,2,0]);[p.evaluate('()=>{__t0=performance.now()}') for p in P];h.wait_for_timeout(300);h.evaluate('()=>__go(0)');h.wait_for_timeout(9000);cik(P,"()=>{const e=document.querySelector('.ovl.el .b2');e?e.click():showMenu()}");h.wait_for_timeout(9000)
        if n=='2':ad='son tur, ev sahibi eleniyor, hiçbir şeye basmıyor';h.evaluate(KUR,[SON,2,0]);h.wait_for_timeout(300);h.evaluate('()=>__go(0)');h.wait_for_timeout(15500)
        if n=='3':ad='3. tur, ev sahibi eleniyor, hiçbir şeye basmıyor (sıra Berk)';h.evaluate(KUR,[3,2,0]);h.wait_for_timeout(300);h.evaluate('()=>__go(0)');h.wait_for_timeout(14500)
        if n=='4':ad='son tur, misafir Berk eleniyor';h.evaluate(KUR,[SON,2,1]);h.wait_for_timeout(300);h.evaluate('()=>__go(1)');h.wait_for_timeout(13500)
        if n=='5':ad='3. tur, Cem bölge aldıktan hemen sonra ev sahibi çıkıyor (sıra Ali botu ya da Berk, Cem DEĞİL)';h.evaluate(KUR,[3,2,0]);h.wait_for_timeout(300);h.evaluate('()=>__go(3)');h.wait_for_timeout(500);cik(P,'()=>showMenu()');h.wait_for_timeout(9000)
        if n=='6':ad='son tur, kale yıkılırken ev sahibi çıkıyor (maç bitmeli, kale Cemin)';h.evaluate(KUR,[SON,2,0]);h.wait_for_timeout(300);h.evaluate('()=>__go(0)');h.wait_for_timeout(500);cik(P,'()=>showMenu()');h.wait_for_timeout(16500)
    else:
        x,P=ac(b,True,A);h=P[0];ad='2v2 son tur, Cem oynarken ev sahibi çıkıyor (sonra yalnız sıradaki son oyuncu oynamalı)'
        h.evaluate("""()=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());ph='war';round=ROUNDS;oi=2;turn=ord[2];RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=200;r.hz=0;r.hp=i<4?3:0});renderOrd();draw();OLH.snap();gt(step,300)}""");h.wait_for_timeout(1500);BKL=P[1].evaluate("()=>[NM[ord[2]],NM[ord[3]]]");cik(P,'()=>showMenu()');h.wait_for_timeout(5000)
        # yeni ev sahibinde turu hızla ilerlet
        for i in range(5):
            for p in P[1:]:p.evaluate("()=>{if(OL.on&&!OL.g&&ph=='war'){stopSel();GID++;document.querySelectorAll('.ovl').forEach(e=>e.remove());adv()}}")
            h.wait_for_timeout(900)
    goster(n+' '+ad,P,A);D=[p.evaluate("()=>({iz:__iz,round,end:!!document.querySelector('.ovl.end'),host:OL.on&&!OL.g})") for p in P];x.close()
    st=[z for d in D for z in d['iz'] if len(z)>1 and z[1]=='step0'];kalan=D[1:] if n in '1567' else D
    if n in '1246' and any(z[2]<=SON for z in st):HATA.append(n+': son tur bittiği hâlde birine yeni hak verildi: %s'%st)
    if n in '12467' and not all(d['end'] for d in kalan):HATA.append(n+': maç bitmedi')
    if n in '1246' and any(z[1]=='elimScreen' for d in kalan for z in d['iz'] if len(z)>1):HATA.append(n+': maç biterken ELENDİN ekranı açıldı')
    if n=='3' and not any(z[2:]==[4,'Berk'] for z in st):HATA.append('3: elenen ev sahibi düğmeye basmadan sıra geçmedi: %s'%st)
    if n=='5' and (not st or st[0][3]=='Cem' or st[0][2]!=3):HATA.append('5: hamlesi biten oyuncuya yeniden sıra geldi: %s'%st)
    if n=='7':
        q=[z[3].split('/ad ')[1] for z in D[1]['iz'] if len(z)>1 and z[1]=='step0' and z[2]==SON4]
        # koltuklar karışır: sıra çıkan Ali'deyse onun yerine geçen bot oynar
        q=['Ali' if a not in A+['Sen'] else a for a in q]
        if q!=BKL:HATA.append('7: devirden sonra son turun sırası yanlış: %s, beklenen %s'%(q,BKL))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n in SEC:
        try:S(b,n)
        except Exception as e:HATA.append('%s: senaryo çalışmadı: %s'%(n,str(e)[:300]))
    b.close()
s.shutdown()
for h in HATA:print('  HATA:',h)
print('SONUÇ:','BAŞARISIZ (%d)'%len(HATA) if HATA else 'TAMAM');sys.exit(1 if HATA else 0)
