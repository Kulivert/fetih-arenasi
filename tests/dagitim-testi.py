#!/usr/bin/env python3
"""Takım Savaşı'nda bölge dağıtımı (v7.06): kim kaç bölge alır, hangi sırayla seçer ve bu her ekranda doğru yazar mı.

Kullanım: python3 -I tests/dagitim-testi.py [tek] [takım] [ikili] [üçlü] [dörtlü] [--resim KLASÖR]   (boşsa hepsi; bölümler yan yana çalıştırılabilir)
Her bölümde dört gerçek oyuncu şıklı soruyu ve gerekiyorsa tahmin sorusunu kendi ekranından cevaplar, bölgeleri kendi seçer.
Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import os,sys,json
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];RES=None
if '--resim' in A:i=A.index('--resim');RES=A[i+1];del A[i:i+2]
# bilen koltuklar (tahminde en yakından uzağa), beklenen bölge sayıları, tahmin sorusu gelir mi
SEN={'tek':([3],[4],0),'takım':([2,0],[2,2],0),'ikili':([1,0],[3,1],1),'üçlü':([1,2,0],[2,1,1],1),'dörtlü':([2,3,0,1],[2,1,1,0],1)}
SEC=A or list(SEN);assert all(x in SEN for x in SEC),list(SEN);sys.argv=[sys.argv[0],'0']
T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};exec(T[:T.index('def S8(')],G);HATA=G['HATA']
AD=['Ali','Berk','Cem','Deniz']
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False)[:1200],flush=True)
    if not ok:HATA.append(ad)
# her ekran: çıkan bildirim, düello yazısı, tahmin sonucu ve seçim şeridi kaydedilir; sıra kendindeyse ilk uygun bölgeyi seçer
KAY="""()=>{document.querySelectorAll('#gir,#egt').forEach(e=>e.remove());window.__n=[];window.__s=[];window.__f=null;window.__t=0;
 const o=note;note=function(...a){__n.push(a[1]+'|'+NX(a[2]));return o(...a)};const d=duelCue;duelCue=function(...a){const r=d(...a);const e=document.querySelector('.gc-o p');__n.push('DÜELLO|'+(e?e.textContent:''));return r};
 const x=exqDraw;exqDraw=function(...a){const r=x(...a);__s.push([...document.querySelectorAll('#exq>span')].map(e=>e.querySelector('b').textContent+':'+e.querySelector('u').textContent+':'+e.querySelector('small').textContent).join(', '));return r};
 setInterval(()=>{const f=$('q').querySelectorAll('.sq-fs');if(f.length&&!__f)__f=[...f].map(e=>e.querySelector('.ad').textContent+' '+e.querySelector('.so').innerHTML.replace('<br>',' '));if(window.__sec&&svg.classList.contains('sel')&&!busy&&turn==0){const c=RG.findIndex(r=>r.g.classList.contains('can'));if(c>=0)pick(c)}},120)}"""
KUR="""()=>{GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});ph='setup';round=1;ord=[0,1,2,3];oi=0;turn=0;elim=[false,false,false,false];bonus=[0,0,0,0];JK.forEach(a=>a.fill(0));
 RG.forEach((r,i)=>{r.o=-1;r.cap=false;r.v=0;r.hp=0;r.sh=0;r.km=0;r.hz=0});const c=[];RG.forEach((r,i)=>{if(c.length<4&&!c.some(k=>RN[k].has(i)))c.push(i)});c.forEach((k,p)=>{RG[k].o=p;RG[k].cap=true;RG[k].v=1000;RG[k].hp=3});busy=true;renderOrd();draw();OLH.snap();window.__st=0;step=()=>{__st=1};setTimeout(expRound,400)}"""
CEV="d=>{const t=$('q').querySelector('.sq-t').textContent.trim(),q=Q.find(z=>z[0]===t);[...$('qa').children].find(b=>(b.dataset.a===String(q[1]))==d).click()}"
def bolum(b,ad):
    B,PAY,tah=SEN[ad];x,P=G['ac'](b,True,AD);h=P[0];nm=h.evaluate("()=>NM.map((n,i)=>i?n:'Ali')");S=[P[AD.index(n)] for n in nm]
    for p in S:p.evaluate(KAY)
    h.evaluate(KUR)
    for p in S:p.wait_for_function("()=>$('q').style.display=='flex'&&$('qa')&&$('qa').children.length",timeout=9000)
    for i,p in enumerate(S):p.evaluate(CEV,i in B)
    def sk(k):
        if not RES:return
        for i,p in enumerate(S):
            p.screenshot(path='%s/%s-%s-%d.png'%(RES,ad,k,i))
            if i==B[-1]:v=p.viewport_size;p.set_viewport_size({'width':667,'height':375});p.wait_for_timeout(700);p.screenshot(path='%s/%s-%s-k.png'%(RES,ad,k));p.set_viewport_size(v)
    if tah:
        h.wait_for_function("()=>window.NST&&!NST.done",timeout=15000);
        S[B[0]].wait_for_timeout(300);S[B[0]].wait_for_function("()=>$('np')",timeout=9000);a=round(h.evaluate("()=>NST.a"))
        # en uzaktan başlayarak yazılır: sıralamayı hız değil yakınlık belirlemeli
        for r,i in reversed(list(enumerate(B))):
            S[i].wait_for_function("()=>$('np')",timeout=9000);S[i].evaluate("v=>{for(const c of String(v))document.dispatchEvent(new KeyboardEvent('keydown',{key:c}));document.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}))}",a+r*3);S[i].wait_for_timeout(250)
        S[0].wait_for_function("()=>__f",timeout=15000);h.wait_for_timeout(2600);sk('ferman')
    else:h.wait_for_function("()=>__n.length",timeout=9000);h.wait_for_timeout(700);sk('bildirim')
    h.wait_for_function("()=>EXPP",timeout=15000);h.wait_for_timeout(700);sk('serit')
    for p in S:p.evaluate("()=>{window.__sec=1}")
    h.wait_for_function("()=>__st",timeout=45000);h.wait_for_timeout(700)
    say=h.evaluate("()=>[0,1,2,3].map(p=>RG.filter(r=>r.o==p&&!r.cap).length)");R=[p.evaluate("()=>[__n,__s.filter((x,i,a)=>x!==a[i-1]),__f]") for p in S]
    if ad=='takım':bak('takım: ikisi de 2 bölge aldı, tahmin sorulmadı',say==[2,0,2,0] and not any(r[2] for r in R),[say,R])
    else:bak(ad+': bölgeler '+'-'.join(map(str,PAY))+' dağıldı',[say[i] for i in B]==PAY and sum(say)==4,[say,R])
    for i,(N,Z,F) in enumerate(R):
        g=lambda k:'Sen' if k==i else nm[k];kim=nm[i]
        if ad=='takım':
            t=[y.replace('’',"'") for y in N if y.startswith('BÖLGELER')];bak('takım: bildirim doğru ('+kim+')',t==["BÖLGELER PAYLAŞILDI|"+(nm[2-i]+" ile ikiniz bildiniz, 2'şer bölge seçeceksiniz" if i in(0,2) else "Aynı takımdan %s ve %s bildi, 2'şer bölge seçecek"%(nm[0],nm[2]))] and not any('ura' in y.lower().split() for y in N),N)
        elif ad=='tek':bak('tek: bildirim doğru ('+kim+')',N[-1:]==['BÖLGE KAZANDI|'+('Tek başına bildin, 4 bölge seçeceksin' if i==3 else nm[3]+' tek başına bildi, 4 bölge seçecek')],N)
        else:
            bak(ad+': düello yazısı payları söylüyor ('+kim+')',any(y=='DÜELLO|'+{'ikili':'En yakın cevap 3, ikinci cevap 1 bölge alır','üçlü':'En yakın cevap 2, diğerleri 1 bölge alır','dörtlü':'En yakın cevap 2, sonraki iki cevap 1 bölge alır'}[ad] for y in N),N)
            bak(ad+': tahmin sonucu sırayı ve payı yazıyor ('+kim+')',F==[('%s %d. seçer %d bölge'%(g(k),r+1,PAY[r]) if PAY[r] else g(k)+' Bölge yok') for r,k in enumerate(B)],F)
        U=[k for k,y in zip(B,PAY) if y]
        if ad!='takım':
            ilk=', '.join('%s:%d:%s'%(g(k),PAY[r],('şimdi sen seç' if k==i else 'şimdi seçiyor') if r==0 else 'sıradaki' if r==1 else '%d. sırada'%(r+1)) for r,k in enumerate(U))
            bak(ad+': şerit seçim sırasını gösteriyor ('+kim+')',ilk in Z and Z[-1]=='',[ilk,Z])
        else:bak('takım: şeritte biri seçiyor, öbürü sıradaki ('+kim+')',any(y.count(':2:')==2 and 'sıradaki' in y and 'şimdi' in y for y in Z),Z)
    x.close()
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for ad in SEC:
        try:bolum(b,ad)
        except Exception as e:bak(ad+': senaryo çalışmadı',False,str(e)[:500])
    b.close()
print('SONUÇ:','TAMAM' if not HATA else '%d HATA'%len(HATA))
