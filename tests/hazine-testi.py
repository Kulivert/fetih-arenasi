#!/usr/bin/env python3
"""Gezen hazine (v7.21) ve tur sayısı: sandığı alan ek puanı bir kez alır, sandık geride olanın yakınına geçer.

Kullanım: python3 -I tests/hazine-testi.py [kural] [online]   (boşsa ikisi de)
Üç ve dört kişilik maçta oyunun kendi işlevleriyle rastgele 400'er durum kurulur; sonra bir hamle ekranda baştan sona oynatılır.
"""
import functools,http.server,json,os,sys,threading
from playwright.sync_api import sync_playwright
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=sys.argv[1:] or['kural','online'];HATA=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=s.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%s.server_address[1]
def bak(ad,ok,ek=''):
    print('TAMAM' if ok else 'HATA ',ad,'' if ok else json.dumps(ek,ensure_ascii=False)[:700],flush=True)
    if not ok:HATA.append(ad)
KUR="""m4=>{document.querySelectorAll('.updo,.cfm,.gwc,.nwb,#gir,.nws').forEach(e=>e.remove());TUT.on=false;M4REQ=m4;M4ON=false;$('menu').style.display='none';DF=1;start();GID++;document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());JK.forEach(a=>a.fill(0));
 window.__kur=()=>{GID++;const n=OWN().length;elim=NM.map(()=>false);bonus=OWN().map(()=>(Math.random()*4|0)*100);ph='war';round=2;ord=OWN();oi=0;GOLD=0;RG.forEach((r,i)=>{r.o=Math.random()*n|0;r.cap=false;r.ruin=-1;r.km=Math.random()<.06?1:0;r.v=Math.random()<.3?400:200;r.hp=0;r.sh=0;r.hz=0});
  OWN().forEach(p=>{const k=RG.findIndex((r,i)=>!r.cap&&i%n==p);RG[k].cap=true;RG[k].o=p;RG[k].km=0;RG[k].v=1000;RG[k].hp=3});const a=RG.map((r,i)=>i).filter(i=>!RG[i].cap&&!RG[i].km);RG[a[Math.random()*a.length|0]].hz=1}}"""
