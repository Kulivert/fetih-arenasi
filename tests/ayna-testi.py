#!/usr/bin/env python3
"""Ayna testi: bütün maçı üç ya da dört gerçek oyuncuyla kendiliğinden oynatır, ekranları birbiriyle karşılaştırır.

Kullanım: python3 -I tests/ayna-testi.py [3|4] [esit] [uyku] [yavas]
  3, 4   oyuncu sayısı (4: takım savaşı, varsayılan)
  esit   maç eşitlikle biter, altın soru sorulur
  uyku   bir oyuncu hiç cevap vermez, süresi dolar
  yavas  bir oyuncunun bağlantısı baştan sona yavaştır (tek yön 0,6 sn), iletilerinin yirmide biri kaybolur ve her 40 sn'de bir 3 sn kopar (v7.17)
Aradığı: oda sahibinde görülen ya da duyulan bir olayın konuklarda eksik, fazla ya da başkasının adıyla çıkması.
  - herkeste aynı sayıda: saldırı ve savunma işareti, fetih, kart, bildirim, bayrak, sıra ve soru sesi
  - hiçbir ekranda "undefined", "null", "NaN" ya da çözülmemiş oyuncu işareti yok
  - her oyuncunun maç sonu sayıları ve kategori ustalığı kendi cevaplarıyla aynı
Oyun saati dört kat hızlıdır, bir maç 2-3 dakika sürer. Oda ve sunucu sahtedir (tests/online-testi.py içindeki MOCK).
"""
import collections,json,os,sys,time
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:];assert all(x in('3','4','esit','uyku','yavas') for x in A),__doc__
M4='3' not in A;ESIT='esit' in A;UYKU='uyku' in A;YAVAS='yavas' in A;HIZ=4;sys.argv=[sys.argv[0],'0']
T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};exec(T[:T.index('def S8(')],G);HATA=G['HATA']
if YAVAS:
    o=open(K+'/tests/online-testi.py',encoding='utf-8').read();i=o.index('def yavas(');exec(o[i:o.index('def serve(',i)]);G['MOCK']=yavas(G['MOCK'])
