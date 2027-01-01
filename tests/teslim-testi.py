#!/usr/bin/env python3
"""Teslim Ol ve rakipsiz kalma testi (v1.0): kim ne zaman teslim olabilir, maç ne zaman biter, ödül ve kupa bildirimi doğru mu.

Kullanım: python3 -I tests/teslim-testi.py [bölümler, boşsa hepsi] [--resim KLASÖR]
Bölümler (yan yana çalıştırılabilir):
  düğme     online maçta "Menüye Dön" yerine Teslim Ol çıkar; cezasız hak yalnızca 3. savaş turundan sonra geride olanındır
  erken     erken bırakan 20 altın kaybeder, dönemez, ayrılmış sayılır; internet yokken eski çıkış yolu açılır
  takım     2v2: biri teslim olunca maç sürer, arkadaşı da olunca hemen biter; teslim olan dönemez
  sahip     2v2: oda sahibi teslim olur, oyun devredilir, arkadaşı da teslim olunca rakipler kazanır
  çıkış     2v2: rakiplerin ikisi de çıkarsa 30 saniye beklenir; dönen olursa maç sürer, olmazsa biter
  üç        3 kişilik: iki kişi kalınca teslim olunur, maç hemen biter; iki rakip çıkarsa kalan kazanır
  sırayla   3 kişilikte ilk teslim olanın yerine bot geçer, ikincide son kalan hemen kazanır
  kopma     bağlantısı kopan oda sahibi kendini galip sayamaz
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import json,os,sys
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];RES=None
if '--resim' in A:i=A.index('--resim');RES=A[i+1];del A[i:i+2];os.makedirs(RES,exist_ok=True)
BOL=['düğme','erken','takım','sahip','çıkış','üç','sırayla','kopma'];SEC=A or BOL;assert all(x in BOL for x in SEC),BOL;sys.argv=[sys.argv[0],'0']
T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};exec(T[:T.index('def S8(')],G);HATA=G['HATA']
AD=['Ali','Berk','Cem','Deniz']
# maç bileti açılır, sonucu __mc'ye yazılır; saat ileri alınabilir (__ek)
G['MOCK']=G['MOCK'].rstrip()[:-1]+""";{/* sekmeler aynı tarayıcı kaydını paylaşır; oturum kaydı her oyuncuda ayrı olmalı */const P=Storage.prototype,K={};for(const k of['getItem','setItem','removeItem']){const o=P[k];P[k]=function(n,v){if(n!='fa_sess')return o.apply(this,arguments);if(k=='getItem')return n in K?K[n]:null;if(k=='setItem')K[n]=String(v);else delete K[n]}}}const r=Date.now.bind(Date);window.__ek=0;Date.now=()=>r()+__ek;window.__mc=[];window.__pen=0;S.matchOpen=async()=>'bilet-'+UID;S.matchClose=async(t,o)=>{__mc.push([t,o]);return{gold:500,added:o.place==1?84:23,xp:900,xadd:30}};
 const w=()=>{if(window.walPen&&!walPen.__t){const o=walPen;window.walPen=function(n){__pen+=n;return Promise.resolve(null)};walPen.__t=1}};w();
 window.__nt=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(e=>{if(e.nodeType==1&&/(^| )(nt|ntf)( |$)/.test(e.className)&&e.tagName=='DIV')__nt.push(e.innerText.replace(/\\s+/g,' ').trim())}))).observe(document.body,{childList:true,subtree:true})}"""
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False)[:900],flush=True)
    if not ok:HATA.append(ad)
def resim(p,ad):
    if RES:p.bring_to_front();p.wait_for_timeout(700);p.screenshot(path='%s/%s.png'%(RES,ad))# arkadaki sekme çizilmez, açılış hareketi bitsin
# savaş ortası: tur r, koltuk s sırada, oyuncu puanları P (her oyuncunun bölge değeri), E elenenler
KUR="""([r,V,E])=>{GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});
 const n=V.length;ph='war';round=r;ord=OWN();RB0=0;oi=0;turn=0;elim=V.map((v,i)=>E.includes(i));const L=V.map((v,i)=>i).filter(i=>!E.includes(i));RG.forEach((q,i)=>{const o=L[i%L.length];q.o=o;q.cap=i<L.length;q.v=V[o];q.hz=0;q.hp=i<L.length?3:0;q.sh=0;q.km=0;q.ruin=-1});bonus=V.map(()=>0);
 STS.forEach((s,i)=>Object.assign(s,{q:9,ok:5+i,rg:1,dw:2}));busy=true;renderOrd();draw();glow();OLH.snap()}"""
def ac(b,m4,V,E=[],r=4,n=None):
    x,P=G['ac'](b,m4,AD[:n or(4 if m4 else 3)]);h=P[0]
    for p in P:p.evaluate("()=>{document.querySelectorAll('#gir,#egt,#gacv').forEach(e=>e.remove());window.__fl=0;const o=document.body.appendChild;document.body.appendChild=function(e){if(/(^| )fly( |$)/.test(e.className)&&/^[-−]/.test(e.textContent))__fl++;return o.call(this,e)}}")# #gacv: sahte e-posta hesabının Google penceresi
    ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(q)] if q in AD else None for q in ad]
    kur(S,V,E,r);return x,S,ad
def kur(S,V,E=[],r=4):
    for p in S:p and p.evaluate("()=>{__ek=180000}")
    S[0].evaluate(KUR,[r,V,E]);S[0].wait_for_timeout(5200)
# hak: cezasız teslim, ceza: 20 altın, menü: "Menüye Dön"
DUG="()=>{document.querySelectorAll('.cfm').forEach(e=>e.remove());gameMenu();const g=$('gex'),t=g.textContent;g.click();const m=document.querySelector('.cfm').textContent;document.querySelector('.cfm').remove();return t=='Menüye Dön'&&/çıkmak/.test(m)?'menü':t=='Teslim Ol'&&/Altın kaybetmezsin/.test(m)?'hak':t=='Teslim Ol'&&/20 altın kaybedersin/.test(m)?'ceza':t+m}"
def teslim(p,ad,res=None,cz=False):
    p.evaluate("()=>{document.querySelectorAll('.cfm').forEach(e=>e.remove());gameMenu()}");p.wait_for_timeout(300)
    if res:resim(p,res+'-menu')
    p.locator('#gex').click();p.wait_for_timeout(350);m=p.evaluate("()=>document.querySelector('.cfm').innerText.replace(/\\s+/g,' ')")
    if res:resim(p,res+'-onay')
    p.locator('.cfm .go').click();p.wait_for_function("()=>document.querySelector('#menu.mm')&&$('menu').style.display!='none'",timeout=5000);p.wait_for_timeout(700)
    z=p.evaluate("()=>({on:OL.on,oturum:localStorage.getItem('fa_sess'),devam:[...document.querySelectorAll('#menu button')].some(e=>e.offsetParent&&/Oturuma/.test(e.innerText)),mc:__mc,pen:__pen,end:!!document.querySelector('.ovl.end')})");o=z['mc'][0][1] if len(z['mc'])==1 else {}
    if cz:bak('%s erken bıraktı: ana menüde, oturum kaydı yok, 20 altın ceza, maç ödülü yok'%ad,not z['on'] and not z['oturum'] and not z['devam'] and z['pen']==20 and not z['mc'] and not z['end'],z);return m
    bak('%s teslim oldu: ana menüde, oturum kaydı yok, altın cezası yok, yenilen ödülü istendi'%ad,not z['on'] and not z['oturum'] and not z['devam'] and not z['pen'] and not z['end'] and o.get('place')==2 and o.get('ok',0)>0 and o.get('rg',0)>0,z);return m
SON="()=>({son:!!document.querySelector('.ovl.end'),ky:!!document.querySelector('.ovl.end.ky'),ph,q:$('q').style.display,rp:__rp,mc:__mc.map(x=>x[1].place),nt:__nt.slice(-4),ad:NM.slice(),sc:OWN().map(SC)})"
def son(p,ad,kazandi,kart,bek=6000):
    try:p.wait_for_function("()=>document.querySelector('.ovl.end')",timeout=bek)
    except Exception:pass
    p.wait_for_timeout(1900);z=p.evaluate(SON);bak('%s: maç bitti, %s, kartta "%s"'%(ad,'kazandı' if kazandi else 'kaybetti',kart),z['son'] and z['ky']==(not kazandi) and z['ph']=='over' and z['q']!='flex' and any(kart in t for t in z['nt']) and z['mc']==[1 if kazandi else z['mc'][0] if z['mc'] else 0],z);return z
def rapor(z,ad,ilk,gone):
    r=z['rp'][-1] if z['rp'] else None;bak('%s: kupa bildirimi doğru (kazanan başta, ayrılan: %d)'%(ad,len(gone)),bool(r) and set(r[1][:len(ilk)])==set(ilk) and sorted(r[2])==sorted(gone),[r,ilk,gone])
def dugme(b):
    x,S,ad=ac(b,True,[200,300,200,300])
    d=lambda:[p.evaluate(DUG) for p in S];v=d();bak('2v2, 4. tur: yalnızca gerideki takım cezasız',v==['hak','ceza','hak','ceza'],v)
    kur(S,[300,200,300,200],r=3);v=d();bak('2v2, 3. tur: herkese ceza',v==['ceza']*4,v)
    kur(S,[200,200,200,200],r=5);v=d();bak('2v2, eşitlik: herkese ceza',v==['ceza']*4,v)
    kur(S,[900,200,200,200],[2],r=4);v=d();bak('2v2, kalesi düşen menüye döner, öndeki cezalı, gerideki cezasız',v==['ceza','hak','menü','hak'],[v,S[0].evaluate("()=>[TSC(0),TSC(1)]")]);x.close()
    x,S,ad=ac(b,False,[200,300,250]);v=[p.evaluate(DUG) for p in S];bak('3 kişi, üçü de oyunda: herkese ceza',v==['ceza']*3,v)
    kur(S,[200,300,0],[2]);v=[p.evaluate(DUG) for p in S];bak('3 kişi, biri elendi: geride olan cezasız, elenen menüye döner',v==['hak','ceza','menü'],v);x.close()
    p=b.new_context(viewport={'width':932,'height':430}).new_page();p.add_init_script("localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')");p.goto(G['U']);p.wait_for_timeout(1500);p.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo,#gir,#egt').forEach(e=>e.remove());M4REQ=true;$('menu').style.display='none';start()}");p.wait_for_timeout(2500);p.evaluate("()=>{document.querySelectorAll('.jsel,.ovl').forEach(e=>e.remove());ph='war';round=5}")
    z=p.evaluate("()=>{document.querySelectorAll('.cfm').forEach(e=>e.remove());gameMenu();return[$('gex').textContent,ph,round]}");bak('botlu maçta Menüye Dön',z==['Menüye Dön','war',5],z);p.close()
def erken(b):
    x,S,ad=ac(b,True,[200,300,200,300],r=2);[p.evaluate("()=>{__ek=0}") for p in S];kod=S[0].evaluate("()=>OLH.sess().c")
    m=teslim(S[1],ad[1],'erken',True);bak('erken onay yazısı: 20 altın','20 altın kaybedersin' in m and 'ödülünü' not in m,m)
    S[1].evaluate("k=>OLH.join(k,'')",kod);S[1].wait_for_timeout(2500);z=S[1].evaluate("()=>({on:OL.on,m:$('menu').innerText.replace(/\\s+/g,' ').slice(0,400)})");bak('erken bırakan da dönemez',not z['on'] and 'teslim oldun' in z['m'],z)
    # maçın başında da hemen biter
    bak('ilk teslimden sonra maç sürer',not S[0].evaluate(SON)['son']);teslim(S[3],ad[3],None,True)
    for i in(0,2):z=son(S[i],ad[i],True,'teslim oldu',9000);rapor(z,ad[i],['u%d'%AD.index(ad[0]),'u%d'%AD.index(ad[2])],['u%d'%AD.index(ad[1]),'u%d'%AD.index(ad[3])])
    x.close()
    x,S,ad=ac(b,False,[200,300,250],r=2);p=S[1];p.evaluate("()=>{window.__cut=1;gameMenu()}");p.locator('#gex').click();p.locator('.cfm .go').click();p.wait_for_timeout(1200)
    z=p.evaluate("()=>[OL.on,(document.querySelector('.cfm')||{}).textContent||'']");bak('internet yokken eski çıkış penceresi açılır',z[0] and 'çıkmak istiyor' in z[1],z);p.locator('.cfm .nx').click();p.wait_for_timeout(900);bak('oradan menüye çıkılır',p.evaluate("()=>!OL.on&&!!document.querySelector('#menu.mm')"));x.close()
def takim(b):
    x,S,ad=ac(b,True,[300,200,300,200]);u=S[0].evaluate("()=>[OLH,0]&&NM.slice()")
    m=teslim(S[1],ad[1],'takim');bak('onay yazısı: dönüş yok, arkadaş sürdürür','geri dönemezsin' in m and 'Takım arkadaşın maça devam eder' in m,m)
    S[0].wait_for_timeout(4500);z=[p.evaluate("()=>({on:OL.on,end:!!document.querySelector('.ovl.end'),bot:BOT.slice(),nt:__nt.slice(-3)})") for p in(S[0],S[2],S[3])]
    bak('arkadaşı oyunda: maç sürer, yerine bot geçer, haber verilir',all(q['on'] and not q['end'] and any('TESLİM OLDU' in t for t in q['nt']) for q in z) and z[0]['bot'][1],z)
    k=S[0].evaluate("()=>JSON.stringify(Object.keys(OL))");kod=S[0].evaluate("()=>OLH.sess&&OLH.sess()?OLH.sess().c:null")
    S[1].evaluate("k=>OLH.join(k,'')",kod);S[1].wait_for_timeout(2500);z=S[1].evaluate("()=>({on:OL.on,m:$('menu').innerText.replace(/\\s+/g,' ').slice(0,400)})");bak('teslim olan aynı maça dönemez',not z['on'] and 'teslim oldun' in z['m'],[kod,z])
    # soru açıkken biter: kalan oyuncuların ekranı kapanır
    S[0].evaluate("()=>{const k=RG.findIndex((r,i)=>i>3&&r.o==3);battle(k,0,3,()=>{})}");S[2].wait_for_timeout(5200)
    m=teslim(S[3],ad[3]);bak('son kalan teslim olurken arkadaş yazısı çıkmaz','arkadaşın' not in m,m)
    for i in(0,2):
        z=son(S[i],ad[i],True,'%s ve %s teslim oldu'%(ad[1],ad[3]) if ad[1]<ad[3] else 'teslim oldu');resim(S[i],'takim-son-%d'%i);rapor(z,ad[i],['u%d'%AD.index(ad[0]),'u%d'%AD.index(ad[2])],[])
    x.close()
def sahip(b):
    x,S,ad=ac(b,True,[200,300,200,300]);teslim(S[0],ad[0]);S[1].wait_for_timeout(9000);z=[p.evaluate("()=>({on:OL.on,ev:OL.on&&!OL.g,end:!!document.querySelector('.ovl.end'),nt:__nt.slice(-5),sc:OWN().map(SC),e:elim.slice(),round})") for p in S[1:]]
    bak('oda sahibi teslim oldu: oyun devredildi, maç sürüyor',sum(q['ev'] for q in z)==1 and all(q['on'] and not q['end'] for q in z) and any('TESLİM OLDU' in t for q in z for t in q['nt']),z)
    ev=[p for p,q in zip(S[1:],z) if q['ev']][0]
    for p in S[1:]:p.evaluate("()=>{__ek=400000}")
    if S[2].evaluate("()=>!OLH.tesOlur()"):ev.evaluate("()=>{GID++;stopSel();const b=NM.indexOf('%s')<0?0:NM.indexOf('%s');OWN().forEach(k=>bonus[k]+=(k&1)==(b&1)?0:5000);busy=true;draw();OLH.snap()}"%(ad[2],ad[2]));ev.wait_for_timeout(4500)
    teslim(S[2],ad[2])
    for i in(1,3):z=son(S[i],ad[i],True,'teslim oldu',16000);rapor(z,ad[i],['u%d'%AD.index(ad[1]),'u%d'%AD.index(ad[3])],[])
    x.close()
def cikis(b):
    x,S,ad=ac(b,True,[200,300,200,300]);S[1].evaluate('()=>showMenu()');S[0].wait_for_timeout(6000);z=S[0].evaluate(SON);bak('rakiplerden biri çıktı: maç sürer',not z['son'] and not any('30 saniye' in t for t in z['nt']),z)
    kod=S[0].evaluate("()=>OLH.sess().c");S[3].evaluate('()=>showMenu()');S[0].wait_for_timeout(6000);z=[S[i].evaluate(SON) for i in(0,2)];bak('ikisi de çıktı: 30 saniye haberi iki ekranda',all(any('30 saniye içinde' in t for t in q['nt']) and not q['son'] for q in z),z);resim(S[0],'cikis-haber')
    S[1].evaluate("k=>OLH.join(k,'',1)",kod);S[1].wait_for_timeout(5000);S[0].evaluate("()=>{__ek+=40000}");S[0].wait_for_timeout(6500);z=S[0].evaluate(SON);bak('biri döndü: maç sürer',not z['son'] and S[1].evaluate("()=>OL.on&&OL.st"),z)
    S[1].evaluate('()=>showMenu()');S[0].wait_for_timeout(7000);z=S[0].evaluate(SON);bak('süre dolmadan bitmez',not z['son'],z);S[0].evaluate("()=>{__ek+=33000}")
    for i in(0,2):z=son(S[i],ad[i],True,'oyundan ayrıldı',9000);rapor(z,ad[i],['u%d'%AD.index(ad[0]),'u%d'%AD.index(ad[2])],['u%d'%AD.index(ad[1]),'u%d'%AD.index(ad[3])]);bak('%s: çıkan takım önde olsa da puanı kazananı geçmez, eksi puan uçmaz'%ad[i],z['sc'][0]+z['sc'][2]>z['sc'][1]+z['sc'][3] and S[i].evaluate('()=>__fl')==0,[z['sc'],S[i].evaluate('()=>__fl')]);resim(S[i],'cikis-son-%d'%i)
    S[3].evaluate("k=>OLH.join(k,'',1)",kod);S[3].wait_for_timeout(4500);z=S[3].evaluate("()=>({on:OL.on,m:$('menu').innerText.replace(/\\s+/g,' ').slice(0,200)})");bak('biten maça dönülmez',not z['on'],z);x.close()
def uc(b):
    for s in(0,1):# teslim olan: oda sahibi / konuk; 2 elenmiş izliyor
        V=[300,300,0];V[s]=200;x,S,ad=ac(b,False,V,[2]);d=1-s;teslim(S[s],ad[s]);z=son(S[d],ad[d],True,ad[s]+' teslim oldu',16000);rapor(z,ad[d],['u%d'%AD.index(ad[d])],[]);son(S[2],ad[2],False,ad[s]+' teslim oldu',16000);resim(S[2],'uc-izleyen-%d'%s);x.close()
    x,S,ad=ac(b,False,[200,300,300]);S[1].evaluate('()=>showMenu()');S[2].evaluate('()=>showMenu()');S[0].wait_for_timeout(5000);z=S[0].evaluate(SON);bak('3 kişi, iki rakip çıktı: bekleniyor',not z['son'] and any('30 saniye' in t for t in z['nt']),z)
    S[0].evaluate("()=>{__ek+=33000}");z=son(S[0],ad[0],True,'oyundan ayrıldı',9000);rapor(z,ad[0],['u0'],['u1','u2']);x.close()
def sirayla(b):
    """3 gerçek oyuncu sırayla teslim olur: ilkinin yerine bot geçer, maç sürer; ikincide son kalan hemen kazanır. Baştan bot varsa tek kalan da hemen kazanır."""
    KIM="()=>[OL.on,ph,[1,2].filter(s=>OL.rem[s]).length,[1,2].filter(s=>BOT[s]).length]"
    for k in(0,1):# ilk teslim olan: oda sahibi / konuk
        x,S,ad=ac(b,False,[200,300,250],r=2);[p.evaluate("()=>{__ek=0}") for p in S];teslim(S[k],ad[k],None,True);o=1-k;S[2].wait_for_timeout(4500);v=[S[i].evaluate(SON)['son'] for i in(o,2)];n=sorted(S[i].evaluate(KIM)[2:] for i in(o,2))
        bak('ilk teslimden sonra iki kişi sürdürür, yalnızca bir bot var (ilk çıkan: %s)'%('oda sahibi' if k==0 else 'konuk'),not any(v) and [1,1] in n,[v,n])
        teslim(S[o],ad[o],None,True);z=son(S[2],ad[2],True,ad[0]+' ve '+ad[1]+' teslim oldu' if k else ad[1],9000);rapor(z,ad[2],['u%d'%AD.index(ad[2])],['u%d'%AD.index(ad[i]) for i in sorted((k,o))]);x.close()
    x,S,ad=ac(b,False,[300,200,250],r=2,n=2);g=[i for i in range(1,3) if S[i]][0];bak('baştan bir bot var',[i for i in range(3) if not S[i]]!=[],ad);teslim(S[g],ad[g],None,True);son(S[0],ad[0],True,ad[g],9000);x.close()
def kopma(b):
    x,S,ad=ac(b,False,[200,300,300]);S[0].evaluate("()=>{window.__cut=1;window.__left&&__left()}");me=S[0].evaluate("()=>__me");[p.evaluate("g=>__kn.forEach(k=>{if(k.o.var&&k.g==g)k.o.var(g,-1,0)})",me) for p in S[1:]];S[0].wait_for_timeout(3000);S[0].evaluate("()=>{__ek+=60000}");S[0].wait_for_timeout(9000);z=S[0].evaluate("()=>({son:!!document.querySelector('.ovl.end'),rem:OL.rem.map(x=>!!x)})");bak('bağlantısı kopan oda sahibinde maç bitmez',not z['son'],z)
    S[1].wait_for_timeout(12000);z=[p.evaluate("()=>({on:OL.on,ev:OL.on&&!OL.g,son:!!document.querySelector('.ovl.end')})") for p in S[1:]];bak('kalanlar oyunu devralıp sürdürür',sum(q['ev'] for q in z)==1 and not any(q['son'] for q in z),z);x.close()
IS={'düğme':dugme,'erken':erken,'takım':takim,'sahip':sahip,'çıkış':cikis,'üç':uc,'sırayla':sirayla,'kopma':kopma}
with G['sync_playwright']() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else pw.chromium.launch(channel='chrome')
    for s in SEC:
        try:IS[s](b)
        except Exception as e:bak(s+' bölümü tamamlandı',False,str(e)[:600])
    b.close()
print('SONUÇ:','BAŞARILI' if not HATA else 'BAŞARISIZ (%d)'%len(HATA));sys.exit(1 if HATA else 0)
