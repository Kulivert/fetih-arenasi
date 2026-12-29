# Oda iletileri: soruyu oda sahibi değerlendirir, iletinin kimden geldiğini kanal belirler (v7.10).
# Kullanım: python3 -I tests/oda-guvenlik-testi.py
import sys
F=__file__.replace('oda-guvenlik-testi','online-testi');exec(open(F,encoding='utf-8').read().split('def oyun(')[0].replace('__file__',repr(F)))
def bak(ad,ok,ek=''):
    if ok:print('  TAMAM',ad)
    else:bad(ad+(' | '+str(ek)[:400] if ek!='' else ''))
s=serve();URL='http://127.0.0.1:%d/index.html'%s.server_address[1];U={'u-a':'Ali','u-b':'Berk','u-c':'Cem'}
Q=["Deneme sorusu hangisidir?","Doğru şık","Yanlış bir","Aykırı iki","Zor üç"]
TIK="a=>{const b=[...document.querySelectorAll('#q button')].find(b=>b.dataset.a===a&&!b.disabled);if(b)b.click();return !!b}"
def sor(h,g,op=None,q=Q):
    """oda sahibinden konuğa gerçek yoldan soru yollar; sonuç h.__c, ilk paket g'ye gidenlerden okunur"""
    h.evaluate("()=>{window.__gid=[];window.__c=undefined;JK[1]=JK[1].map(()=>1)}")
    h.evaluate("([q,o])=>OLH.mc(1,'Deneme',q,v=>{window.__c=v},o)",[q,op]);g.wait_for_function("()=>{const q=document.querySelector('#q');return q&&q.style.display!='none'&&q.querySelectorAll('button[data-a]').length==4}",timeout=8000)
    return h.evaluate("()=>__gid.map(x=>x[1]).filter(d=>d&&d.t=='ask').pop()")
def bitti(h,ms=9000):
    h.wait_for_function("()=>window.__c!==undefined",timeout=ms);h.wait_for_timeout(900);return h.evaluate("()=>window.__c")