AD=['Ali','Berkcan','Cem','DenizAslantepe'][:4 if M4 else 3]
# herkeste aynı sayıda olması gerekenler (kişiye özel sesler dışarıda: kendi cevabı, zafer, yenilgi)
ORTAK_SES=('bayrak','sira','soru_ac','kilic','savunma','baskent','puan_say')
HIZLI="""(()=>{const F=%d,E=%d;const st=window.setTimeout.bind(window),si=window.setInterval.bind(window),pn=performance.now.bind(performance),t0=pn(),dn=Date.now.bind(Date),ra=window.requestAnimationFrame.bind(window);
window.setTimeout=(f,t,...a)=>st(f,(t||0)/F,...a);window.setInterval=(f,t,...a)=>si(f,Math.max(5,(t||0)/F),...a);performance.now=()=>t0+(pn()-t0)*F;Date.now=()=>E+(dn()-E)*F;window.requestAnimationFrame=f=>ra(()=>f(performance.now()));window.__si=si})()"""%(HIZ,int(time.time()*1000))
KAYIT=r"""uyu=>{window.__uyu=uyu;const L=window.__log=[];document.querySelectorAll('#gir,#egt,.updo').forEach(e=>e.remove());MV=1;SV=1;mute=false;
 const say=(...a)=>L.push(a),duz=h=>{const d=document.createElement('div');d.innerHTML=h;return d.textContent.replace(/\s+/g,' ').trim()};
 const w=(n,f)=>{const o=window[n];if(typeof o!='function'){say('YOK',n);return}window[n]=function(...a){say(...f(a));return o.apply(this,a)}};
 ['atkAnim','atkMark','fetihAn','savunAn','castleFall','kayipAn','showEnd'].forEach(n=>w(n,()=>['olay',n]));
 w('note',a=>['olay','bildirim '+a[1]]);w('gcAc',a=>['kart',duz(a[1])]);w('mstAdd',a=>['ustalık',!!a[0]]);w('dlRecord',a=>['maç sonu',a[0]?{q:a[0].q,ok:a[0].ok}:null,a[0]?null:STS.map(t=>({q:t.q,ok:t.ok}))]);
 {const o=play;play=function(n,...a){say('ses',n==='soru_ac'&&document.querySelector('.cpk')?'kategori_penceresi':n);return o.call(this,n,...a)}}
 const gor=e=>e&&e.checkVisibility({opacityProperty:true,visibilityProperty:true});window.__boz=new Set();
 new MutationObserver(()=>{const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(!/undefined|\bnull\b|\bNaN\b|\u0001|\u0002/.test(n.nodeValue))continue;const e=n.parentElement;if(e&&!/SCRIPT|STYLE/.test(e.tagName)&&gor(e))__boz.add((e.className||e.id||e.tagName)+': '+n.nodeValue.slice(0,120))}}).observe(document.body,{subtree:true,childList:true,characterData:true});
 // kendiliğinden oynayan: joker ekranında rastgele seçer, soruların üçte ikisini bilir, seçilebilen bölgelerden birine dokunur
 let son='',bekle=0,js=0;__si(()=>{const J=document.querySelector('.jsel');if(J){if(js++%4!=3)return;const n=document.querySelector('.cfm.jgw .nx');if(n)n.click();else if(!J.classList.contains('rdy')&&!uyu){{const a=[...document.querySelectorAll('.arp button:not(.al)')];if(a.length&&!document.querySelector('.arp button.on'))a[Math.random()*a.length|0].click()}if(!J.__r){J.__r=1;$('jrnd').click()}else $('jgo').click()}return}
  if(uyu||document.querySelector('.ovl.end'))return;const el=document.querySelector('.ovl.el .b1');if(el){el.click();return}const q=$('q');
  if(q.style.display=='flex'){const t=(q.querySelector('.sq-t')||{}).textContent,qa=$('qa');if(!t)return;const k=t+(qa?'a':'n');if(k!==son){son=k;bekle=2+Math.floor(Math.random()*8);return}if(bekle-->0)return;
   if(qa){if(qa.classList.contains('spec'))return;const z=Q.find(z=>z[0]===t.trim()),B=[...qa.children].filter(b=>!b.disabled);if(!B.length)return;(z&&Math.random()<.65&&B.find(b=>b.dataset.a===String(z[1]))||B[Math.random()*B.length|0]).click()}
   else if($('np')){const z=NQ.find(z=>z[0]===t.trim());String(z?Math.max(0,Math.round(z[1]*(1+(Math.random()-.5)*.3))):5).split('').concat('Enter').forEach(c=>document.dispatchEvent(new KeyboardEvent('keydown',{key:c})))}return}
  if($('st').style.display=='flex'&&!SPECSEL&&!busy){if(bekle-->0)return;bekle=4;const L=[...new Set([...svg.querySelectorAll('.mk[data-k]')].map(e=>+e.dataset.k))];if(L.length)pick(L[Math.random()*L.length|0])}},150)}"""
ESITLE="()=>{const o=step0;step0=function(f){if(ph=='war'&&round<ROUNDS&&!window.__s1){window.__s1=1;round=ROUNDS}if(ph=='war'&&round>ROUNDS&&!GOLD&&!window.__es){window.__es=1;const s=OWN().map(SC),m=Math.max(...s);s.forEach((v,k)=>bonus[k]+=m-v);draw()}return o(f)}}"
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False),flush=True)
    if not ok:HATA.append(ad)
class Hizli:
    def __init__(s,b):s.b=b
    def new_context(s,**k):
        x=s.b.new_context(**k);x.add_init_script(HIZLI);return x
