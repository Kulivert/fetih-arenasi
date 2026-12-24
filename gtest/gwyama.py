# gw.py'yi yeni giriş ekranına ve zorunlu eğitime uyarlar: python3 -I gwyama.py KÖK PORT ÇIKTI
import sys,re
R,PO,C=sys.argv[1:4];D='/tmp/claude-0/s/974029130000/scratchpad/'
s=open(D+'gtest/gw.py',encoding='utf-8').read()
def ed(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),n,a[:110]);s=s.replace(a,b)
ed("R='/home/user/fetih-arenasi'","R=%r"%R);ed('PORT=8771','PORT='+PO)
ed("open(D+'/sahte-supabase.js'","open('%sgiris/sahte.js'"%D)
ed("def txt(pg,sel):","""def kapi(pg):   # yeni giriş ekranı: menü yerine doğrudan açılır
    pg.wait_for_selector('#gir:not(.son) .gr-a button',timeout=7000);pg.wait_for_timeout(900)
def egt(pg):   # ilk hesapta zorunlu eğitim başlar; testte bitirilip menüye geçilir
    try:pg.wait_for_function("()=>typeof EG!='undefined'&&EG.e&&!document.getElementById('gir')",timeout=8000)
    except Exception:return False
    pg.wait_for_timeout(300);pg.evaluate('()=>egBit()');pg.wait_for_function("()=>!document.getElementById('eg')&&!document.getElementById('blt')",timeout=7000);pg.wait_for_timeout(400);return True
def misafirAc(pg,ad):   # misafir hesabını ekrandan açar
    kapi(pg);pg.click('#grm');pg.wait_for_timeout(300);pg.fill('#nk',ad);pg.click('#gro')
def txt(pg,sel):""")
s,n=re.subn(r"pg\.click\('#ab1'\);pg\.wait_for_timeout\(\d+\);?","kapi(pg);",s);print('giriş ekranı adımı:',n)
s=s.replace("kapi(pg);\n","kapi(pg)\n")
ed("chk('1 misafir seçeneği var','Misafir' in txt(pg,'#menu'))","chk('1 misafir seçeneği var','Misafir' in txt(pg,'#gir'))")
ed("    chk('1b Google kapalı: e-posta girişi duruyor',","    pg.click('#grp');pg.wait_for_timeout(700)\n    chk('1b Google kapalı: e-posta girişi duruyor',")
ed("pg.fill('#gnk','Kartal1');pg.click('#gok');pg.wait_for_timeout(2500)","pg.fill('#gnk','Kartal1');pg.click('#gok');chk('2 yeni hesapta eğitim açıldı',egt(pg));pg.wait_for_timeout(700)")
ed("pg.evaluate('window.__gso')==1 and pg.locator('#ab1').count()==1","pg.evaluate('window.__gso')==1 and pg.locator('#gir').count()==1")
ed("pg.locator('#gacv').count()==0 and pg.locator('#ab1').count()==1","pg.locator('#gacv').count()==0 and pg.locator('#gir').count()==1")
ed("pg.locator('button.mi',has_text='Misafir olarak oyna').click()","pg.click('#grm')",3)
ed("pg.fill('#nk','Deneme1');pg.locator('button.mi',has_text='Başla').click();pg.wait_for_timeout(2500)","pg.fill('#nk','Deneme1');pg.click('#gro');chk('9 yeni misafirde eğitim açıldı',egt(pg));pg.wait_for_timeout(500)")
ed("pg.fill('#nk','Deneme1');pg.locator('button.mi',has_text='Başla').click();pg.wait_for_timeout(1500)","pg.fill('#nk','Deneme1');pg.click('#gro');pg.wait_for_timeout(1500)")
for ad in('IdDeneme','Silinecek'):ed("pg.evaluate(\"window.FA_SRV.__supa.guestNew('%s')\");pg.wait_for_timeout(3500)"%ad,"misafirAc(pg,'%s');egt(pg);pg.wait_for_timeout(2500)"%ad)
ed("'Son Onay' in txt(pg,'.cfm')","'son onay' in txt(pg,'.cfm').lower()")
ed("    pg.screenshot(path=D+'/W-kart.png')\n","")   # görüntü almak uzun sürüyor, hayalet dokunuş penceresini kaçırıyordu
# bölümler yan yana çalışabilsin: gwd.py [bölüm …]  (W 1 1b 2 3 …)
L=s.split('\n');i=next(k for k,x in enumerate(L) if x.startswith('with sync_playwright()'));j=next(k for k,x in enumerate(L) if x.startswith('SRV.terminate()'))
B=[];cur=None
for x in L[i+1:j]:
    m=re.match(r'    # (W|\d+b?)\) ',x)
    if m:cur=[m[1],[]];B.append(cur)
    if cur is None:continue
    cur[1].append(x)
ort="    eu=u_email('e1','eski@hotmail.com','Eskici');mu=u_email('m1','m-6b61727461@misafir.fetiharenasi.app','karta');mu['user_metadata']['guest']=True;import hashlib"
g=[L[i],ort,"    SEC=sys.argv[1:]"]
for ad,x in B:g+=["    if not SEC or %r in SEC:"%ad]+['    '+y if y.strip() else y for y in x]
s='\n'.join(L[:i]+g+L[j:]);open(C,'w',encoding='utf-8').write(s);print('bölümler:',[a for a,_ in B])
