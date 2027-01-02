#!/usr/bin/env python3
"""Üç ve dört gerçek oyunculu maç testi: her oyuncunun ekranında, sesinde ve sırasında doğru şey var mı.

Kullanım: python3 -I tests/takim-testi.py [bölümler, boşsa hepsi] [--resim KLASÖR]
Bölümler (her biri ayrı ayrı ve yan yana çalıştırılabilir):
  0 1 2 3   saldıran koltuk: seçim, sıra göstergesi, şıklı ve tahmin sorusu, müzik, kategori ustalığı
  üç        üç oyunculu maçta seçim ve sıra göstergesi
  bitiş     fetih efekti ve maç sonu müziği (görünüm bilgisi geç gelse de)
  joker     takım savaşında joker seçimi, Sabotaj, Kalkan ve joker rozetleri
  arma      takım savaşında arma seçimi, renk tonları ve hedef önerisi
  ödül      kalesi düşüp çıkan oyuncu ceza almaz, ödülünü maç sonuçlanınca ana menüde görür
  görünüm   her jokerin rozeti yalnızca görmesi gerekenlere, doğru anda çıkar ("görünüm 3", "görünüm 2v2" ya da "görünüm bot": tek parça)
  sohbet    mesajlar her ekranda doğru oyuncuda
  altın     altın soruyu herkes cevaplar
  bot       botlu maçta sıra göstergesi
  devir     jokerler maçtan maça karışmaz, oda sahibi ayrılınca kaybolmaz; joker ekranı açıkken kopma, dönüş ve devir
  yer       sıra şeridi, duyurusu ve bekleme rozeti hiçbir telefonda bölgeleri ve hedef etiketlerini örtmez ("yer 3" ya da "yer 2v2": tek harita)
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import os,re,sys,json
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];RES=None
if '--resim' in A:i=A.index('--resim');RES=A[i+1];del A[i:i+2]
BOL=['0','1','2','3','üç','bitiş','joker','arma','ödül','görünüm','sohbet','altın','bot','devir','yer'];TEK=A[1] if len(A)==2 and A[0] in('yer','görünüm') and A[1] in('3','2v2','bot') else None;HAR=[TEK=='2v2'] if TEK else [False,True];A=A[:1] if TEK else A;SEC=A or BOL;assert all(x in BOL for x in SEC),BOL;sys.argv=[sys.argv[0],'0']
T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};exec(T[:T.index('def S8(')],G);HATA=G['HATA']
AD=['Ali','Berk','Cem','Deniz']
KUR="""o=>{GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});
 ph='war';round=2;ord=[0,1,2,3];oi=o;turn=o;elim=[false,false,false,false];RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=200;r.hz=0;r.hp=i<4?3:0;r.sh=0;r.km=0});JK.forEach(a=>a.fill(0));busy=true;renderOrd();draw();glow();OLH.snap();
 const d=(o+1)%4,k=RG.findIndex((r,i)=>i>3&&r.o==d);window.__son=null;setTimeout(()=>battle(k,o,d,(a,b)=>{window.__son=[a,b]}),600);return d}"""
EKR="""()=>{const q=$('q'),a=q.style.display=='flex',v=[...q.querySelectorAll('.vs .vp')].map(e=>e.querySelector('.vn').textContent.trim()+(e.querySelector('.vr')?'/'+e.querySelector('.vr').textContent.trim():''));
 return{acik:a,v,yon:!!q.querySelector('.sq-vs'),fz:(q.querySelector('.sq-fz')||{}).textContent||'',tahmin:!!q.querySelector('.sq-nd,.sq-en')&&!$('qa'),sonuc:!!q.querySelector('#qa.rv,.good'),muz:musK()}}"""
DOGRU="()=>{const t=$('q').querySelector('.sq-t').textContent.trim(),q=Q.find(z=>z[0]===t);[...$('qa').children].find(b=>b.dataset.a===String(q[1])).click()}"
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False),flush=True)
    if not ok:HATA.append(ad)
def hazirla(P):
    for p in P:p.evaluate("()=>{MV=1;mute=false;document.querySelectorAll('#gir,#egt').forEach(e=>e.remove());if(!window.__ust){window.__ust=[];const o=mstAdd;mstAdd=ok=>{__ust.push(!!ok);return o(ok)}}}")
FX=['fx_anka','fx_buz',None,'fx_dalga'];MU=['mu_ejder','mu_canlar','mu_mehter','mu_epik']
class Takili:
    # her sayfa açılırken kendi takılı müziğini ve efektini kayıtlı cüzdanından okur
    def __init__(s,b):s.b=b
    def new_context(s,**k):
        x=s.b.new_context(**k);y=x.new_page;n=[0]
        def ac():
            q=y();i=n[0];n[0]+=1;q.add_init_script("localStorage.setItem('fa_wal',JSON.stringify(%s))"%json.dumps({'g':0,'own':[],'eq':{a:v for a,v in(('mu',MU[i]),('fx',FX[i])) if v},'u':None}));return q
        x.new_page=ac;return x
def bitis(b):
    # herkes kendi zafer müziğini duyar; fetih efekti bölgeyi alan oyuncunun kendi efektidir
    M0=G['MOCK'];G['MOCK']=M0.rstrip()[:-1]+';const F=%s;S.looksGet=async l=>l.map(id=>({id,avatar:null,photo:null,frame:null,fx:F[id]||null}))}'%json.dumps({'u%d'%i:f for i,f in enumerate(FX)})
    x,P=G['ac'](Takili(b),True,AD);G['MOCK']=M0;h=P[0];hazirla(P);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad];mu=[MU[AD.index(n)] for n in ad];fx=[FX[AD.index(n)] for n in ad]
    for p in S:p.evaluate("()=>{window.__p=[];window.__f=[];const o=play;play=function(n){const r=o(n);if(/^(mu_|zafer|yenilgi)/.test(n))__p.push([n,!!r]);return r};const f=document.body.appendChild;document.body.appendChild=function(e){if(e.className=='cfxc')__f.push(1);return f.call(this,e)}}")
    h.evaluate("()=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='war';round=2;ord=[0,1,2,3];elim=[false,false,false,false];RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=200;r.hz=0;r.hp=i<4?3:0;r.sh=0;r.km=0});busy=true}")
    for o in range(4):
        for p in S:p.evaluate("()=>{__f.length=0}")
        h.evaluate("o=>{oi=o;turn=ord[o];renderOrd();draw();glow();OLH.snap()}",o);h.wait_for_timeout(500)
        h.evaluate("()=>{take(RG.findIndex((r,i)=>i>3&&!r.cap&&r.o==(turn+1)%4));OLH.snap()}");h.wait_for_timeout(900)
        F=[p.evaluate("()=>__f.length") for p in S];bak('fetih: %s aldı, efekt %s'%(ad[o],fx[o] or 'yok'),F==[1 if fx[o] else 0]*4,F)
    for w in(0,1):
        for p in S:p.evaluate("()=>{__p.length=0;document.querySelectorAll('.ovl').forEach(e=>e.remove());vicStop()}")
        h.evaluate("w=>{ph='war';round=ROUNDS+1;GOLD=0;bonus=[0,0,0,0];bonus[w]=9000;oi=0;step()}",w);h.wait_for_timeout(2600)
        for i,p in enumerate(S):
            L=p.evaluate("()=>__p");bek=[[mu[i],True]] if i%2==w else [['yenilgi',True]];bak('maç sonu: %s %s'%(ad[i],'kendi zafer müziğini duyuyor' if i%2==w else 'yenilgi sesini duyuyor'),L==bek,[bek,L])
    x.close()
# bir oyuncu bölge seçerken herkes kimin seçtiğini, süreyi ve hedefleri görmeli; sıra değişince kart bir kez çıkmalı
SKZ="()=>{window.__sk=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(e=>{if(e.id=='sck')__sk.push(e.innerText.replace(/\\s+/g,' ').trim())}))).observe(document.body,{childList:true})}"
ST="()=>{const s=$('st');return{ust:s.style.display=='flex'?s.innerText.replace(/\\s+/g,' ').trim():'-',hedef:svg.querySelectorAll('.spk').length,kendi:svg.querySelectorAll('.can').length,kart:__sk,panel:document.querySelectorAll('#bar .sc.act').length}}"
def secim(b,o,m4=True):
    n=4 if m4 else 3;x,P=G['ac'](b,m4,AD[:n]);h=P[0];hazirla(P)
    ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(q)] for q in ad];[p.evaluate(SKZ) for p in P]
    h.evaluate("([o,n])=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='war';round=2;elim=OWN().map(()=>false);RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.v=200;r.hz=0;r.hp=i<n?3:0;r.sh=0;r.km=0});busy=false;ord=OWN();oi=o;renderOrd();step()}",[o,4 if m4 else 3])
    for t in(1200,3500):
        h.wait_for_timeout(t)
        for i,p in enumerate(S):
            e=p.evaluate(ST);ok='Sıra Sende' in e['ust'] and 'Saldıracağın bölgeyi seç' in e['ust'] and e['kendi']>0 if i==o else "Sıra "+ad[o]+"'" in e['ust'] and 'Saldıracağı bölgeyi seçiyor' in e['ust'] and e['hedef']>0
            bak('seçim (%d kişi, %d. sn): sıra %s, bakan %s'%(n,1 if t==1200 else 5,ad[o],ad[i]),ok and e['panel']==1,e)
            if t!=1200:bak('sıra kartı (%d kişi): sıra %s, bakan %s'%(n,ad[o],ad[i]),len(e['kart'])==1 and ('SIRA SENDE' if i==o else ad[o]) in e['kart'][0],e['kart'])
        if t==1200 and RES:
            os.makedirs(RES,exist_ok=True)
            for i,p in enumerate(S):p.screenshot(path='%s/%d-seçim%d-%d.png'%(RES,o,n,i))
    x.close()
def sureAkar(ad,p):
    # cevap veren oyuncunun ekranında süre, rakibi cevaplayana kadar akar (v6.54)
    AN="()=>{const a=$('tf')&&$('tf').getAnimations({subtree:true})[0];return a?[a.playState,a.currentTime]:null}"
    p.wait_for_timeout(150);x=p.evaluate(AN);p.wait_for_timeout(1300);y=p.evaluate(AN);bak('süre: %s soruda cevaptan sonra da akıyor'%ad,bool(x and y and y[0]=='running' and y[1]-x[1]>600),[x,y])
def dene(b,o):
    x,P=G['ac'](b,True,AD);h=P[0]
    hazirla(P)
    # koltuklar menüde karışabilir: her sayfanın koltuğunu ev sahibinin adlarından bul
    ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad];d=h.evaluate(KUR,o);izl=[i for i in range(4) if i not in(o,d)]
    print('== saldıran',ad[o],'savunan',ad[d],'izleyen',[ad[i] for i in izl])
    S[o].wait_for_function("()=>$('q').style.display=='flex'&&$('qa')",timeout=15000);h.wait_for_timeout(900)
    def ekran(asama):
        E=[p.evaluate(EKR) for p in S]
        if RES:
            os.makedirs(RES,exist_ok=True)
            for i,p in enumerate(S):p.screenshot(path='%s/%d-%s-%d.png'%(RES,o,asama,i))
        for i,e in enumerate(E):
            iz=i in izl;n=lambda s:'Sen' if s==i else ad[s]
            bak('%s: %s %s müziği'%(asama,ad[i],'izleme' if iz else 'fetih'),e['muz']==('mac_izleme' if iz else 'mac_fetih'),e)
            bak('%s: %s önce saldıranı, sonra savunanı görüyor'%(asama,ad[i]),[z.split('/')[0] for z in e['v']]==[n(o),n(d)] and e['yon'],e)
            if iz:bak('%s: %s kimin saldırdığını yazıyla görüyor'%(asama,ad[i]),[z.split('/')[-1] for z in e['v']]==['Saldırıyor','Savunuyor'] and e['fz'].startswith('İzliyorsun'),e)
    ekran('şıklı');S[o].evaluate(DOGRU);sureAkar('şıklı',S[o]);S[d].evaluate(DOGRU);h.wait_for_timeout(700)
    for i,p in enumerate(S):
        e=p.evaluate(EKR);bak('şıklı: %s doğru cevabı görüyor'%ad[i],e['sonuc'],e)
    for i in(o,d):S[i].wait_for_function("()=>$('q').style.display=='flex'&&$('np')",timeout=12000)
    h.wait_for_timeout(900);ekran('tahmin')
    for i in(o,d):
        S[i].evaluate("()=>{const e=new KeyboardEvent('keydown',{key:'5'});document.dispatchEvent(e);document.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}))}")
        if i==o:sureAkar('tahmin',S[o])
    h.wait_for_function("()=>window.__son",timeout=20000);h.wait_for_timeout(300)
    # kategori ustalığı: soruyu cevaplayan herkes için kendi ekranında bir kez sayılır, izleyende sayılmaz
    for i,p in enumerate(S):
        u=p.evaluate("()=>__ust");bak('ustalık: %s %s'%(ad[i],'cevapladı, bir kez sayıldı' if i in(o,d) else 'izledi, sayılmadı'),u==([True] if i in(o,d) else []),u)
    x.close()
KURJ="""o=>{GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});
 ph='war';round=2;elim=OWN().map(()=>false);const n=M4?4:3;ord=OWN();RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.v=200;r.hz=0;r.hp=i<n?3:0;r.sh=0;r.km=0});oi=o;turn=ord[o];JK.forEach(a=>a.fill(1));busy=true;renderOrd();draw();glow();OLH.snap()}"""
ROZ="()=>{window.__rz=[];const o=window.jkPop;window.jkPop=function(p,k){const z=o.apply(this,arguments),e=document.querySelector('.jkps');__rz.push([k,e&&e.lastChild?e.lastChild.innerText.replace(/\\s+/g,' ').trim():'',p]);return z}}"
BAS="s=>{const b=[...document.querySelectorAll('.sq-js .sq-j')].find(b=>b.title==s);if(b)b.click();return !!b}"
ARM="()=>{const r=document.querySelector('.arp');return r?{al:[...r.querySelectorAll('button')].map((b,i)=>b.classList.contains('al')?i:-1).filter(i=>i>=0),on:[...r.querySelectorAll('button')].findIndex(b=>b.classList.contains('on')),y:r.querySelector('span').textContent}:null}"
def arma(b):
    # arma seçimi zorunludur, alınan arma öbür ekranlarda soluklaşır, iki oyuncuda aynı arma olamaz, bütün ekranlarda aynı kişi aynı armayla durur
    def sec(P):
        for p in P[1:]:p.wait_for_function("()=>document.querySelector('.jsel')",timeout=6000)
        E=[p.evaluate(ARM) for p in P];bak('arma: ekran dört oyuncuda da boş açılıyor',all(e and e['on']<0 and not e['al'] for e in E),E)
        T=lambda i,k:P[i].evaluate("k=>document.querySelectorAll('.arp button')[k].click()",k)
        P[2].evaluate("()=>{$('jgo').click()}");P[2].wait_for_timeout(200);e=[P[2].evaluate("()=>document.querySelector('.jsel').classList.contains('rdy')||!!document.querySelector('.cfm.jgw')"),P[2].evaluate(ARM)];bak('arma: seçmeden hazır olunamıyor',not e[0] and 'Önce' in e[1]['y'],e)
        T(1,2);P[1].wait_for_timeout(400);E=[p.evaluate(ARM) for p in P];bak('arma: konuğun seçtiği öbür üç ekranda soluk',E[1]['on']==2 and all(e['al']==[2] and e['on']<0 for i,e in enumerate(E) if i!=1),E)
        T(3,2);P[1].wait_for_timeout(300);e=P[3].evaluate(ARM);bak('arma: alınana dokununca kimin aldığı yazıyor',e['on']<0 and AD[1] in e['y'] and 'aldı' in e['y'],e)
        # aynı anda iki oyuncu: konuğun ekranı henüz haber almamış gibi istek gönderir
        P[0].evaluate("()=>document.querySelectorAll('.arp button')[4].click()");P[2].evaluate("()=>{ARB=4;OLH.armSec(4)}");P[1].wait_for_timeout(500);E=[p.evaluate(ARM) for p in P];bak('arma: aynı anda istenince tek oyuncuda kalıyor',E[0]['on']==4 and E[2]['on']<0 and AD[0] in E[2]['y'],E)
        T(1,5);P[1].wait_for_timeout(400);E=[p.evaluate(ARM) for p in P];bak('arma: fikir değişince eskisi yeniden seçilebiliyor',E[1]['on']==5 and all(sorted(e['al'])==([4,5] if i>1 else [5]) for i,e in enumerate(E) if i!=1),E)
    x,P=G['ac'](b,True,AD,sec);h=P[0];h.wait_for_timeout(1500);A=[p.evaluate("()=>NM.map((n,i)=>[i?n:'Sen',ARMA[i]])") for p in P];D=[{(AD[i] if n=='Sen' else n):a for n,a in L} for i,L in enumerate(A)]
    bak('arma: maçta dört farklı arma var ve her ekranda aynı',all(d==D[0] for d in D) and sorted(D[0])==sorted(AD) and len(set(D[0].values()))==4 and D[0]['Ali']==4 and D[0]['Berk']==5,D)
    # GID++ sayılmakta olan puanı keser: önce kalelerin kurulması ve sayımı biter
    h.wait_for_function("()=>RG.filter(r=>r.cap).length==4&&OWN().every(i=>SH[i]===SC(i)&&+bc(i).querySelector('b').textContent===SC(i))",timeout=25000)
    h.evaluate("()=>{GID++;document.querySelectorAll('.ovl').forEach(e=>e.remove());ph='war';round=2;ord=[0,1,2,3];elim=[false,false,false,false];RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=200;r.hp=i<4?3:0});oi=0;turn=0;busy=true;draw();OLH.snap()}");h.wait_for_timeout(700)
    E=[p.evaluate("()=>[svg.querySelectorAll('.arm').length,document.querySelectorAll('#bar .arb').length]") for p in P];bak('arma: dört kalede ve dört oyuncu kutusunda duruyor',E==[[4,4]]*4,E)
    # dört plaka dar ve tablet ekranda da sığar: dört basamaklı puan sohbet düğmesine ya da plakanın kenarına değmez (v1.0)
    E=[]
    for w,y in((640,360),(740,360),(844,390),(932,430),(960,540),(1024,768),(1280,720)):
        P[1].set_viewport_size({'width':w,'height':y});P[1].wait_for_timeout(450)
        E.append([w]+P[1].evaluate("()=>{const c=document.getElementById('chb').getBoundingClientRect();return[c.width>0,...[...document.querySelectorAll('#bar .sc')].map(e=>{const b=e.querySelector('span>b'),t=b.textContent,r=document.createRange();b.textContent='4600';r.selectNodeContents(b);const x=r.getBoundingClientRect().right;b.textContent=t;return Math.round((e.dataset.k=='0'&&c.width?c.left:e.getBoundingClientRect().right)-x)})]}"))
    P[1].set_viewport_size({'width':932,'height':430});P[1].wait_for_timeout(450);bak('arma: üst satırda puan sohbet düğmesine değmiyor (yedi ekran boyutu)',all(e[1] and min(e[2:])>=2 for e in E),E)
    h.evaluate("()=>{RG.forEach(r=>{if(r.o==2){r.o=1;r.cap=false}});elim[2]=true;draw();OLH.snap()}");h.wait_for_timeout(700);E=[p.evaluate("()=>[svg.querySelectorAll('.arm').length,document.querySelectorAll('#bar .arb').length]") for p in P];bak('arma: elenenin arması kalkıyor',E==[[3,3]]*4,E)
    # takım tabelası: önde olan takım her ekranda oyuncularıyla birlikte solda ve 1.; toplam = iki oyuncunun puanı; eşitlikte yerler değişmez
    TK="()=>{const d=[...document.querySelectorAll('#tkp>div')].map(e=>[e.querySelector('em').textContent,+e.querySelector('b').textContent,+e.dataset.t]),k=[0,1,2,3].map(i=>+document.querySelector('#bar .sc[data-k=\"'+i+'\"] b').textContent),x=[...document.querySelectorAll('#bar .sc,#tkp')].map(e=>[e.getBoundingClientRect().left,e.id||e.dataset.k]).sort((a,b)=>a[0]-b[0]).map(y=>y[1]).join('');return[d,[k[0]+k[2],k[1]+k[3]],x]}"
    def tb(ad,deg,bek,yz):
        h.evaluate("k=>{ph='war';RG.forEach((r,i)=>{r.o=i%4;r.v=k[i&1]});elim=[false,false,false,false];draw();OLH.snap()}",deg);h.wait_for_timeout(300)
        try:
            for p in P:p.wait_for_function("k=>OWN().every(i=>SH[i]===SC(i))&&SH[0]+SH[1]===5*(k[0]+k[1])&&[...$('bar').children,...$('tkp').children].every(c=>!c.__zr)",arg=deg,timeout=20000)
        except Exception:return bak('tabela: '+ad,False,[p.evaluate("()=>({ph,round,busy,SH,SC:OWN().map(SC),v:RG.map(r=>[r.o,r.v,r.cap]),bonus,zr:[...$('bar').children,...$('tkp').children].filter(c=>c.__zr).length,hld:$('q').style.display})") for p in P])
        E=[p.evaluate(TK) for p in P]
        kv=[AD.index('Ali' if n=='Sen' else n)for n in h.evaluate("()=>NM")];B=[(bek+kv.index(i))%2 for i in range(4)]
        bak('tabela: '+ad,all([y[0] for y in e[0]]==yz and [y[2] for y in e[0]]==[B[i],1-B[i]] and all(y[1]==e[1][y[2]] for y in e[0]) and e[2]==('02tkp13','13tkp02')[B[i]] for i,e in enumerate(E)),E)
    tb('oda sahibinin takımı önde, dört ekranda da solda',[400,200],0,['1.','2.']);tb('rakip takım öne geçti ve sola kaydı',[100,300],1,['1.','2.']);tb('eşitlikte yerler değişmiyor',[200,200],1,['Eşit','Eşit']);tb('yeniden öne geçti',[400,200],0,['1.','2.'])
    # saldırı sınırı takımındır: iki arkadaşın hedefleri aynıdır, kendi takımından bölge hedef olmaz; kale kurulurken ve bölge alınırken yalnızca kendi sınırı
    e=h.evaluate("""()=>{const k=[...RG.keys()],y=(f,p,t)=>{ph=p;round=t;RG.forEach((r,i)=>{r.o=f(i);r.cap=false});return OWN().map(s=>targets0(s).sort((a,b)=>a-b).join())},A=y(i=>i%4,'war',2),B=y(i=>i<14?0:i==14?2:i==15?3:1,'war',2),
     bek=t=>k.filter(i=>(RG[i].o&1)!=t&&[...RN[i]].some(j=>(RG[j].o&1)==t)).join(),Bb=[bek(0),bek(1)],dst=OWN().every(s=>targets0(s).every(i=>(RG[i].o&1)!=(s&1))),C=y(i=>i%5==4?-1:i%4,'setup',1);return{A,B,Bb,dst,C}}""")
    bak('sınır: iki takım arkadaşı takımın sınırındaki her rakibe saldırabiliyor',e['A'][0]==e['A'][2] and e['A'][1]==e['A'][3] and e['B']==[e['Bb'][0],e['Bb'][1]]*2 and e['dst'],e)
    bak('sınır: bölge alma aşamasında kural değişmedi',e['C'][0]!=e['C'][2],e['C'])
    h.evaluate("()=>{ph='war';round=2}")
    # renk tonları: aynı kişi her ekranda koyu ya da açık
    TN=[{('Ali' if n=='Sen' and i==0 else AD[i] if n=='Sen' else n):t for n,t in p.evaluate("()=>NM.map((n,i)=>[i?n:'Sen',TON[i]])")} for i,p in enumerate(P)];bak('renk: aynı kişi her ekranda aynı tonda, takımda bir koyu bir açık',all(t==TN[0] for t in TN) and sorted(TN[0].values())==[0,0,1,1],TN)
    # hedef önerisi: takım arkadaşının dokunduğu bölge yalnızca sırası gelenin ekranında parlar
    ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad]
    h.evaluate("()=>{elim=[false,false,false,false];RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.hp=i<4?3:0});ord=[0,1,2,3];oi=1;turn=1;busy=false;draw();step()}");S[1].wait_for_function("()=>/Sıra Sende/.test($('st').innerText)",timeout=9000);h.wait_for_timeout(500)
    n=[p.evaluate("()=>svg.querySelectorAll('.hdt').length") for p in S];S[3].evaluate("()=>svg.querySelector('.hdt').dispatchEvent(new MouseEvent('click',{bubbles:true}))");h.wait_for_timeout(400);E=[p.evaluate("()=>svg.querySelectorAll('.hdo').length") for p in S];bak('hedef önerisi: yalnızca takım arkadaşı önerebiliyor ve iki ekranda parlıyor',n[3]>0 and n[0]==n[1]==n[2]==0 and E==[0,1,0,1],[n,E]);x.close()
def odul(b):
    # kalesi düşen oyuncu çıkınca altın kaybetmez, yerine bot geçmez, kupada ayrılmış sayılmaz; ödülü maç bitince ana menüde açılır
    M0=G['MOCK'];G['MOCK']=M0.rstrip()[:-1]+""";const L=[];window.__cag=L;S.matchOpen=async m=>"t-"+UID;S.matchClose=async(t,o)=>{L.push(["kapat",t,o]);return null};S.goldPenalty=async a=>{L.push(["ceza",a]);return null};
     S.matchLate=async(t,o)=>{L.push(["gec",t,o]);return window.__bitti?{place:1,added:60,xadd:87,gold:500,xp:400,xm:400,nd:0}:{wait:true}};S.matchResult=async()=>window.__bitti?{delta:20,cups:1020,before:1000,tier:"bronz",tier0:"bronz",badges:[]}:null}"""
    x,P=G['ac'](b,True,AD);G['MOCK']=M0;h=P[0];h.wait_for_timeout(1500);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad];uid=['u%d'%AD.index(n) for n in ad]
    h.evaluate("()=>{GID++;stopSel();document.querySelectorAll('.ovl').forEach(e=>e.remove());ph='war';round=3;ord=[0,1,2,3];elim=[false,false,false,false];RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=i<4?1000:200;r.hp=i<4?3:0;r.sh=0;r.km=0;r.hz=0});RG[2].hp=1;STS[2]={ok:7,q:9,rg:2,dw:3,fast:0};oi=1;turn=1;busy=true;renderOrd();draw();glow();OLH.snap();adv=()=>{};fin0(2)(1)}")
    S[2].wait_for_selector('.ovl.el',timeout=15000);e=[p.evaluate("()=>!!document.querySelector('.ovl.el')") for p in S];bak('ödül: elendin ekranı yalnızca kalesi düşende',e==[False,False,True,False],e)
    S[2].evaluate("()=>document.querySelector('.ovl.el .b1').click()");S[2].wait_for_timeout(300);S[2].evaluate("()=>askExit()");y=S[2].evaluate("()=>document.querySelector('.cfm p').textContent");bak('ödül: çıkış sorusu altın kaybı söylemiyor, ödülün sonra verileceğini söylüyor','altın kaybetmezsin' in y and 'ödülün' in y,y)
    S[2].evaluate("()=>document.querySelector('.cfm .nx').click()");S[2].wait_for_timeout(3500);c=S[2].evaluate("()=>__cag");g=[k for k in c if k[0]=='gec'];bak('ödül: ceza yok, sayılar sunucuya bildirildi',not [k for k in c if k[0]=='ceza'] and g and g[0][1]=='t-'+uid[2] and g[0][2]['ok']==7 and g[0][2]['fe']==2 and g[0][2]['dw']==3,c)
    e=h.evaluate("()=>({bot:BOT.slice(),gone:Object.values(H0().gone).map(g=>[g.s,g.el])})") if h.evaluate("()=>typeof H0=='function'") else h.evaluate("()=>({bot:BOT.slice()})");bak('ödül: çıkanın yerine bot geçmedi',not e['bot'][2],e)
    # hemen yeni maça girerse kart maçın içinde açılmaz
    S[2].evaluate("()=>{window.__bitti=1;M4REQ=false;start()}");S[2].wait_for_timeout(2500);S[2].evaluate("()=>gecBak()");S[2].wait_for_timeout(1500);bak('ödül: yeni maçta kart açılmıyor',not S[2].evaluate("()=>!!document.querySelector('.cfb.mso')"),'')
    h.evaluate("()=>{round=ROUNDS+1;GOLD=0;bonus=[9000,0,0,0];oi=0;step()}");h.wait_for_timeout(2500)
    K=[[k[2]['es'],k[2]['place'],k[2]['el']] for i in(0,1,3) for k in S[i].evaluate("()=>__cag") if k[0]=='kapat'];bak('ödül: bitirenler takım arkadaşını ve sonucu bildirdi',K==[[uid[2],1,False],[uid[3],2,False],[uid[1],2,False]],K)
    r=h.evaluate("()=>__rp");bak('ödül: kupa bildiriminde kalesi düşüp çıkan ayrılmış sayılmıyor',r and r[0][2]==[] and sorted(r[0][1][:2])==sorted([uid[0],uid[2]]),r)
    S[2].evaluate("()=>{const g=document.querySelector('.jsel .jbk');g?g.click():showMenu()}");S[2].wait_for_selector('.cfb.mso',timeout=8000);S[2].wait_for_timeout(500);y=S[2].evaluate("()=>document.querySelector('.cfb.mso').innerText.replace(/\\s+/g,' ')");bak('ödül: ana menüde sonuç kartı','kazandı' in y and '+60' in y and '+87' in y and '+20' in y,y)
    if RES:S[2].screenshot(path=RES+'/odul.png')
    S[2].evaluate("()=>document.querySelector('.cfb.mso .nx').click()");S[2].wait_for_timeout(600);e=S[2].evaluate("()=>[localStorage.getItem('fa_gec'),!!document.querySelector('.cfb.mso')]");bak('ödül: kart bir kez çıkıyor',e==[None,False],e);x.close()
def joker(b):
    # 2v2: seçim ekranı dört oyuncuya da açılır, hazır olan herkeste görünür, herkesin jokeri kendisinindir
    JR="()=>{const e=document.querySelector('.jsel');return e?[...e.querySelectorAll('#jrd .jrp')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()+(x.classList.contains('on')?'+':'')):null}"
    def sec(P):
        for p in P[1:]:p.wait_for_function("()=>document.querySelector('.jsel')",timeout=6000)
        E=[p.evaluate(JR) for p in P];bak('joker seçimi: ekran dört oyuncuda da açık',all(e and len(e)==4 and not any(z.endswith('+') for z in e) for e in E),E)
        [p.evaluate("()=>$('jrnd').click()") for p in P];P[1].wait_for_timeout(300);P[1].evaluate("()=>{const n0=document.querySelectorAll('.arp button')[2];n0.click()}");P[1].wait_for_timeout(350);P[1].evaluate("()=>{$('jgo').click();const n=document.querySelector('.cfm.jgw .nx');n&&n.click()}");P[1].wait_for_timeout(700)
        E=[p.evaluate(JR) for p in P];bak('joker seçimi: hazır olan oyuncu dört ekranda da "Hazır"',all(e and sum(z.endswith('+') for z in e)==1 and all('Hazır' in z for z in e if z.endswith('+')) for e in E),E)
        if RES:
            os.makedirs(RES,exist_ok=True)
            for i,p in enumerate(P):p.screenshot(path='%s/joker-seçimi-%d.png'%(RES,i))
    x,P=G['ac'](b,True,AD,sec);h=P[0];hazirla(P);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad]
    J=h.evaluate("()=>JK.map(a=>a.filter(v=>v>0).length)");bak('joker seçimi: dört oyuncunun da kendi jokeri var',len(J)>=4 and all(v>=3 for v in J[:4]),J)
    for p in S:p.evaluate("()=>{OJL.length=0}");p.evaluate(ROZ)
    def rozet(kim,k,ne):
        h.wait_for_timeout(500);E=[p.evaluate("()=>__rz") for p in S];bek=['Joker kullandın' if i==kim else ad[kim]+' joker kullandı' for i in range(4)]
        bak('joker rozeti: %s %s kullandı, dört ekranda doğru ad'%(ad[kim],ne),all(len(e)==1 and e[0][0]==k and bek[i] in e[0][1] for i,e in enumerate(E)),E);[p.evaluate("()=>{__rz.length=0}") for p in S]
    # Sabotaj: tahmin düellosunda savunanın süresi 10 sn kısalır
    for o in(1,2):
        h.evaluate(KURJ,o);v=h.evaluate("()=>(turn+1)%4");h.evaluate("()=>{const k=RG.findIndex((r,i)=>i>4&&r.o==(turn+1)%4);setTimeout(()=>duel(k,true,true,turn,(turn+1)%4,()=>{}),300)}")
        for i in(o,v):S[i].wait_for_function("()=>$('q').style.display=='flex'&&$('np')",timeout=9000)
        h.wait_for_timeout(700);SN="()=>+($('tm')||{}).textContent";a=[S[o].evaluate(SN),S[v].evaluate(SN)];d=S[o].evaluate(BAS,h.evaluate("()=>JKD[13].s"));h.wait_for_timeout(500);c=[S[o].evaluate(SN),S[v].evaluate(SN)]
        bak('Sabotaj: %s bastı, %s oyuncusunun süresi kısaldı'%(ad[o],ad[v]),d and a[1]-c[1]>=9 and a[0]-c[0]<=2,[d,a,c]);rozet(o,13,'Sabotaj')
    # Kalkan: sırası gelen konuk jokerini görür, kullanır; seçim ekranı ve süresi kaybolmaz
    for o in(0,1):
        h.evaluate("o=>{GID++;stopTick();document.querySelectorAll('.ovl').forEach(e=>e.remove());$('q').style.display='none';oi=o;turn=ord[o];JK.forEach(a=>a.fill(0));JK[o][16]=1;busy=true;draw();OLH.snap()}",o);S[o].evaluate("()=>{if(OL.g){GMJ[16]=1}}");h.evaluate("()=>{busy=false;step()}")
        S[o].wait_for_function("()=>$('st').style.display=='flex'&&/Sıra Sende/.test($('st').innerText)",timeout=6000);h.wait_for_timeout(500)
        d=S[o].evaluate("()=>[...document.querySelectorAll('#mjt .mjx,#mjt .mjb')].some(b=>/Kalkan/.test(b.innerText))");S[o].evaluate("()=>mjTap(16)");h.wait_for_timeout(200)
        k=S[o].evaluate("()=>{const L=[...svg.querySelectorAll('.mk[data-k]')].map(e=>+e.dataset.k);if(L.length)pick(L[0]);return L[0]}");rozet(o,16,'Kalkan');h.wait_for_timeout(700)
        E=[p.evaluate("k=>({st:$('st').style.display=='flex'?$('st').innerText.replace(/\\s+/g,' ').trim():'-',sh:RG[k]&&RG[k].sh})",k) for p in S]
        bak('Kalkan: %s kullandı, bölge korumalı ve seçim sürüyor'%ad[o],d and k is not None and 'Sıra Sende' in E[o]['st'] and all('Sıra '+ad[o] in e['st'] for i,e in enumerate(E) if i!=o) and all(e['sh'] for e in E),[d,k,E])
    # öbür harita jokerleri: oda sahibi de konuk da kullanabilir, herkes görür. Kategori'de öbürleri kimin seçtiğini okur, soru seçilen kategoriden gelir
    for o,j,ad2 in((0,11,'Çifte Saldırı'),(3,11,'Çifte Saldırı'),(0,17,'Köprü'),(1,17,'Köprü'),(0,7,'Kategori'),(2,7,'Kategori')):
        for p in S:p.evaluate("()=>{GID++;clearInterval(window.QI);stopSel();stopTick();$('q').style.display='none';$('q').innerHTML='';document.querySelectorAll('.cpk').forEach(e=>e.remove());__rz.length=0}")
        h.evaluate("([o,j])=>{oi=o;turn=ord[o];JK.forEach(a=>a.fill(0));JK[o][j]=1;RG.forEach((r,i)=>{r.o=i<4?i:j==17?(turn+1)%4:i%4;r.cap=i<4;r.hp=i<4?3:0;r.sh=0});busy=true;draw();OLH.snap()}",[o,j]);S[o].evaluate("j=>{if(OL.g){if(j==7)GCJ=1;if(j==11)GMJ[11]=1}}",j);h.evaluate("()=>{busy=false;step()}")
        S[o].wait_for_function("()=>$('st').style.display=='flex'&&/Sıra Sende/.test($('st').innerText)",timeout=6000);h.wait_for_timeout(500)
        d=S[o].evaluate("t=>{const b=[...document.querySelectorAll('#mjt .mjb,#cjb')].find(b=>b.innerText.includes(t));if(b)b.click();return !!b}",ad2);h.wait_for_timeout(250)
        k=S[o].evaluate("j=>{const L=[...svg.querySelectorAll('.mk[data-k]')].map(e=>+e.dataset.k).filter(k=>!RG[k].cap),B=OL.g?GBR:brList(0),k=j==17?L.find(k=>B.includes(k)):L[0];if(k!=null)pick(k);return k}",j)
        if j==11:h.wait_for_timeout(250);S[o].evaluate("a=>{const L=[...svg.querySelectorAll('.mk[data-k]')].map(e=>+e.dataset.k).filter(k=>!RG[k].cap&&k!=a);pick(L[0])}",k)
        if j!=7:rozet(o,j,ad2);bak('%s: %s düğmesini gördü ve kullandı'%(ad2,ad[o]),d and k is not None,[d,k]);continue
        S[o].wait_for_function("()=>document.querySelector('.cpk')",timeout=9000);h.wait_for_timeout(500);E=[p.evaluate("()=>[...document.querySelectorAll('.wtb')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()).join(' / ')") for p in S]
        bak('Kategori: %s seçerken öbür üç ekranda yazıyor'%ad[o],d and all(ad[o] in e and 'ategori seçiyor' in e for i,e in enumerate(E) if i!=o),E)
        S[o].evaluate("()=>document.querySelector('.cpk [data-c=\"Coğrafya\"]').click()");[p.wait_for_function("()=>$('q').style.display=='flex'&&$('qa')",timeout=6000) for p in S];h.wait_for_timeout(300);E=[p.evaluate("()=>$('q').querySelector('.sq-rw').innerText.trim()") for p in S]
        bak('Kategori: %s seçti, soru dört ekranda o kategoriden'%ad[o],all('COĞRAFYA' in e.upper().replace('I','I') for e in E),E)
    x.close()
# joker rozeti: 'hemen' herkese kullanıldığı anda, 'sonra' rakiplere cevaplar açılınca, 'hiç' rakiplere gösterilmez. Kullanan ve takım arkadaşı hep hemen görür
KIM={0:'sonra',2:'sonra',4:'sonra',8:'hiç',9:'hemen',6:'sonra',5:'sonra',13:'hemen',18:'hiç'}
TAH="()=>{if($('q').style.display!='flex'||!$('np'))return;const b=k=>document.dispatchEvent(new KeyboardEvent('keydown',{key:k}));b('5');b('Enter')}"
def gorunum(b):
    if TEK!='bot':[gorunum1(b,m4) for m4 in HAR]
    if TEK in(None,'bot'):gorunumBot(b)
def gorunum1(b,m4):
    n=4 if m4 else 3;x,P=G['ac'](b,m4,AD[:n]);h=P[0];hazirla(P);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(q)] for q in ad]
    for p in S:p.evaluate("()=>{OJL.length=0}");p.evaluate(ROZ)
    JD={int(k):v for k,v in h.evaluate("()=>{const r={};for(const k in JKD)r[k]=[JKD[k].n,JKD[k].s];return r}").items()};yol=lambda s,p:s==p or m4 and s%2==p%2;AL="()=>__rz.map(z=>{const h=[...document.querySelectorAll('#q .sq-hn')].pop(),r=h&&h.getBoundingClientRect();return[[].concat(z[0]).join('+'),z[1]||(z[2]==0&&r&&r.width&&+getComputedStyle(h).opacity>.9?'yazı: '+h.textContent.trim():'')]})"
    # kendi jokerinin bilgi yazısı varsa rozet yerine o yazı görünür (v7.16)
    YAZI={2:'yazı: İlk cevabın yanlışsa bir şık daha seçebilirsin',8:'yazı: Casus bekliyor · Rakiplerin seçimi gösterilecek'}
    for tur,L in(('saldırı',(0,2,4,8,9)),('düello',(6,5,13,18)),('yarış',(0,8,2))):
        for z,k in enumerate(L):
            o=z%n;[p.evaluate("()=>{GID++;clearInterval(window.QI);stopTick();$('q').style.display='none';$('q').innerHTML=''}") for p in S];h.evaluate(KURJ,o);d=h.evaluate("()=>(turn+1)%NM.length");kim=[o,d][z%2] if tur!='yarış' else o;ce=[o,d] if tur!='yarış' else list(range(n))
            h.evaluate({'saldırı':"d=>{const t=d,k=RG.findIndex((r,i)=>i>4&&r.o==t);setTimeout(()=>once(k,turn,t,()=>{}),200)}",'düello':"d=>{const t=d,k=RG.findIndex((r,i)=>i>4&&r.o==t);setTimeout(()=>duel(k,true,true,turn,t,()=>{}),200)}",'yarış':"()=>setTimeout(()=>groupMC(M4?[0,2,1,3]:[0,1,2],d1(Q,asked),()=>{}),200)"}[tur],d)
            for i in ce:S[i].wait_for_function("t=>$('q').style.display=='flex'&&(t?$('np'):$('qa'))",arg=tur=='düello',timeout=9000)
            h.wait_for_timeout(600);[p.evaluate("()=>{__rz.length=0}") for p in S];bas=S[kim].evaluate(BAS,JD[k][1]);h.wait_for_timeout(550)
            if k in YAZI:
                try:S[kim].wait_for_function("()=>{const h=[...document.querySelectorAll('#q .sq-hn')].pop();return h&&+getComputedStyle(h).opacity>.9}",timeout=4000)# dört ekran birlikte çalışınca belirmesi uzar
                except Exception:pass
            A=[p.evaluate(AL) for p in S]
            nm='%s · %s (%s, %s kullandı)'%('2v2' if m4 else '3 kişi',JD[k][0],tur,ad[kim]);yz=lambda i:YAZI.get(k,'Joker kullandın '+JD[k][0]) if i==kim else ad[kim]+' joker kullandı '+JD[k][0]
            bak('görünüm: %s: soru sürerken doğru ekranlarda'%nm,bas and all((len(e)==1 and e[0][1].endswith(yz(i))) if yol(i,kim) or KIM[k]=='hemen' else not e for i,e in enumerate(A)),A)
            if k==0:
                E=[p.evaluate("()=>document.querySelectorAll('#qa .el').length") for p in S];bak('görünüm: %s: elenen şıkları yalnızca %s görüyor'%(nm,'takımı' if m4 and kim in ce and tur!='yarış' else 'kendisi'),E==[2 if i==kim or i not in ce and yol(i,kim) else 0 for i in range(n)],E)
            if RES and z<2:
                os.makedirs(RES,exist_ok=True);[p.screenshot(path='%s/gör-%s-%s-%d-önce-%d.png'%(RES,'2v2' if m4 else '3',tur,k,i)) for i,p in enumerate(S)]
            [p.evaluate("()=>{__rz.length=0}") for p in S]
            for i in ce:
                if tur=='düello':S[i].evaluate(TAH);k==18 and i==kim and (h.wait_for_timeout(250),S[i].evaluate(TAH))
                elif not(k==4 and i==kim):S[i].evaluate(DOGRU)
            h.wait_for_timeout(750);A=[p.evaluate(AL) for p in S]
            bak('görünüm: %s: cevaplar %s'%(nm,{'sonra':'açılınca rakipler de görüyor','hiç':'açılınca da rakibe çıkmıyor','hemen':'açılınca ikinci kez çıkmıyor'}[KIM[k]]),all((len(e)==1 and e[0][1].endswith(yz(i))) if KIM[k]=='sonra' and not yol(i,kim) else not e for i,e in enumerate(A)),A)
            if RES:os.makedirs(RES,exist_ok=True);[p.screenshot(path='%s/gör-%s-%s-%d-sonra-%d.png'%(RES,'2v2' if m4 else '3',tur,k,i)) for i,p in enumerate(S)]
            h.wait_for_timeout(950)
    x.close()
# botun jokeri: soru açılırken söylenmez, cevaplar açılınca görünür
def gorunumBot(b):
    for m4 in(False,True):
        p=b.new_context(viewport={'width':932,'height':430}).new_page();E=[];p.on('pageerror',lambda e:'accounts.google.com' in (e.stack or '') or E.append(str(e)[:200]));p.add_init_script("localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')")
        p.goto(G['U']);p.wait_for_timeout(1500);p.evaluate("()=>document.querySelectorAll('#gir,#egt,.updo,.coach').forEach(e=>e.remove())");p.evaluate(BASLA,m4);p.wait_for_function("()=>!document.querySelector('.jsel')&&RG.some(r=>r.cap)",timeout=15000);p.wait_for_timeout(500);p.evaluate(ROZ)
        # bot soruyu bilemez ve joker kullanır; öbür rastgele seçimler olduğu gibi kalır
        p.evaluate("()=>{const r=Math.random;Math.random=()=>{const s=new Error().stack.split('\\n').slice(1,4).join();return /\\bbp\\b|\\bbq\\b/.test(s)?.999:/\\bbjG\\b|\\bbgJ\\b/.test(s)?.1:r()}}")
        for ad,kod,bekle in(('bot savunurken',"once(k,0,1,()=>{})",0),('iki bot arasında',"M4?0:once(k,1,2,()=>{})",1),('tahmin düellosunda',"duel(k,true,true,0,1,()=>{})",0)):
            if m4 and bekle:continue
            p.evaluate(KURJ,1 if bekle else 0);p.evaluate("t=>{const k=RG.findIndex((r,i)=>i>4&&r.o==t);BJ=1;JK.forEach((a,i)=>i&&a.fill(1));__rz.length=0;setTimeout(()=>%s,200)}"%kod,2 if bekle else 1)
            p.wait_for_function("()=>$('q').style.display=='flex'&&($('qa')||$('np'))",timeout=9000);p.wait_for_timeout(700);a=p.evaluate("()=>__rz.length")
            if bekle:p.wait_for_function("()=>$('qa')&&$('qa').classList.contains('rv')",timeout=5000)
            elif 'duel' in kod:p.evaluate(TAH);p.wait_for_function("()=>document.querySelector('.sq-fr')",timeout=20000)
            else:p.evaluate(DOGRU)
            p.wait_for_timeout(500);c=p.evaluate("()=>__rz.map(z=>[[].concat(z[0]).join('+'),z[1]])");bak('görünüm: botlu maç (%s), %s: joker cevaplar açılınca görünüyor'%('2v2' if m4 else '3 kişi',ad),a==0 and len(c)>=1 and all('joker kullandı' in z[1] for z in c),[a,c])
            if RES:os.makedirs(RES,exist_ok=True);p.screenshot(path='%s/gör-bot-%s-%s.png'%(RES,'2v2' if m4 else '3',ad.replace(' ','-')))
        bak('görünüm: botlu maç: sayfa hatası yok',not E,E);p.close()
def sohbet(b):
    for m4 in(True,False):
        n=4 if m4 else 3;x,P=G['ac'](b,m4,AD[:n]);h=P[0];hazirla(P);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(q)] for q in ad]
        h.evaluate("m=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';ph='war';round=2;busy=true;const n=m?4:3;RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n});draw();OLH.snap()}",m4);h.wait_for_timeout(500)
        for p in S:p.evaluate("()=>{window.__ch=[];const f=document.body.appendChild;document.body.appendChild=function(e){const z=f.call(this,e);if(e.className=='chm')__ch.push([+e.dataset.s,e.innerText.replace(/\\n/g,': ')]);return z}}")
        for i,p in enumerate(S):
            for q in S:q.evaluate("()=>{__ch.length=0}")
            p.evaluate("()=>{CHATSHOW(0,'p',1);OLH.chatSend('p',1)}");h.wait_for_timeout(700);E=[q.evaluate("()=>__ch") for q in S]
            # koltuk numarası her ekranda kendine göredir: ad doğruysa ve tek baloncuk çıktıysa mesaj doğru oyuncudadır
            AK=[q.evaluate("()=>NM.slice()") for q in S]
            bak('sohbet (%d kişi): %s yazdı, herkeste doğru oyuncuda'%(n,ad[i]),all(len(e)==1 and (e[0][0]==0 if j==i else AK[j][e[0][0]]==ad[i]) for j,e in enumerate(E)),[E,AK]);h.wait_for_timeout(300)
        # tepki yüzü: her ekranda tek, gönderenin panelinde, resmi yüklü, haritaya sarkmıyor, süresi bitince kalkıyor
        YZ="()=>[...document.querySelectorAll('.che')].map(e=>{e.getAnimations({subtree:true}).forEach(a=>{if(a.effect.getTiming().iterations==1&&a.effect.getTiming().duration==560)a.finish()});const r=e.getBoundingClientRect(),q=e.parentNode.getBoundingClientRect(),m=e.querySelector('img');return{s:+e.dataset.s,k:+e.parentNode.dataset.k,ic:r.left>=q.left&&r.right<=q.right,alt:(r.bottom-q.bottom)/q.height,w:m.naturalWidth}})"
        for i,p in enumerate(S):
            p.evaluate("()=>{CHATSHOW(0,'e',4);OLH.chatSend('e',4)}")
            for q in S:
                try:q.wait_for_selector('.che',state='attached',timeout=4000)
                except Exception:pass
            E=[q.evaluate(YZ) for q in S];AK=[q.evaluate("()=>NM.slice()") for q in S]
            bak('tepki yüzü (%d kişi): %s gönderdi, herkeste onun panelinde'%(n,ad[i]),all(len(e)==1 and e[0]['ic'] and e[0]['alt']<.5 and e[0]['w']>0 and e[0]['k']==e[0]['s'] and (e[0]['s']==0 if j==i else AK[j][e[0]['s']]==ad[i]) for j,e in enumerate(E)),E)
            for q in S:
                try:q.wait_for_function("()=>!document.querySelector('.che')",timeout=6000)
                except Exception:bak('tepki yüzü (%d kişi): %s, süresi bitince kalktı'%(n,ad[i]),False)
        x.close()
def altin(b):
    # 2v2 eşitlikle biterse altın soru: dört oyuncu da cevaplar, sonuç yazısında bölge ödülü geçmez
    x,P=G['ac'](b,True,AD);h=P[0];hazirla(P);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad]
    h.evaluate("()=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='war';round=ROUNDS+1;GOLD=0;elim=OWN().map(()=>false);RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=200;r.hp=i<4?3:0;r.sh=0;r.km=0;r.hz=0});bonus=[0,0,0,0];const a=OWN().map(SC),m=Math.max(...a);bonus=a.map(v=>m-v);oi=0;busy=true;draw();OLH.snap();step()}")
    for i,p in enumerate(S):
        try:p.wait_for_function("()=>$('q').style.display=='flex'&&(($('qa')&&!$('qa').classList.contains('spec'))||$('np'))",timeout=9000);ok=True
        except Exception:ok=False
        bak('altın soru: %s cevaplayabiliyor'%ad[i],ok,p.evaluate(EKR))
    if RES:
        os.makedirs(RES,exist_ok=True)
        for i,p in enumerate(S):p.screenshot(path='%s/altın-%d.png'%(RES,i))
    x.close()
BASLA=re.search(r'^BASLA="(.*)"$',open(K+'/tests/isi-testi.py',encoding='utf-8').read(),re.M)[1]
def yer(b):
    # kaplanan yer: şeridin altında kalan kara (bölge yolu) ve hedef etiketi aranır
    KAP="""s=>{const e=document.querySelector(s);if(!e||getComputedStyle(e).display=='none')return null;const r=e.getBoundingClientRect(),M=RG[0].g.getScreenCTM().inverse(),pt=svg.createSVGPoint();let k=0;for(let y=r.top+.5;y<r.bottom;y+=2)for(let x=Math.max(r.left,0);x<Math.min(r.right,innerWidth);x+=5){pt.x=x;pt.y=y;const q=pt.matrixTransform(M);if(RG.some(z=>z.g.isPointInFill(q)))k++}
     const kes=[...svg.querySelectorAll('.can rect,.can path,.can text,.spk text')].map(z=>z.getBoundingClientRect()).filter(a=>a.width&&a.width<innerWidth*.3&&!(a.right<=r.left||a.left>=r.right||a.bottom<=r.top||a.top>=r.bottom)).length;return{ust:Math.round(r.top),alt:Math.round(r.bottom),sol:Math.round(r.left),sag:Math.round(r.right),kara:k,etiket:kes,bar:Math.round($('bar').getBoundingClientRect().bottom)}}"""
    for m4 in HAR:
        x=b.new_context(viewport={'width':932,'height':430},device_scale_factor=2 if RES else 1,has_touch=True,is_mobile=True);p=x.new_page();p.add_init_script("localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')");p.goto(G['U']);p.wait_for_timeout(1500);p.evaluate("()=>document.querySelectorAll('#gir,#egt,.updo,.coach').forEach(e=>e.remove())");p.evaluate(BASLA,m4);p.wait_for_function("()=>!document.querySelector('.jsel')&&RG.some(r=>r.cap)",timeout=15000);p.wait_for_timeout(500)
        for W,H,L in((932,430,59),(844,390,47),(812,375,44),(740,360,0),(667,375,0),(640,360,0),(1180,820,0)):
            p.set_viewport_size({'width':W,'height':H});p.evaluate("([l,b])=>{const r=document.documentElement.style;r.setProperty('--sil',l+'px');r.setProperty('--sir',l+'px');r.setProperty('--sib',b+'px');dispatchEvent(new Event('resize'))}",[L,21 if L else 0]);p.wait_for_timeout(250);S=[]
            p.evaluate("()=>{GID++;SKK='';stopSel();clearInterval(window.QI);document.querySelectorAll('.ovl,.jsel,.atm,.atr,.ntc,#sck').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});elim=OWN().map(()=>false);const n=M4?4:3;ord=OWN();ph='war';round=2;RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.v=200;r.hz=0;r.hp=i<n?3:0;r.sh=0;r.km=0});busy=false;oi=0;turn=ord[0];renderOrd();draw();step()}")
            p.wait_for_timeout(420);S.append(('duyuru',p.evaluate(KAP,'.sck-r')));RES and [os.makedirs(RES,exist_ok=True),p.screenshot(path='%s/yer-%s-%d-duyuru.png'%(RES,'2v2' if m4 else '3',W))]
            p.wait_for_timeout(1500);S.append(('kendi sıran',p.evaluate(KAP,'#st')));RES and p.screenshot(path='%s/yer-%s-%d-ben.png'%(RES,'2v2' if m4 else '3',W))
            p.evaluate("()=>{busy=true;stopSel();NM[1]='DenizAslantepe';oi=1;turn=ord[1];selTimer(15000,1,turn)}");p.wait_for_timeout(420);S.append(('başkasının duyurusu',p.evaluate(KAP,'.sck-r')));RES and p.screenshot(path='%s/yer-%s-%d-duyuru2.png'%(RES,'2v2' if m4 else '3',W))
            S.append(('başkasının sırası',p.evaluate(KAP,'#st')));p.wait_for_timeout(1400 if RES else 0);RES and p.screenshot(path='%s/yer-%s-%d-baska.png'%(RES,'2v2' if m4 else '3',W))
            p.evaluate("()=>{stopSel();OLH.bn([1,2],M4?'⚔ \\u00021\\u0002 → \\u00022\\u0002 · soru cevaplanıyor':'⚔ \\u00011\\u0001 → \\u00012\\u0001 · soru cevaplanıyor')}");p.wait_for_timeout(350);S.append(('bekleme rozeti',p.evaluate(KAP,'.wtb')));RES and p.screenshot(path='%s/yer-%s-%d-bekle.png'%(RES,'2v2' if m4 else '3',W));p.evaluate("()=>OLH.bn(null,null)")
            for ad,z in S:bak('yer (%s, %dx%d): %s bölgeyi ve etiketi örtmüyor'%('2v2' if m4 else '3 kişi',W,H,ad),z and z['kara']==0 and z['etiket']==0 and z['ust']>=z['bar'],z)
        x.close()
def bot(b):
    # botlu maç: bot seçerken ve kalesini onarırken de sıra göstergesi çıkar (süresiz), işaret uçarken kapanır
    for m4 in(False,True):
        p=b.new_context(viewport={'width':932,'height':430}).new_page();E=[];p.on('pageerror',lambda e:'accounts.google.com' in (e.stack or '') or E.append(str(e)[:200]));p.add_init_script("localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')")
        p.goto(G['U']);p.wait_for_timeout(1500);p.evaluate("()=>document.querySelectorAll('#gir,#egt,.updo,.coach').forEach(e=>e.remove())");p.evaluate(BASLA,m4);p.wait_for_function("()=>!document.querySelector('.jsel')&&RG.some(r=>r.cap)",timeout=15000);p.wait_for_timeout(500);p.evaluate(SKZ)
        for o,on in((1,0),(1,1),(0,0)):
            p.evaluate("([o,on])=>{__sk.length=0;GID++;stopSel();clearInterval(window.QI);document.querySelectorAll('.ovl,.jsel,.atm,.atr,.ntc').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});elim=OWN().map(()=>false);const n=M4?4:3;ord=OWN();ph='war';round=2;RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.v=200;r.hz=0;r.hp=i<n?3-on:0;r.sh=0;r.km=0});busy=false;oi=o;turn=ord[o];renderOrd();draw();const R=Math.random;if(on)Math.random=()=>.05;step();Math.random=R}",[o,on])
            p.wait_for_timeout(420);e=p.evaluate(ST);a=p.evaluate("o=>NM[o]",o)
            bak('botlu maç (%s): sıra %s%s'%('2v2' if m4 else '3 kişi',a if o else 'oyuncuda',' (kalesini onarıyor)' if on else ''),len(e['kart'])==1 and ('endi kalesini onarıyor' in e['ust'])==bool(on) and (('Sıra Sende' in e['ust'] and e['kendi']>0) if not o else ('Sıra '+a+"'" in e['ust'] and not re.search(r'\d',e['ust']))),e)
        bak('botlu maç: sayfa hatası yok',not E,E);p.close()
def devir(b):
    # jokerler maçtan maça karışmaz, oda sahibi ayrılınca kaybolmaz
    p=b.new_context(viewport={'width':932,'height':430}).new_page();p.add_init_script("localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')")
    p.goto(G['U']);p.wait_for_timeout(1500);p.evaluate("()=>{document.querySelectorAll('#gir,#egt,.updo,.coach').forEach(e=>e.remove());const r=Date.now.bind(Date);window.__ek=0;Date.now=()=>r()+__ek}")
    AC="()=>{M4REQ=true;start()}";p.evaluate(AC);p.wait_for_selector('.jsel',timeout=15000);p.wait_for_timeout(700);p.evaluate("()=>document.querySelector('.jsel .jbk').click()");p.wait_for_timeout(900);bir=p.evaluate("()=>!!document.querySelector('.jsel')")
    p.evaluate("()=>{__ek=40000}");p.evaluate(AC);p.wait_for_selector('.jsel',timeout=15000);p.wait_for_timeout(700);p.evaluate("()=>{__ek=66000}");p.wait_for_timeout(1500);e=p.evaluate("()=>{const e=document.querySelector('.jsel');return[!!e,!!e&&e.classList.contains('rdy'),e?$('jtm').textContent:'']}")
    bak('yarıda bırakılan joker seçiminin sayacı yeni maçın seçimini kapatmaz',not bir and e[0] and not e[1],[bir,e]);p.close()
    class Eski:# sayfa, önceki maçtan kalan jokerlerle açılır
        def __init__(s):pass
        def new_context(s,**k):
            x=b.new_context(**k);y=x.new_page
            def ac():
                q=y();q.add_init_script("if(self===top)addEventListener('load',()=>{JK[0]=jkArr({mc:[0,2,4],num:[6,5],map:[11]})})");return q
            x.new_page=ac;return x
    for m4 in(False,True):
        ads=AD if m4 else AD[:3];x,P=G['ac'](Eski(),m4,ads);h=P[0];hazirla(P);ad=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad];t='2v2' if m4 else '3 kişi'
        h.evaluate("""()=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());JK.forEach(a=>a.fill(0));JK[1][8]=1;ph='war';round=2;elim=OWN().map(()=>false);const n=M4?4:3;RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.hp=i<n?3:0;r.v=200;r.hz=0;r.sh=0});oi=1;turn=ord[1];busy=true;renderOrd();draw();OLH.snap();
          const k=RG.findIndex((r,i)=>i>4&&r.o==0);setTimeout(()=>once(k,turn,1,()=>{}),300)}""")
        S[1].wait_for_function("()=>$('q').style.display=='flex'&&$('qa')",timeout=9000);S[1].wait_for_timeout(500);L=S[1].evaluate("()=>[...$('q').querySelectorAll('.sq-j')].map(e=>e.innerText.trim())")
        bak('%s: konuğun soru ekranında önceki maçın jokerleri yok'%t,len(L)==1 and L[0]!='Kullanıldı',L)
        # oda sahibi ayrılır: herkesin jokeri kendinde kalır
        J={n:[[0,16],[8,5,11],[2,17],[9,6,7]][i] for i,n in enumerate(ad)}
        h.evaluate("""J=>{GID++;stopSel();clearInterval(window.QI);stopTick();$('q').style.display='none';JK=JK.map((a,i)=>{const z=a.slice().fill(0);(J[i]||[]).forEach(k=>z[k]=1);return z});oi=1;turn=ord[1];busy=true;draw();OLH.snap()}""",[J[n] for n in ad]);h.wait_for_timeout(900);G['cik'](P,'()=>showMenu()');h.wait_for_timeout(8000)
        D={a:q.evaluate("()=>({ev:OL.on&&!OL.g,ad:NM.slice(),jk:JK.map(a=>a.map((v,k)=>v?k:-1).filter(k=>k>=0)),har:[...Object.keys(GMJ).filter(k=>GMJ[k]).map(Number),...(GCJ?[7]:[])].sort((a,b)=>a-b),kop:SELM=='atk'&&!GBR.length})") for a,q in zip(ads[1:],P[1:])};ev=[a for a in D if D[a]['ev']]
        d={n:sorted(D[ev[0]]['jk'][0 if n==ev[0] else D[ev[0]]['ad'].index(n)]) for n in D} if ev else {};har={n:D[n]['har'] for n in D if n not in ev};bek={n:sorted(J[n]) for n in D};bh={n:[k for k in sorted(J[n]) if k in(7,11,16,17) and not(k==17 and D[n]['kop'])] for n in har}# köprüyle gidilecek yer yoksa düğmesi gizlenir, joker oda sahibinde durur (bek)
        bak('%s: oda sahibi ayrıldı, %s devraldı, herkesin jokeri kendinde'%(t,ev),len(ev)==1 and d==bek and har==bh,[d,bek,har,bh]);x.close()
    # joker ekranı açıkken: konuk kopup dönerse seçimine kalan sürede devam eder; oda sahibi çıkarsa seçim yeni oda sahibinde baştan yapılır, alınmış armalar kalır
    SD="()=>({jsel:!!document.querySelector('.jsel'),sure:+($('jtm')||{}).textContent||0,ev:!!(OL.on&&!OL.g),ph,round,bot:BOT.filter(Boolean).length,arma:Object.fromEntries(NM.map((n,i)=>[n,ARMA[i]])),kale:RG.filter(r=>r.cap).length})"
    AYR="e=>{const o=window.__seen;window.__seen=new Set([e]);__left();window.__seen=o}"
    class Dur(Exception):pass
    for m4 in(False,True):
        ads=AD if m4 else AD[:3];t='2v2' if m4 else '3 kişi'
        def sec(P):
            for p in P[1:]:p.wait_for_function("()=>document.querySelector('.jsel')",timeout=6000)
            tik=lambda i,k:m4 and P[i].evaluate("k=>document.querySelectorAll('.arp button')[k].click()",k)
            tik(1,2);tik(2,5);P[0].wait_for_timeout(500)
            e=P[1].evaluate("()=>{const e=window.__me;window.__cut=true;return e}");P[0].evaluate(AYR,e);P[0].wait_for_timeout(2500);P[1].evaluate("()=>{window.__cut=false}")
            P[1].wait_for_timeout(9000);E=[p.evaluate(SD) for p in P];bak('%s: seçim sürerken kopan konuk döndü, seçim ekranı kalan süreyle açık'%t,all(z['jsel'] and 20<z['sure']<56 and not z['bot'] for z in E),E)
            e=P[0].evaluate("()=>window.__me");P[0].goto('about:blank');P[1].wait_for_timeout(800);[p.evaluate(AYR,e) for p in P[1:]];P[1].wait_for_timeout(14000);K3=P[1:]
            E=[p.evaluate(SD) for p in K3];bak('%s: seçim sürerken oda sahibi çıktı, kalanların seçim ekranı yeniden açıldı'%t,all(z['jsel'] and z['sure']>40 and z['bot']==1 for z in E) and sum(z['ev'] for z in E)==1,E)
            if m4:tik(3,7);K3[0].wait_for_timeout(400)
            for p in K3:p.evaluate("()=>{$('jrnd').click();$('jgo').click()}")
            K3[0].wait_for_timeout(16000);E=[p.evaluate(SD) for p in K3];A=[[z['arma'].get('Sen') for z in E]]
            bak('%s: seçim bitti, maç yeni oda sahibinde kuruldu%s'%(t,', armalar yerinde' if m4 else ''),all(not z['jsel'] and z['ph']=='setup' and z['round']==1 and z['kale']==len(ads) for z in E) and (not m4 or A[0]==[2,5,7] and all(len(set(z['arma'].values()))==4 and min(z['arma'].values())>=0 for z in E)),E)
            raise Dur
        X=[]
        class Iz:
            def new_context(s,**k):c=b.new_context(**k);X.append(c);return c
        try:G['ac'](Iz(),m4,ads,sec)
        except Dur:pass
        X[0].close()
with G['sync_playwright']() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--autoplay-policy=no-user-gesture-required','--mute-audio'])
    for q in SEC:
        if q in '0123':secim(b,int(q));dene(b,int(q))
        elif q=='üç':[secim(b,o,False) for o in(0,1,2)]
        else:{'bitiş':bitis,'joker':joker,'arma':arma,'ödül':odul,'görünüm':gorunum,'sohbet':sohbet,'altın':altin,'bot':bot,'devir':devir,'yer':yer}[q](b)
    b.close()
print('SONUÇ:',('%d HATA'%len(HATA)) if HATA else 'TAMAM');[print('  ',h) for h in HATA if 'sayfa hatası' in h];G['s'].shutdown();sys.exit(1 if HATA else 0)