with G['sync_playwright']() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--autoplay-policy=no-user-gesture-required','--mute-audio'])
    def kayit(P):# kayıt joker ekranında, maç başlamadan açılır: ilk ses ve olaylar da sayılır
        for p in P[1:]:p.wait_for_function("()=>document.querySelector('.jsel')",timeout=9000)
        ad=P[0].evaluate("a=>NM.map((n,i)=>i?n:a)",AD[0])
        for i,a in enumerate(ad):P[AD.index(a)].evaluate(KAYIT,UYKU and i==len(ad)-1)
    # oyun saati hızlı: değerler oyun saatine göredir
    BOZ="()=>{window.__GEC=600;window.__KAY=.05;setInterval(()=>{window.__cut=1;setTimeout(()=>{window.__cut=0},3000)},40000)}"
    x,P=G['ac'](Hizli(b),M4,AD,kayit);h=P[0];ad=h.evaluate("a=>NM.map((n,i)=>i?n:a)",AD[0]);S=[P[AD.index(a)] for a in ad]
    if ESIT:h.evaluate(ESITLE)
    if YAVAS:S[-1].evaluate(BOZ)
    t0=time.time();bitti=False
    while time.time()-t0<400 and not bitti:
        h.wait_for_timeout(1000);bitti=all(p.evaluate("()=>!!document.querySelector('.ovl.end')") for p in P)
    h.wait_for_timeout(800);print('== %d oyuncu, %d sn, koltuklar: %s'%(len(P),time.time()-t0,', '.join(ad)));bak('maç bütün ekranlarda bitti',bitti)
    L=[p.evaluate('()=>__log') for p in S];C=collections.defaultdict(lambda:[0]*len(S));yok=set()
    for i,l in enumerate(L):
        for e in l:
            if e[0]=='YOK':yok.add(e[1])
            elif e[0]=='olay':C[e[1]][i]+=1
            elif e[0]=='kart' and 'Süre doldu' not in e[1]:C['kart'][i]+=1
            elif e[0]=='ses' and e[1] in ORTAK_SES:C['ses '+e[1]][i]+=1
    bak('izlenen işlevlerin hepsi oyunda var',not yok,sorted(yok));erken=M4 and C['bildirim BAŞKENT ELE GEÇİRİLDİ'][0]>=2  # iki rakip kale düşünce maç hemen biter
    bak('maçta en az on saldırı oynandı (ya da iki kale düşüp maç erken bitti)',erken or C['atkAnim'][0]>=(3 if ESIT else 10),C['atkAnim'])
    el=[i for i,p in enumerate(S) if UYKU and p.evaluate("()=>!!elim[0]&&OL.g")]  # uyuyan oyuncu "Elendin" kartını hiç kapatmaz: kart açıkken oyun sesleri bilerek susar
    for a,v in sorted(C.items()):
        if el and a.startswith('ses '):v=[x for i,x in enumerate(v) if i not in el]
        bak('%s: herkeste aynı sayıda (%d)'%(a,v[0]),len(set(v))==1,dict(zip(ad,v)))
    kp=[sum(e[0]=='ses' and e[1]=='kategori_penceresi' for e in l) for l in L]
    if any(kp):print('BİLGİ  Kategori jokeri penceresi (yalnızca kullanana açılır):',dict(zip(ad,kp)))
    if ESIT:bak('altın soru bütün ekranlarda duyuruldu',C['bildirim ALTIN SORU']==[1]*len(S),C['bildirim ALTIN SORU'])
    for i,p in enumerate(S):
        z=p.evaluate('()=>[...__boz]');bak('%s: ekranda bozuk yazı yok'%ad[i],not z,z)
        u=[e[1] for e in L[i] if e[0]=='ustalık'];m=[e for e in L[i] if e[0]=='maç sonu'];n=m[0][2][0] if m and i==0 else m[0][1] if m else None
        bak('%s: maç sonu sayıları ve ustalık kendi cevapları (%d soru, %d doğru)'%(ad[i],len(u),sum(u)),n=={'q':len(u),'ok':sum(u)},n)
    b.close()
print('SONUÇ:',('%d HATA'%len(HATA)) if HATA else 'TAMAM');[print('  ',e) for e in HATA if 'sayfa hatası' in e];G['s'].shutdown();sys.exit(1 if HATA else 0)
