"""Online rövanş testi: üç oyuncu (sahte oda). Biri basınca diğerleri görür, üçü basınca aynı kişilerle başlar;
kaybolan istek de denenir. Biri ayrıldıysa rövanş yoktur, düğme ayrılanların adını söyler
(3: sonuç ekranında oyuncu ve oda sahibi ayrılır; 4: biri maç sırasında, biri sonuç ekranında ayrılır). Kullanım: python3 -I tests/rovans-testi.py 3|4 [görüntü klasörü]"""
import os, sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'online-testi.py');exec(compile(open(R,encoding='utf-8').read().split('if __name__ == "__main__":')[0].replace('__file__',repr(R)),'on','exec'))
TUR=sys.argv[1] if len(sys.argv)>1 else '3';M4=TUR=='4';D=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None;srv=serve();url="http://127.0.0.1:%d/index.html"%srv.server_address[1]
def ok(k,m):print(("TAMAM " if k else "HATA ")+m);k or HATA.append(m)
def cek(p,ad):
    if D:p.screenshot(path=D+ad.replace('_',TUR+'_',1))
DUR="()=>{const e=document.querySelector('.ovl.end');return{end:!!e,b:e?e.querySelector('.b1').textContent:'',dis:e?e.querySelector('.b1').disabled:null,ist:e?e.querySelector('.b1').classList.contains('ist'):null,yok:e?e.querySelector('.b1').classList.contains('yok'):null,pil:e?[...e.querySelectorAll('.mskv')].filter(v=>v.querySelector('.rvp')).map(v=>(NM[+v.dataset.p])+':'+v.querySelector('.rvp').textContent).sort():[],ntf:[...document.querySelectorAll('#ntfs .ntf:not(.out) .nx')].map(x=>x.innerText.replace(/\\n/g,' | ')),ph,mid:OL.mid,ad:(NM).map(String),bot:(BOT).slice(),on:OL.on,g:OL.g}}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path="/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else pw.chromium.launch();ctx=b.new_context(viewport={"width":932,"height":430});U={"u-ev":"Ali","u-e":"Emre","u-c":"Can"};P={}
    for uid,nick in U.items():
        p=ctx.new_page();p.add_init_script("localStorage.setItem('fa_set',JSON.stringify({s:1,m:1,d:1,l:0,g:0,b:0}));localStorage.setItem('fa_gqs','1')");p.on("pageerror",lambda e,n=nick:'accounts.google.com' in (e.stack or '') or ok(False,n+" sayfa hatası: "+str(e)[:200]));p.goto(url);P[nick]=p
    P['Ali'].wait_for_timeout(2500)
    for (uid,nick) in U.items():
        p=P[nick];p.evaluate("()=>document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove())");p.evaluate(MOCK,[uid,nick,U]);p.evaluate("()=>OLH.open()")
    A,E,C=P['Ali'],P['Emre'],P['Can'];A.wait_for_timeout(1500)
    menu_tikla(A,"Oda Kur");menu_tikla(A,"Takım Savaşı" if M4 else "3 Kişilik");menu_tikla(A,"Odayı Aç")
    kod=A.evaluate("()=>document.querySelector('#menu .code').textContent.trim().toLowerCase()")
    for p in(E,C):p.evaluate("c=>OLH.join(c,'')",kod);p.wait_for_timeout(1500)
    A.wait_for_timeout(1500)
    menu_tikla(A,"Oyunu Başlat");A.evaluate("()=>{const b=document.querySelector('#tmbq button');b&&b.click()}")
    bekle=lambda ms:A.wait_for_timeout(ms)
    d=lambda n:P[n].evaluate(DUR)
    def bas(n):P[n].evaluate("()=>document.querySelector('.ovl.end .b1').click()")
    def bitir():
        bekle(2500);[P[n].evaluate("()=>{if(OL.on){jsClose();document.querySelectorAll('.cfm,.gqd,.coach').forEach(e=>e.remove())}}") for n in P];A.evaluate("()=>{const w=0;ph='over';busy=true;stopSel();showEnd(0,SC(0),false);OLH.snap()}");bekle(2600)
    bitir();x=[d(n) for n in P];mid1=x[0]['mid']
    ok(all(v['end'] and v['b']=='Rövanş' and not v['dis'] for v in x),"üç ekranda da Rövanş düğmesi: %s"%[v['b'] for v in x])
    bas('Emre');bekle(700);x={n:d(n) for n in P};print({n:(v['b'],v['ist'],v['pil'],v['ntf']) for n,v in x.items()})
    ok(x['Ali']['b']=='Rövanş 1/3' and x['Can']['b']=='Rövanş 1/3' and x['Ali']['ist'] and x['Can']['ist'],"diğer iki kişide düğme 1/3 ve dikkat çekiyor")
    ok(all(any('Emre rövanş istiyor' in t for t in x[n]['ntf']) for n in('Ali','Can')),"diğer iki kişiye bildirim gitti")
    ok(all(any(t.endswith(':Rövanş') for t in v['pil']) and len(v['pil'])==1 for v in x.values()),"Emre'nin resminde etiket üç ekranda da var")
    ok(x['Emre']['b']=='Bekleniyor 1/3' and x['Emre']['dis'],"basan kişi bekliyor")
    for n in P:cek(P[n],"a_%s.png"%n)
    ok(d('Ali')['ph']=='over',"tek kişi basınca maç başlamadı")
    # Can'ın isteği yolda kaybolsun: 4 saniyelik liste ile yeniden gitmeli
    C.evaluate("()=>{window.__cut=true}");bas('Can');C.wait_for_timeout(300);C.evaluate("()=>{window.__cut=false}");ok(d('Ali')['b']=='Rövanş 1/3',"kaybolan istek henüz ulaşmadı")
    bekle(5200);ok(d('Ali')['b']=='Rövanş 2/3',"kaybolan istek kendiliğinden yeniden gitti: "+d('Ali')['b'])
    cek(A,"b_Ali.png")
    bas('Ali');bekle(500);print('başlıyor:',[d(n)['b'] for n in P]);bekle(1500)
    for _ in range(32): # yavaş makinede konuğun durumu biraz geç gelir: sabit süre değil durum beklenir (en çok 8 sn)
        if all(d(n)['ph']!='over' and not d(n)['end'] for n in P):break
        bekle(200)
    x={n:d(n) for n in P}
    ok(all(not v['end'] for v in x.values()) and len({v['mid'] for v in x.values()})==1 and x['Ali']['mid']!=mid1,"üçü basınca yeni maç başladı, maç kimliği tek ve yeni")
    ok(all({'Ali','Emre','Can'}-{n}<=set(v['ad']) for n,v in x.items()),"aynı kişiler: %s"%[v['ad'] for v in x.values()])
    ok(all(v['bot'].count(True)==(1 if M4 else 0) for v in x.values()),"bot sayısı doğru: %s"%[v['bot'] for v in x.values()])
    ok(all(v['ph']!='over' for v in x.values()),"evre: %s"%[v['ph'] for v in x.values()])
    def yok(n,kim,ad):
        P[n].evaluate("()=>document.querySelectorAll('#ntfs .ntf').forEach(x=>x.remove())");bas(n);bekle(350);v=d(n)
        ok(v['end'] and v['yok'] and not v['dis'] and v['b']=='Rövanş' and v['ntf']==[kim+' ayrıldı | Rövanş yapılamıyor'],"%s: düğme soluk, basınca '%s ayrıldı' (%s, %s)"%(ad,kim,v['b'],v['ntf']))
        return v
    git=lambda n:P[n].evaluate("()=>showMenu()")
    if not M4:
        # ikinci maç bitti, Emre bastı, Can sonuç ekranından ayrıldı
        bitir();bas('Emre');bekle(500);git('Can');bekle(900);x={n:d(n) for n in('Ali','Emre')}
        ok(all(v['pil']==[t for t in v['pil'] if t.endswith('Ayrıldı')] and len(v['pil'])==1 for v in x.values()),"Can'ın resminde Ayrıldı yazıyor: %s"%[v['pil'] for v in x.values()])
        ok(all(any('Can ayrıldı' in t for t in v['ntf']) for v in x.values()),"ayrılma bildirimi iki ekranda")
        for n in('Ali','Emre'):yok(n,'Can',n);cek(P[n],"c_%s.png"%n)
        bekle(5000);ok(all(d(n)['ph']=='over' and d(n)['end'] for n in('Ali','Emre')),"kimse kendiliğinden yeni maça geçmedi")
        # oda sahibi de ayrıldı
        git('Ali');bekle(1200);yok('Emre','Can ve Ali','Emre, oda sahibi de ayrılınca');cek(E,"d_Emre.png")
        git('Emre');bekle(700);ok(E.evaluate("()=>!OL.on&&document.getElementById('menu').style.display!='none'"),"konuk menüye dönebildi")
    else:
        # Can ikinci maçın ortasında ayrıldı, yerine bot oynadı
        bekle(1500);git('Can');bekle(1500);bitir();x={n:d(n) for n in('Ali','Emre')}
        ok(all(v['yok'] and not v['pil'] for v in x.values()),"maç sırasında ayrılan varsa rövanş yok, botun resminde etiket yok")
        for n in('Ali','Emre'):yok(n,'Can',n+', maç sırasında ayrılan')
        git('Emre');bekle(1200);yok('Ali','Can ve Emre','Ali, iki kişi ayrılınca');cek(A,"c_Ali.png")
    b.close()
print("SONUÇ:","%d HATA"%len(HATA) if HATA else "TEMİZ")
sys.exit(1 if HATA else 0)