COK="""()=>{const d=draw,x=sfx,fx=fetihAn;draw=()=>{};sfx=()=>{};fetihAn=()=>{};/* yüzlerce fetih canlandırması aynı anda birikmesin */const Y=[],yan=p=>M4?p&1:p;let g=0,ko=0;
 for(let n=0;n<400;n++){__kur();const k=RG.findIndex(r=>r.hz),L=OWN().filter(p=>!dost(p,RG[k].o));turn=L[Math.random()*L.length|0];const s0=SC(turn);take(k);const h=RG.map((r,i)=>i).filter(i=>RG[i].hz),s1=SC(turn);
  if(s1-s0!=600)Y.push(['ilk alışta 600 değil',s1-s0]);if(h.length!=1||h[0]==k)Y.push(['sandık yer değiştirmedi',k,h]);const j=h[0];if(j==null)continue;if(RG[j].cap||RG[j].ruin>=0||RG[j].km)Y.push(['sandık uygunsuz yerde',j]);
  const T=M4?[0,1]:OWN(),sc=T.map(M4?TSC:SC),mn=Math.min(...sc),ge=T.filter((t,i)=>sc[i]==mn);
  if(ge.some(t=>yan(RG[j].o)!=t&&[...RN[j]].some(i=>yan(RG[i].o)==t)))g++;if([...RN[k]].includes(j))ko++;
  // aynı bölge geri alınınca hazine puanı yok
  const o=OWN().find(p=>!dost(p,RG[k].o));RG[k].hz=0;turn=o;const a=SC(o);take(k);if(SC(o)-a!=400)Y.push(['geri alışta 400 değil',SC(o)-a])}
 draw=d;sfx=x;fetihAn=fx;GID++;return{Y:Y.slice(0,4),g,ko}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    for m4 in ((False,True) if 'kural' in A else ()):
        ad='2v2' if m4 else '3 kişi';g=b.new_page(viewport={'width':932,'height':430});SH=[]
        g.on('pageerror',lambda e:SH.append(str(e)[:200]) if 'supabase' not in str(e) else 0)
        g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        g.add_init_script("localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_tk7','1');localStorage.setItem('sb-test-auth-token','0123456789')")
        g.goto(U);g.wait_for_function("()=>window.TUT!==undefined||typeof TUT!='undefined'&&typeof start=='function'",timeout=30000);g.wait_for_timeout(1500);g.evaluate(KUR,m4)
        bak(ad+': 5 savaş turu',g.evaluate('()=>ROUNDS')==5);r=g.evaluate(COK)
        bak(ad+': sandık bir kez puan verir ve uygun bir yere geçer (400 durum)',not r['Y'],r['Y']);bak(ad+': sandık geride olanın sınırına gelir (%d/400)'%r['g'],r['g']>=380,r);bak(ad+': eski yerin komşusuna düşmez (%d/400)'%r['ko'],r['ko']<=60,r)
        # bir hamle ekranda: bildirim, puan, sandığın yeni yeri
        r=g.evaluate("""()=>{__kur();RG.forEach(r=>r.km=0);const k=RG.findIndex(r=>r.hz);turn=RG[k].o==0?1:0;oi=ord.indexOf(turn);busy=true;prevSc=OWN().map(SC);step=()=>{window.__st=1};draw();window.__n=[];const o=note;note=(...a)=>{__n.push(a[1]);return o(...a)};window.__k=k;window.__t=turn;window.__s=SC(turn);fin(k)(true,false);return 1}""")
        g.wait_for_timeout(1700);g.wait_for_function("()=>{const e=document.querySelector('.hzy');return e&&getComputedStyle(e).opacity=='1'}",timeout=9000);r=g.evaluate("()=>({n:__n,st:window.__st,f:SC(__t)-__s,k:__k,h:RG.findIndex(r=>r.hz),c:HZG&&HZG.k,say:document.querySelectorAll('.hzg').length,op:getComputedStyle(document.querySelector('.hzy')).opacity})")
        bak(ad+': hamle sonunda +600, bildirim çıkar, sandık yeni yerinde çizilir, oyun ilerler',r['n']==['HAZİNE ALINDI'] and r['st']==1 and r['f']==600 and r['h']!=r['k'] and r['c']==r['h'] and r['say']==1 and r['op']=='1',r)
        # Çifte Saldırı: sandık birazdan alınacak ikinci bölgeye konmaz
        r=g.evaluate("""()=>{const d=draw,x=sfx,n=note,fx=fetihAn;draw=()=>{};sfx=()=>{};note=()=>{};fetihAn=()=>{};let y=0;for(let i=0;i<200;i++){__kur();const k=RG.findIndex(r=>r.hz),j=RG.findIndex((r,q)=>q!=k&&!r.cap);RG[j].o=RG[k].o;turn=OWN().find(p=>!dost(p,RG[k].o));HZX=j;take(k);HZX=-1;if(RG[j].hz)y++}draw=d;sfx=x;note=n;fetihAn=fx;GID++;return y}""")
        bak(ad+': Çifte Saldırı aynı anda iki hazine kazandırmaz',r==0,r);bak(ad+': sayfa hatası yok',not SH,SH);g.close()
    if 'online' in A:
        # online 2v2: dört ekranda da aynı sandık, aynı puan ve bildirim; ev sahibi tam o anda çıkarsa devralan doğru yerden sürdürür
        T=open(K+'/tests/sira-testi.py',encoding='utf-8').read();G={'__file__':K+'/tests/sira-testi.py'};ar=sys.argv;sys.argv=[ar[0],'0'];exec(T[:T.index('def S8(')],G);sys.argv=ar
        x,P=G['ac'](b,True,['Ali','Berk','Cem','Deniz']);h=P[0]
        for q in P:q.evaluate("()=>{window.__n=[];const o=note;note=function(...a){__n.push(a[1]+'|'+NX(a[2]));return o(...a)}}")
        r=h.evaluate("""()=>{GID++;stopSel();clearInterval(window.QI);stopTick();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());$('q').style.display='none';exqDraw({});JK.forEach(a=>a.fill(0));ph='war';round=2;ord=[1,0,3,2];oi=0;turn=1;elim=elim.map(()=>false);bonus=[0,0,0,0];
         RG.forEach((r,i)=>{r.o=i%4;r.cap=i<4;r.v=i<4?1000:200;r.hp=i<4?3:0;r.hz=0;r.km=0;r.sh=0;r.ruin=-1});RG[8].hz=1;renderOrd();busy=true;step=()=>{};draw();OLH.snap();const a=SC(1);fin(8)(true,false);OLH.snap();return SC(1)-a}""");h.wait_for_timeout(3500)
        D=[q.evaluate("()=>({h:RG.findIndex(r=>r.hz),c:HZG&&HZG.k,n:__n.filter(t=>t.startsWith('HAZİNE ALINDI')),s:OWN().map(SC).sort().join()})") for q in P]
        bak('online 2v2: dört ekranda sandık aynı yeni yerde, puanlar aynı, bildirim çıkar',r==600 and D[0]['h'] not in(-1,8) and all(d['h']==D[0]['h']==d['c'] and d['s']==D[0]['s'] and len(d['n'])==1 for d in D),[r,D])
        G['cik'](P,'()=>showMenu()');P[1].wait_for_timeout(6000);E=[q.evaluate("()=>({h:RG.filter(r=>r.hz).length,k:RG.findIndex(r=>r.hz),host:OL.on&&!OL.g,b:bonus.reduce((a,c)=>a+c,0)})") for q in P[1:]]
        bak('online 2v2: ev sahibi çıkınca sandık ve hazine puanı korunur',any(e['host'] for e in E) and all(e['h']==1 and e['b']>=200 for e in E),[D[0]['h'],E]);bak('online 2v2: sayfa hatası yok',not G['HATA'],G['HATA']);x.close()
    b.close()
print('SONUÇ:','TAMAM' if not HATA else 'HATA %d'%len(HATA));sys.exit(1 if HATA else 0)
