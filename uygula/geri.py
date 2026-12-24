# Android geri tuşu: MainActivity'deki betik yeni ekranlarda beklenen işi yapıyor mu?  python3 -I geri.py PORT KÖK
import sys,re
PO,K=sys.argv[1:3];S='/tmp/claude-0/s/974029130000/scratchpad/'
kod=open(S+'giris/ucus.py',encoding='utf-8').read();kod=kod[:kod.index("import time\nAD=")];exec(kod)
G=re.search(r'evaluateJavascript\("(\(function\(\)\{try\{var b=.*?\)\(\))"',open(K+'/android/app/src/main/java/com/kulivert/fetiharenasi/MainActivity.java',encoding='utf-8').read())[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    try:
        cx,pg=ac(b);bekle(pg,gir);pg.wait_for_timeout(700);geri=lambda:pg.evaluate(G)
        ad=lambda:pg.evaluate("()=>{const g=document.getElementById('gir');return g?g.dataset.s:''}")
        bas=lambda:pg.evaluate("()=>{const m=document.getElementById('menu');if(document.querySelector('.ovl.dl'))return 'görevler';if(document.querySelector('.jsel'))return 'joker seçimi';if(m.classList.contains('mm')&&getComputedStyle(m).display!='none')return 'ana menü';const t=m.querySelector('.mtt,.wt b');return getComputedStyle(m).display=='none'?'menü kapalı':(t?t.textContent:'?')}")
        chk('girişin ilk adımında uygulama arkaya gider',geri()==0 and ad()=='sec',ad())
        pg.click('#grm');pg.wait_for_timeout(500);chk('ad adımında geri: ilk adıma döner',ad()=='ad' and geri()==1 and (pg.wait_for_timeout(400) or ad()=='sec'),ad())
        pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk','Deneme_Bir');pg.click('#gro');bekle(pg,"()=>!document.querySelector('#gir')&&!!document.querySelector('#eg .eg-p.on')",12000);pg.wait_for_timeout(500)
        chk('zorunlu eğitimde geri eğitimi kapatmaz',geri()==0 and pg.evaluate("()=>!!document.querySelector('#eg.zor')"))
        pg.evaluate("()=>{localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')}");pg.reload();bekle(pg,men);pg.wait_for_timeout(1200);tem=lambda:pg.evaluate("()=>document.querySelectorAll('.cfm,.updo,.ovl,#gacv').forEach(e=>e.remove())");tem()
        chk('ana menüde uygulama arkaya gider',geri()==0 and bas()=='ana menü',bas())
        pg.evaluate("()=>dlShow()");pg.wait_for_timeout(500);x=bas();chk('görevler penceresi kapanır',x=='görevler' and geri()==1 and (pg.wait_for_timeout(500) or bas()=='ana menü'),[x,bas()])
        for a,j in(('Online',"newGame('o')"),('Ayarlar','showSettings()'),('Jokerler','jkCat()'),('Profil','OLH.profile()'),('Mağaza','shopScreen()')):
            pg.evaluate('()=>{%s}'%j);pg.wait_for_timeout(900);tem();x=bas();r=geri();pg.wait_for_timeout(700);chk(a+' sayfasından geri dönülür',x!='ana menü' and r==1 and bas()=='ana menü',[x,r,bas()]);pg.evaluate("()=>showMenu()");pg.wait_for_timeout(250);tem()
        pg.evaluate("()=>OLH.friends()");pg.wait_for_timeout(900);x=pg.evaluate("()=>(document.querySelector('.cfm')||{}).textContent||''");r=geri();pg.wait_for_timeout(500);chk('misafirde Arkadaşlar: Google penceresi açılır, geri tuşu kapatır','Google' in x and r==1 and not pg.evaluate("()=>!!document.querySelector('.cfm')") and bas()=='ana menü',[x[:80],r,bas()])
        pg.evaluate("()=>startTut()");pg.wait_for_timeout(2600);x=pg.evaluate("()=>!!document.querySelector('#eg .eg-a')");r=geri();pg.wait_for_timeout(2600);chk('menüden açılan eğitimde geri: menüye döner',x and r==1 and not pg.evaluate("()=>!!document.querySelector('#eg')") and bas()=='ana menü',[x,r,bas()])
        pg.evaluate("()=>{M4REQ=false;offGo()}");pg.wait_for_timeout(2800);x=bas();r=geri();pg.wait_for_timeout(2600);chk('joker seçiminden geri dönülür',x=='joker seçimi' and r==1 and bas()=='ana menü',[x,r,bas()])
        pg.evaluate("()=>{M4REQ=false;offGo()}");pg.wait_for_timeout(2600);pg.evaluate("()=>jsForce()");pg.wait_for_timeout(1500);pg.evaluate("()=>{const r=document.querySelector('.rkg');r&&r.click()}");pg.wait_for_timeout(2200)
        chk('maçta geri maçı bozmaz',geri()==0 and bas()=='menü kapalı',bas());pg.evaluate("()=>askExit()");pg.wait_for_timeout(400);r=geri();pg.wait_for_timeout(400);chk('çıkış onayı geri tuşuyla kapanır',r==1 and not pg.evaluate("()=>!!document.querySelector('.cfm')") and bas()=='menü kapalı',[r,bas()])
        chk('sayfa hatası yok',not pg.E,pg.E)
    finally:b.close()
srv.shutdown();print('SONUÇ: %d tamam, %d hata'%tuple(n))
