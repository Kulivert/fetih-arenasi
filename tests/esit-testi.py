#!/usr/bin/env python3
"""Harita soru ekranından sonra değişir ve sıradaki adım bütün telefonlarda aynı anda başlar (v7.05).

Kullanım: python3 -I tests/esit-testi.py [2v2] [3] [bot] [kopuk] [puan]   (boşsa hepsi; her bölüm ayrı ayrı ve yan yana çalıştırılabilir)
  2v2, 3   online maçta bir telefon yavaştır (zamanlayıcıları gecikir, işlemcisi sık sık takılır). Üç saldırı oynanır:
           hiçbir ekranda soru ya da sonuç açıkken bölge ve puan değişmez; sıradaki saldırı yavaş telefon haritayı görmeden başlamaz;
           soru bütün ekranlarda aynı anda açılır
  bot      botlu maçta yavaş telefonda harita soru ekranının arkasında değişmez
  puan     oda sahibi puan sayılırken çıkarsa yeni oda sahibinin üst satırında eski puan kalmaz
  kopuk    bir telefon hiç cevap vermezse maç kilitlenmez, bekleme en çok birkaç saniyedir ve ikinci seferden sonra beklenmez
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import os,sys,json
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BOL=['2v2','3','bot','kopuk','puan'];SEC=sys.argv[1:] or BOL;assert all(x in BOL for x in SEC),BOL;sys.argv=[sys.argv[0],'0']
T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};exec(T[:T.index('def S8(')],G);HATA=G['HATA']
AD=['Ali','Berk','Cem','Deniz']
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False)[:900],flush=True)
    if not ok:HATA.append(ad)
# yavaş telefon: uzun zamanlayıcılar 1,6 kat geç çalışır, işlemci her saniye 250 ms takılır
YAVAS="()=>{const o=window.setTimeout.bind(window);window.setTimeout=(f,t,...a)=>o(f,t>=300?t*1.6:t,...a);setInterval(()=>{const b=performance.now()+250;while(performance.now()<b);},1000)}"
# her karede: soru açık mı, bölgeler ve puanlar değişti mi. Kendi kendine oynar: saldıran bilir, savunan __bil doğruysa bilir
KAYIT="""()=>{MV=1;mute=false;document.querySelectorAll('#gir,#egt').forEach(e=>e.remove());window.__bil=0;window.__ih=[];window.__ac=[];window.__ha=[];window.__sl=[];let a0=null,s0=null;
 const acik=()=>!['','none'].includes($('q').style.display),im=()=>RG.map(r=>r.o+':'+r.v+':'+r.hp).join()+'|'+bonus.join();
 const k=()=>{const a=acik(),s=im(),t=Date.now();if(ph=='war'){if(s0!==null&&s!==s0){__ha.push(t);if(a||a0)__ih.push([t,$('q').className,($('qa')||{}).className||''])}}a0=a;s0=s;requestAnimationFrame(k)};requestAnimationFrame(k);
 /* açılış anı ekran kartı olmayan deneme makinesinin çizim hızından etkilenmesin diye karede değil, açıldığı anda alınır */
 let o0=acik();new MutationObserver(()=>{const a=acik();if(a&&!o0&&ph=='war')__ac.push(Date.now());o0=a}).observe($('q'),{attributes:true,attributeFilter:['style']});
 const m0=atkMark;atkMark=function(...x){__sl.push(Date.now());return m0(...x)};
 setInterval(()=>{const d=$('q');if(ph!='war')return;if(acik()){const qa=$('qa');if(qa&&!qa.classList.contains('spec')&&!qa.classList.contains('rv')&&!d.dataset.fin){const t=(d.querySelector('.sq-t')||{textContent:''}).textContent.trim(),q=Q.find(z=>z[0]===t);if(q){const B=[...qa.children],w=turn==0||__bil;const b=B.find(b=>(b.dataset.a===String(q[1]))==!!w&&!b.disabled);b&&b.click()}}
   else if($('np')&&!d.dataset.sent){d.dataset.sent=1;document.dispatchEvent(new KeyboardEvent('keydown',{key:turn==0?'5':'9'}));document.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}))}}
  else{delete d.dataset.sent;if(svg.classList.contains('sel')&&!busy&&turn==0){const c=RG.findIndex((r,i)=>r.g.classList.contains('can')&&!r.cap);if(c>=0)pick(c)}}},150)}"""
BAS="""n=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='war';round=2;elim=OWN().map(()=>false);bonus=OWN().map(()=>0);JK.forEach(a=>a.fill(0));
 RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.v=r.cap?1000:200;r.hz=0;r.hp=i<n?3:0;r.sh=0;r.km=0});ord=OWN();oi=0;busy=false;renderOrd();step()}"""
def mac(b,m4):
    n=4 if m4 else 3;et='%d kişi'%n;x,P=G['ac'](b,m4,AD[:n]);h=P[0];ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(q)] for q in ad]
    for p in S:p.evaluate(KAYIT)
    S[n-1].evaluate(YAVAS);h.evaluate(BAS,n)
    # 1. saldırı: savunan bilemez. 2. ve 3.: ikisi de bilir, tahmin sorusu ve ferman gelir
    h.wait_for_function("()=>oi>=1",timeout=45000);[p.evaluate("()=>{__bil=1}") for p in S]
    h.wait_for_function("()=>oi==(ord.length>3?3:0)",timeout=90000);h.wait_for_timeout(1500)
    R=[p.evaluate("()=>({ih:__ih,ac:__ac,ha:__ha,sl:__sl})") for p in S];t0=R[0]['sl'][0]-50
    for i,r in enumerate(R):
        g=[z for z in r['ih'] if z[0]>t0];bak('%s: %s ekranında soru açıkken harita değişmiyor%s'%(et,ad[i],' (yavaş telefon)' if i==n-1 else ''),not g and len([z for z in r['ha'] if z>t0])>=3,[g,r['ha']])
    # sıradaki saldırı: yavaş telefon önceki sonucu haritada gördükten sonra başlar
    sl=[z for z in R[0]['sl'] if z>t0][:3];Y=R[n-1]['ha'];F=[]
    for a,z in zip(sl,sl[1:]):
        g=[y for y in Y if a<y<z+4000];F.append(z-g[0] if g else None)
    bak('%s: sıradaki saldırı yavaş telefon haritayı gördükten sonra başlıyor'%et,len(sl)==3 and all(f is not None and f>=700 for f in F),[F,sl,Y])
    AC=[]
    for a in sl:
        L=[next((y for y in r['ac'] if y>a),None) for r in R];AC.append(max(L)-min(L) if None not in L else None);print('   ',ad,[y and y-a for y in L],flush=True)
    print('  soru açılışları arasındaki en büyük fark (ms):',AC,'· harita görüldükten sonraki bekleme (ms):',F,flush=True)
    bak('%s: soru bütün ekranlarda aynı anda açılıyor'%et,None not in AC and max(AC)<=400,AC);x.close()
def bot(b):
    x,P=G['ac'](b,False,AD[:3]);h=P[0];h.evaluate("()=>{try{OLH.leave()}catch(e){}}");h.wait_for_timeout(500)
    h.evaluate("()=>{M4REQ=false;document.querySelectorAll('.ovl').forEach(e=>e.remove());$('menu').style.display='none';start();setTimeout(()=>{jsClose&&jsClose()},50)}");h.wait_for_timeout(600)
    # haritada kale yok: kalesi düşen oyuncuda ELENDİN ekranı açılır ve botlu maç seçim yapılana kadar durur (kale düşmesinin denemesi sira-testi 8)
    h.evaluate(KAYIT);h.evaluate(YAVAS);h.evaluate("n=>{("+BAS+")(n);RG.forEach(r=>{r.cap=false;r.hp=0})}",3);h.wait_for_function("()=>oi>=1",timeout=45000);h.evaluate("()=>{__bil=1}")
    # takılırsa ne zaman nerede durduğu yazılır (her değişiklik: saniye, tur, sıra, soru ekranı)
    h.evaluate("()=>{window.__iz=[];const t0=performance.now();let o='';setInterval(()=>{const q=$('q'),y=[round,oi,turn,ph,busy,q.style.display,q.innerText.replace(/\\s+/g,' ').slice(0,70),[...document.querySelectorAll('.ovl,.cfm')].map(e=>e.className).join()].join(' ; ');if(y!=o){o=y;__iz.push(Math.round((performance.now()-t0)/1000)+' '+y)}},200)}")
    try:h.wait_for_function("()=>round>2",timeout=70000)
    except Exception:return bak('bot: maç ilerliyor',False,h.evaluate("()=>__iz.slice(-12)"))
    h.wait_for_timeout(500)
    r=h.evaluate("()=>[OL.on,__ih,__ha]");bak('bot: yavaş telefonda soru açıkken harita değişmiyor',not r[0] and not r[1] and len(r[2])>=2,r);x.close()
def kopuk(b):
    x,P=G['ac'](b,False,AD[:3]);h=P[0];h.evaluate(BAS,3);h.wait_for_timeout(1500);[p.evaluate("()=>{$('q').style.display='none'}") for p in P]
    K="()=>new Promise(r=>{const t=performance.now();esit(300,()=>r(Math.round(performance.now()-t)))})";h.evaluate("()=>{GID++;stopSel()}");r=[h.evaluate(K)]
    # ilk konuğun bağlantısı, oda sahibi fark etmeden susar
    P[1].evaluate("()=>{window.__cut=true}");r+=[h.evaluate(K) for _ in range(4)];P[1].evaluate("()=>{window.__cut=false}");r.append(h.evaluate(K))
    print('  bekleme süreleri (ms):',r,flush=True)
    bak('kopuk: herkes bağlıyken bekleme kısa',r[0]<900,r);bak('kopuk: cevap vermeyen telefon maçı kilitlemiyor, iki kezden sonra beklenmiyor',all(2500<=z<3300 for z in r[1:3]) and all(z<900 for z in r[3:5]),r);x.close()
def puan(b):
    x,P=G['ac'](b,True,AD);h=P[0];h.evaluate(BAS,4);h.wait_for_timeout(3500)
    h.evaluate("()=>{stopSel();RG.forEach((r,i)=>{if(!r.cap)r.v=300});draw()}");h.wait_for_timeout(450);h.evaluate("()=>showMenu()")
    n=None
    for _ in range(40):
        P[1].wait_for_timeout(250);n=next((p for p in P[1:] if p.evaluate("()=>OL.on&&!OL.g")),None)
        if n:break
    r=n and n.evaluate("()=>OWN().map(i=>[+bc(i).querySelector('b').textContent,SH[i],SC(i)])");bak('puan: devirden hemen sonra yeni oda sahibinin üst satırı doğru',bool(r) and all(a==b==c for a,b,c in r) and r[0][2]>1500,r);x.close()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio','--autoplay-policy=no-user-gesture-required'])
    for s in SEC:
        {'2v2':lambda:mac(b,True),'3':lambda:mac(b,False),'bot':lambda:bot(b),'kopuk':lambda:kopuk(b),'puan':lambda:puan(b)}[s]()
    b.close()
print('SONUÇ:','%d HATA'%len(HATA) if HATA else 'TAMAM');sys.exit(1 if HATA else 0)