JOK=lambda p,k:p.evaluate("k=>{window.WOWN=()=>true;const b=[...document.querySelectorAll('#q .sq-j')].find(b=>b.title===JKD[k].s);if(b)b.click();return !!b}",k)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.isfile('/opt/pw-browsers/chromium') else None,args=['--no-sandbox']);x=b.new_context(viewport={'width':900,'height':430});P=[]
    for u,n in U.items():
        p=x.new_page();p.on('pageerror',lambda e,n=n:'accounts.google.com' in (e.stack or '') or bad(n+' sayfa hatası: '+str(e)));p.goto(URL);p.wait_for_timeout(1500);p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo,#gir').forEach(e=>e.remove())");p.evaluate(MOCK,[u,n,U]);P.append(p)
    h,g,c=P;T=lambda p,t:p.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.includes(t));x&&x.click();return !!x}",t)
    print('[oda kurma ve katılma]')
    h.evaluate("()=>OLH.open()");h.wait_for_timeout(700);T(h,'Oda Kur');h.wait_for_timeout(600);h.evaluate("()=>{const e=document.querySelector('#menu input');if(e){e.value='gizli7';e.dispatchEvent(new Event('input',{bubbles:true}))}}");T(h,'Odayı Aç');h.wait_for_timeout(900);kod=h.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
    for p in(g,c):p.evaluate("()=>OLH.open()");p.wait_for_timeout(400)
    for sf,ad,yz in(('','şifresiz katılma','Oda şifresini de yaz'),('yanlis','yanlış şifre','Oda şifresi yanlış')):
        g.evaluate("([c,s])=>OLH.join(c,s)",[kod,sf]);g.wait_for_timeout(700);bak(ad+' kabul edilmiyor',yz in g.evaluate("()=>document.getElementById('menu').innerText") and not g.evaluate("()=>OL.on"),g.evaluate("()=>document.getElementById('menu').innerText.slice(0,200)"))
    for p in(g,c):p.evaluate("([c,s])=>OLH.join(c,s)",[kod,'gizli7']);p.wait_for_function("()=>OL.g&&OL.G>0",timeout=9000)
    bak('doğru şifreyle iki konuk da koltuğunu alıyor',[g.evaluate("()=>OL.G"),c.evaluate("()=>OL.G")]==[1,2]);bak('şifre hiçbir iletide yok','gizli7' not in ''.join(p.evaluate("()=>JSON.stringify(window.__gid||[])") for p in P))
    print('[iletiyi yollayanın kimliği]')
    oda=h.evaluate("()=>[...__kn].map(k=>k.konu).find(k=>/:0:0$/.test(k)).split(':')[1]")
    r=c.evaluate("async o=>{const y=[];for(const t of['oda:'+o+':1:2','oda:'+o+':2:1','kisi:u-a'])try{await FA_SRV.__oda.kanal(t,{});y.push(t)}catch(e){}return y}",oda);bak('üye, başkalarının kanalını açamıyor',r==[],r)
    ilk=g.evaluate("()=>[OL.g,OL.G,document.getElementById('menu').innerText]")
    for d in({'t':'welcome','slot':2,'mode':2,'v':'0'},{'t':'deny','why':'x'},{'t':'hbye'},{'t':'hb','yok':1},{'t':'ask','id':9,'k':'mc','tt':'x','q':Q}):
        c.evaluate("([o,d])=>{const k=new BroadcastChannel('k-oda:'+o+':3:2');k.postMessage({ev:'m',pl:d});k.close()}",[oda,d])
    g.wait_for_timeout(900);bak('oda sahibi olmayanın iletisi konukta hiçbir şeyi değiştirmiyor',g.evaluate("()=>[OL.g,OL.G,document.getElementById('menu').innerText]")==ilk)
    T(h,'Oyunu Başlat');h.wait_for_function("()=>document.querySelector('.jsel .jtl')",timeout=15000)
    for p in P:
        p.wait_for_function("()=>document.querySelector('.jsel .jtl')",timeout=9000);p.evaluate("()=>{document.getElementById('jrnd').click();document.getElementById('jgo').click()}")
    h.wait_for_function("()=>ph=='setup'||RG.some(r=>r.o>=0)&&!document.querySelector('.jsel')",timeout=20000)
    # oyunun kendi akışı durdurulur, sorular buradan yollanır
    h.evaluate("()=>{GID++;for(let i=1;i<3;i++)JK[i]=JK[i].map(()=>1);busy=false}");g.evaluate("()=>{window.WOWN=()=>true}")
    for p in P:p.evaluate("()=>{const q=document.querySelector('#q');if(q)q.style.display='none'}")
    h.wait_for_timeout(1500)
    print('[şıklı soru]')
    a=sor(h,g);bak('soru paketinde şıklar alfabetik, doğru cevap işareti yok',a and a['q'][1:]==sorted(Q[1:]) and {k for k in a if k[0]!='_'}<={'t','id','k','tt','q','dfr','on','jk','vs','to','s'},a)
    # ileti katmanının alanları (v7.17, sunucu.js odaAc): yalnızca sıra numarası, saat ve rastgele dizi adı
    z={k:v for k,v in (a or {}).items() if k[0]=='_'};bak('iletiye eklenen sıra ve onay alanları soruya dair bilgi taşımıyor',set(z)<={'_g','_n','_b','_z','_a','_h','_e','_d'} and all(re.fullmatch(r'[a-z0-9]{0,12}',str(v)) if k in('_g','_h') else type(v) is int for k,v in z.items()),z)
    g.evaluate(TIK,Q[1]);bak('doğru şık doğru sayılıyor',bitti(h) is True)
    sor(h,g);g.evaluate(TIK,Q[2]);bak('yanlış şık yanlış sayılıyor',bitti(h) is False);bak('konuk doğru cevabı soru kapanınca görüyor',h.evaluate("()=>__gid.some(x=>x[1].t=='rv'&&x[1].a[0].a=='Doğru şık')"))
    a=sor(h,g)
    for d in({'t':'pk','id':a['id'],'ok':True,'c':'uydurma'},{'t':'a','id':a['id'],'v':True,'ok':True}):g.evaluate("([o,d])=>{const k=new BroadcastChannel('k-oda:'+o+':2:1');k.postMessage({ev:'m',pl:d});k.close()}",[oda,d])
    bak('konuğun kendi bildirdiği sonuç geçersiz',bitti(h) is False);g.evaluate("()=>{const q=document.querySelector('#q');q.style.display='none'}")
    print('[cevaba bağlı jokerler]')
    sor(h,g);k=JOK(g,0);g.wait_for_timeout(500);e=g.evaluate("()=>[...document.querySelectorAll('#q button[data-a]')].filter(b=>b.disabled).map(b=>b.dataset.a)");bak('50/50 iki yanlış şıkkı eliyor',k and len(e)==2 and Q[1] not in e,[k,e]);g.evaluate(TIK,Q[1]);bak('sonra seçilen doğru şık sayılıyor',bitti(h) is True)
    sor(h,g);k=JOK(g,2);g.evaluate(TIK,Q[3]);g.wait_for_timeout(600);k2=g.evaluate(TIK,Q[1]);bak('çift şans: yanlıştan sonra ikinci seçim sayılıyor',bitti(h) is True and k and k2,[k,k2])
    sor(h,g);k=JOK(g,4);bak('doğru cevap jokeri soruyu doğru kapatıyor',bitti(h) is True and k,k)
    a=sor(h,g,{'c':2,'pk':Q[2]});k=JOK(g,8);g.wait_for_timeout(500);bak('kopya jokeri rakibin seçimini gösteriyor',k and h.evaluate("()=>__gid.some(x=>x[1].t=='spy'&&x[1].a[1]=='Yanlış bir')"),k);g.evaluate(TIK,Q[1]);bitti(h)
    a=sor(h,g);k=JOK(g,9);g.wait_for_timeout(900);y=h.evaluate("()=>__gid.map(x=>x[1]).filter(d=>d.t=='qsw').pop()");m=g.evaluate("()=>document.querySelector('#q').innerText");bak('soru değiştir yeni soruyu cevapsız yolluyor',bool(k and y and y['a'][0][1:]==sorted(y['a'][0][1:]) and y['a'][0][0]!=Q[0]),[k,y]);bak('yeni soru ekranda',bool(y) and y['a'][0][0][:20].lower() in m.lower(),m[:120])
    g.evaluate("()=>{const b=document.querySelector('#q button[data-a]:not([disabled])');b&&b.click()}");bitti(h)
    print('[sayı sorusu]')
    def say(n):
        h.evaluate("()=>{window.__gid=[];window.__c=undefined;JK[1]=JK[1].map(()=>1)}");h.evaluate("n=>OLH.num(1,'Kaç?',(v,ms)=>{window.__c=[v,ms]},n)",n);g.wait_for_function("()=>{const q=document.querySelector('#q');return q&&q.style.display!='none'&&/Kaç/.test(q.innerText)}",timeout=8000);return h.evaluate("()=>__gid.map(x=>x[1]).filter(d=>d.t=='ask').pop()")
    yaz=lambda v:g.keyboard.type(v)
    g.bring_to_front();a=say(4321);bak('sayı paketinde cevap yok','4321' not in str(a) and 'a' not in a,a);g.wait_for_timeout(1500);yaz('77');g.keyboard.press('Enter');v=bitti(h);bak('yazılan sayı ve süre oda sahibinde ölçülüyor',v[0]==77 and 900<v[1]<4000,v)
    a=say(4321);g.evaluate("([o,d])=>{const k=new BroadcastChannel('k-oda:'+o+':2:1');k.postMessage({ev:'m',pl:d});k.close()}",[oda,{'t':'a','id':a['id'],'v':4321,'ms':1}]);v=bitti(h);bak('bildirilen süre dikkate alınmıyor',v[1]!=1,v);g.evaluate("()=>{document.querySelector('#q').style.display='none'}")
    a=say(4321);k=JOK(g,5);v=bitti(h);bak('tam isabet jokeri cevabı oda sahibinden alıyor',k and v[0]==4321,[k,v])
    a=say(4321);k=JOK(g,6);g.wait_for_timeout(600);y=h.evaluate("()=>__gid.map(x=>x[1]).filter(d=>d.t=='jr').pop()");bak('yakın cevap jokeri yakın bir sayı yazıyor',k and y and y['x']!=4321 and abs(y['x']-4321)<400,[k,y]);g.keyboard.press('Enter');v=bitti(h);bak('yazılan yakın sayı cevap oluyor',v[0]==y['x'],[v,y])
    a=say(4321);k=JOK(g,18);g.wait_for_timeout(200);yaz('9000');g.keyboard.press('Enter');g.wait_for_timeout(500);yaz('4000');g.keyboard.press('Enter');v=bitti(h);bak('iki deneme jokerinde yakın olan sayılıyor',k and v[0]==4000,[k,v])
    a=say(4321);h.evaluate("()=>OLH.sab(1)");g.wait_for_timeout(300);v=bitti(h,16000);bak('sabotajda süre kısalıyor, geç kalan cevapsız sayılıyor',v[0] is None and v[1]<=20000,v)
    b.close()
s.shutdown();print('SONUÇ:','TAMAM' if not HATA else 'BAŞARISIZ (%d)'%len(HATA));sys.exit(1 if HATA else 0)
