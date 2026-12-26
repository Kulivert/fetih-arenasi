#!/usr/bin/env python3
"""Dört gerçek oyunculu 2v2 testi: saldırı sırasında herkesin ekranı ve müziği doğru mu.

Kullanım: python3 -I tests/takim-testi.py [saldıran koltuk, boşsa 0 1 2 3 ve maç sonu] [--bitiş: yalnızca efekt ve maç sonu] [--resim KLASÖR]
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import os,re,sys,json
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];RES=None
if '--resim' in A:i=A.index('--resim');RES=A[i+1];del A[i:i+2]
BIT='yalnız' if '--bitiş' in A else '' if A else 'evet'
if '--bitiş' in A:A.remove('--bitiş')
KOL=[int(x) for x in A] or [0,1,2,3];sys.argv=[sys.argv[0],'0']
T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};exec(T[:T.index('def S8(')],G);HATA=G['HATA']
AD=['Ali','Berk','Cem','Deniz']
KUR="""o=>{GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});
 ph='war';round=2;oi=o;turn=ord[o];elim=[false,false];RG.forEach((r,i)=>{r.o=i%2;r.cap=false;r.v=200;r.hz=0;r.hp=0;r.sh=0;r.km=0});RG[0].cap=RG[1].cap=true;RG[0].hp=RG[1].hp=4;JK.forEach(a=>a.fill(0));busy=true;renderOrd();draw();glow();OLH.snap();
 const k=RG.findIndex((r,i)=>i>3&&r.o==1-turn);window.__son=null;setTimeout(()=>battle(k,turn,1-turn,(a,b)=>{window.__son=[a,b]}),600);return m4h(turn,1-turn).ds}"""
EKR="""()=>{const q=$('q'),a=q.style.display=='flex',v=[...q.querySelectorAll('.vs .vp')].map(e=>e.querySelector('.vn').textContent.trim()+(e.querySelector('.vr')?'/'+e.querySelector('.vr').textContent.trim():''));
 return{acik:a,v,yon:!!q.querySelector('.sq-vs'),fz:(q.querySelector('.sq-fz')||{}).textContent||'',tahmin:!!q.querySelector('.sq-nd,.sq-en')&&!$('qa'),sonuc:!!q.querySelector('#qa.rv,.good'),muz:musK()}}"""
DOGRU="()=>{const t=$('q').querySelector('.sq-t').textContent.trim(),q=Q.find(z=>z[0]===t);[...$('qa').children].find(b=>b.dataset.a===String(q[1])).click()}"
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False),flush=True)
    if not ok:HATA.append(ad)
def hazirla(P):
    for p in P:p.evaluate("()=>{MV=1;mute=false;document.querySelectorAll('#gir,#egt').forEach(e=>e.remove())}")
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
    x,P=G['ac'](Takili(b),True,AD);G['MOCK']=M0;h=P[0];hazirla(P);ad=h.evaluate("()=>M4P.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad];mu=[MU[AD.index(n)] for n in ad];fx=[FX[AD.index(n)] for n in ad]
    for p in S:p.evaluate("()=>{window.__p=[];window.__f=[];const o=play;play=function(n){const r=o(n);if(/^(mu_|zafer|yenilgi)/.test(n))__p.push([n,!!r]);return r};const f=document.body.appendChild;document.body.appendChild=function(e){if(e.className=='cfxc')__f.push(1);return f.call(this,e)};muHaz()}")
    h.evaluate("()=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='war';round=2;elim=[false,false];RG.forEach((r,i)=>{r.o=i%2;r.cap=false;r.v=200;r.hz=0;r.hp=0;r.sh=0;r.km=0});RG[0].cap=RG[1].cap=true;RG[0].hp=RG[1].hp=4;busy=true}")
    for o in KOL:
        for p in S:p.evaluate("()=>{__f.length=0}")
        h.evaluate("o=>{oi=o;turn=ord[o];renderOrd();draw();glow();OLH.snap()}",o);h.wait_for_timeout(500)
        h.evaluate("()=>{take(RG.findIndex((r,i)=>i>3&&!r.cap&&r.o==1-turn));OLH.snap()}");h.wait_for_timeout(900)
        F=[p.evaluate("()=>__f.length") for p in S];bak('fetih: %s aldı, efekt %s'%(ad[o],fx[o] or 'yok'),F==[1 if fx[o] else 0]*4,F)
    for w in(0,1):
        for p in S:p.evaluate("()=>{__p.length=0;document.querySelectorAll('.ovl').forEach(e=>e.remove());vicStop()}")
        h.evaluate("w=>{ph='war';round=ROUNDS+1;GOLD=0;bonus=[0,0,0];bonus[w]=9000;oi=0;step()}",w);h.wait_for_timeout(2600)
        for i,p in enumerate(S):
            L=p.evaluate("()=>__p");bek=[[mu[i],True]] if i%2==w else [['yenilgi',True]];bak('maç sonu: %s %s'%(ad[i],'kendi zafer müziğini duyuyor' if i%2==w else 'yenilgi sesini duyuyor'),L==bek,[bek,L])
    x.close()
# bir oyuncu bölge seçerken herkes kimin seçtiğini, süreyi ve hedefleri görmeli (v6.51: konuklarda harita yenilenince siliniyordu)
def secim(b,o,m4=True):
    n=4 if m4 else 3;x,P=G['ac'](b,m4,AD[:n]);h=P[0];hazirla(P)
    ad=h.evaluate("()=>M4?M4P.map((n,i)=>i?n:'Ali'):NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(q)] for q in ad]
    h.evaluate("([o,n])=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='war';round=2;elim=[false,false,false];RG.forEach((r,i)=>{r.o=i%n;r.cap=i<n;r.v=200;r.hz=0;r.hp=i<n?3:0;r.sh=0;r.km=0});busy=false;if(!M4)ord=[0,1,2];oi=o;renderOrd();step()}",[o,2 if m4 else 3])
    J="()=>{const s=$('st'),b=$('spb');return{ust:s.style.display=='flex'?s.innerText.replace(/\\s+/g,' '):'-',alt:b?b.innerText:'-',hedef:svg.querySelectorAll('.spk').length,kendi:svg.querySelectorAll('.can').length}}"
    for t in(1200,3500):
        h.wait_for_timeout(t)
        for i,p in enumerate(S):
            e=p.evaluate(J);ok=e['ust'].startswith('Sıra Sende') and e['kendi']>0 if i==o else ad[o]+' seçiyor' in e['ust'] and ad[o] in e['alt'] and e['hedef']>0
            bak('seçim (%d kişi, %d. sn): seçen %s, bakan %s'%(n,1 if t==1200 else 5,ad[o],ad[i]),ok,e)
        if t==1200 and RES:
            for i,p in enumerate(S):p.screenshot(path='%s/%d-seçim%d-%d.png'%(RES,o,n,i))
    x.close()
def dene(b,o):
    x,P=G['ac'](b,True,AD);h=P[0]
    hazirla(P)
    # koltuklar menüde karışabilir: her sayfanın koltuğunu ev sahibinin adlarından bul
    ad=h.evaluate("()=>M4P.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in ad];d=h.evaluate(KUR,o);izl=[i for i in range(4) if i not in(o,d)]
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
    ekran('şıklı');S[o].evaluate(DOGRU);S[d].evaluate(DOGRU);h.wait_for_timeout(700)
    for i,p in enumerate(S):
        e=p.evaluate(EKR);bak('şıklı: %s doğru cevabı görüyor'%ad[i],e['sonuc'],e)
    for i in(o,d):S[i].wait_for_function("()=>$('q').style.display=='flex'&&$('np')",timeout=12000)
    h.wait_for_timeout(900);ekran('tahmin')
    for i in(o,d):S[i].evaluate("()=>{const e=new KeyboardEvent('keydown',{key:'5'});document.dispatchEvent(e);document.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}))}")
    h.wait_for_function("()=>window.__son",timeout=20000);x.close()
with G['sync_playwright']() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--autoplay-policy=no-user-gesture-required'])
    if BIT!='yalnız':
        for o in KOL:secim(b,o);dene(b,o)
        if len(KOL)==4:
            for o in(0,1,2):secim(b,o,False)
    if BIT:bitis(b)
    b.close()
print('SONUÇ:',('%d HATA'%len(HATA)) if HATA else 'TAMAM');[print('  ',h) for h in HATA if 'sayfa hatası' in h];G['s'].shutdown();sys.exit(1 if HATA else 0)
