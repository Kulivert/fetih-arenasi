G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt2.py',encoding='utf-8').read().split("if __name__")[0],'vt','exec'))
O='/tmp/claude-0/s/974029130000/scratchpad/vit/'
CL="document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());"
try:
  with sync_playwright() as p:
    b,pg,errs=open_(p,ST,844,390)
    pg.evaluate(CL+"OLH.vitrin()");pg.wait_for_timeout(1700)
    chk('ilk giriş, Lig sekmesi',pg.locator('.vyn').count()==0 and pg.locator('.vlg').count()==1)
    chk('kupa sayacı doğru bitti',pg.inner_text('#vcn')=='1.315',pg.inner_text('#vcn'))
    pg.locator('.vpt button').nth(4).click();pg.wait_for_timeout(500)
    chk('kilitli lig: kalan kupa',pg.inner_text('.vcs')=='Elmas Lig\n285 kupa kaldı',pg.inner_text('.vcs'));pg.screenshot(path=O+'d-kilitli.png')
    pg.locator('.vgo').click();pg.wait_for_timeout(500)
    chk('sıradaki rozet Rozetler sekmesini açtı','Altın Lig' in pg.inner_text('.vdt'))
    pg.locator('.vrw button[data-k="g10"]').click();pg.wait_for_timeout(300)
    chk('kazanılan rozet ayrıntısı','Fatih' in pg.inner_text('.vdt') and 'Ödülü Al' in pg.inner_text('.vdt'))
    pg.evaluate("window.__stats.badges.push({code:'altin',season:0});window.__stats.cups=1405;window.__stats.best_cups=1405;window.__stats.tier='altin';OLH.vitrin()");pg.wait_for_timeout(1500)
    chk('yeni rozet: Rozetler açıldı, etiket var',pg.locator('.vrz .vyn').count()==8 and 'Altın Lig' in pg.inner_text('.vdt'));pg.screenshot(path=O+'d-yeni.png')
    pg.evaluate("OLH.vitrin()");pg.wait_for_timeout(1300);chk('ikinci girişte Lig açılıyor', pg.locator('.vlg').count()==1)
    pg.locator('.vlg .vrk').click();pg.wait_for_timeout(700);chk('Sıralama açıldı','Sıralama' in pg.inner_text('#menu'))
    pg.evaluate("OLH.vitrin()");pg.wait_for_timeout(900);pg.locator('.bkb').click();pg.wait_for_timeout(600);chk('Geri menüye döndü',pg.evaluate("document.getElementById('menu').classList.contains('mm')"))
    # sunucudan gelen ad kaçışlanıyor mu, boş alanlar
    pg.evaluate("window.__stats={cups:1000,tier:'acemi',games:0,wins:0,season:1,nick:'<img src=x onerror=window.__x=1>'};OLH.vitrin()");pg.wait_for_timeout(1500)
    for t in('roz','sez','lig'): pg.locator('.vxt [data-t=%s]'%t).click();pg.wait_for_timeout(200)
    chk('eksik veri ve kötü ad',pg.evaluate("!window.__x") and 'undefined' not in pg.inner_text('.vx') and 'NaN' not in pg.inner_text('.vx'),pg.inner_text('.vx'));print(pg.inner_text('.vx').replace('\n',' ')[:200])
    pg.evaluate("window.__stats=%s"%json.dumps(dict(LEG,nick='Rakip')))
    chk('sayfa hatası yok',not errs,errs);b.close()
    # odul
    b,pg,errs=open_(p,LEG,844,390,extra="window.__cl=['ilk_oyun:0','sezon_top10:1'];")
    pg.evaluate(CL+"OLH.vitrin()");pg.wait_for_timeout(1600)
    chk('bekleyen sayıları: Rozetler 13, Sezon 3',pg.inner_text('.vxt [data-t=roz] em')=='13' and pg.inner_text('.vxt [data-t=sez] em')=='3',pg.inner_text('.vxt'))
    chk('Tümünü Al toplamı',pg.inner_text('.vxa').split()[-1]=='2.655',pg.inner_text('.vxa'))
    pg.locator('.vxt [data-t=roz]').click();pg.wait_for_timeout(300);pg.locator('.vrw button[data-k=g10]').click();pg.wait_for_timeout(200)
    pg.locator('.vcl').click();pg.wait_for_timeout(350);pg.screenshot(path=O+'d-odul.png');pg.wait_for_timeout(400)
    chk('g10 istendi, düğme kalktı, sayı 12',pg.evaluate('window.__cb')==[{'c':'g10','s':0}] and pg.locator('.vcl').count()==0 and 'Ödül alındı' in pg.inner_text('.vdt') and pg.inner_text('.vxt [data-t=roz] em')=='12',pg.evaluate('window.__cb'))
    chk('cüzdan güncellendi',pg.evaluate('window.walG()')==185)
    pg.locator('.vxt [data-t=sez]').click();pg.wait_for_timeout(300);pg.screenshot(path=O+'d-sezon.png');pg.locator('.vps button:not([disabled])').first.click();pg.wait_for_timeout(500)
    chk('sezon rozeti sezonuyla istendi',pg.evaluate('window.__cb[1]')=={'c':'sezon_sampiyon','s':3},pg.evaluate('window.__cb'))
    pg.locator('.vxa').click();pg.wait_for_timeout(600);chk('Tümünü Al: hepsi bitti',pg.evaluate('window.__cb[2]')=={} and pg.locator('.vyn').count()==0 and pg.locator('.vxa').count()==0 and pg.inner_text('.vxe')=='Kariyer')
    pg.evaluate("window.__cl=[];window.__fz=1;OLH.vitrin()");pg.wait_for_timeout(1400);pg.locator('.vxa').click();pg.wait_for_timeout(400);chk('yönetici modunda alınmış sayılmıyor',pg.locator('.vxa').count()==1)
    pg.evaluate("window.__nosql=1;OLH.vitrin()");pg.wait_for_timeout(1400);pg.locator('.vxt [data-t=roz]').click();pg.wait_for_timeout(300);chk('SQL yokken ödül görünmüyor',pg.locator('.vpz,.vcl,.vxa,.vyn').count()==0 and 'Kazanıldı' in pg.inner_text('.vdt'))
    chk('sayfa hatası yok 4',not errs,errs);b.close()
    # başka oyuncu: sıralama -> vitrin
    fb="case\"my_friends\":"
    b,pg,errs=open_(p,dict(LEG,nick='Rakip'),844,390)
    pg.evaluate(CL+"(async()=>{const S=window.FA_SRV.__supa;S.friendBoard=async()=>({season:4,season_end:window.__stats.season_end,now:window.__stats.now,rows:[{id:'u9',nick:'Rakip',tier:'efsane',cups:1910}]});OLH.rankOpen()})()");pg.wait_for_timeout(1200)
    pg.locator('.rk1').first.click();pg.wait_for_timeout(1500);pg.screenshot(path=O+'d-rakip.png')
    chk('rakip vitrini: Bildir düğmesi, "ligin" yazmıyor',pg.locator('.vxm').count()==1 and 'Şu anki ligi' in pg.inner_text('.vcs') and 'ligin' not in pg.inner_text('.vcs'))
    pg.locator('.vxm').click();pg.wait_for_timeout(500);chk('bildir kartı açıldı','Rakip' in pg.inner_text('body') and pg.locator('.pmd,.cfm').count()>0)
    chk('sayfa hatası yok 2',not errs,errs);b.close()
    # misafir
    gu={'id':'m1','email':'m-6b61@misafir.fetiharenasi.app','app_metadata':{'provider':'email','providers':['email']},'user_metadata':{},'identities':[]}
    globals()['FAKE']=FAKE.replace("const rpc=async(n,a)=>{","const rpc=async(n,a)=>{if(n==='my_stats')return{data:window.__stats,error:null};",1)
    b,pg,errs=run(p,'mis',seed={'st':{'users':{'m1':gu},'profiles':{'m1':{'nick':'karta'}},'looks':{}},'ses':ses(gu)},extra="window.__stats=%s;localStorage.setItem('fa_guest',JSON.stringify({n:'ka',p:'x'}));"%json.dumps(dict(NEW,nick='karta')))
    pg.evaluate(CL+"document.querySelectorAll('#gacv').forEach(e=>e.remove());OLH.vitrin()");pg.wait_for_timeout(1500)
    chk('misafir kendi vitrinini açabiliyor',pg.locator('.vlg').count()==1 and pg.locator('.cfm.gst').count()==0);chk('sayfa hatası yok 3',not errs,errs);b.close()
finally: SRV.kill()
print(len(OK),'tamam',len(BAD),'hata')
