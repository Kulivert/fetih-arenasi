# Maç sonu ekranı: kürsüde sıra, kazanılan altın ve TP (kullanıcı istedi, v7.07).
# Kullanım: python3 -I tests/bitis-testi.py [932 667 568] ; --resim KLASÖR ekran görüntüsü bırakır
import sys
RES=sys.argv[sys.argv.index('--resim')+1] if '--resim' in sys.argv else None
EN=[int(a) for a in sys.argv[1:] if a.isdigit()] or [932,667,568]
P0=__file__.replace('bitis-testi','isi-testi');t=open(P0,encoding='utf-8').read();sys.argv=[P0];g={'__name__':'x','__file__':P0};exec(compile(t[:t.index('class Mac:')],'t','exec'),g)
from playwright.sync_api import sync_playwright
HT=0
def bak(ad,ok,ek=''):
    global HT
    if ok:print('TAMAM',ad)
    else:HT+=1;print('HATA ',ad,str(ek)[:700])
# puanlar [ben, 1, 2(, 3)], sunucu yanıtı, yönetici mi → altın yazısı, TP yazısı, TP notu (None: ilerleme sayısı)
D=[('normal',0,[3600,3500,1200],{'gold':500,'added':42,'xp':462,'xm':462,'xadd':70},0,'+42','altın','+70 TP',None),
 ('üçüncü elendi, yönetici',0,[3600,3500,0],{'gold':500,'added':42,'xp':300,'xm':300,'xadd':0},1,'+42','altın','+0 TP','Normal modda verilir'),
 ('günlük sınır',0,[3600,0,0],{'gold':500,'added':0,'capped':True,'xp':300,'xm':300,'xadd':0},0,'+0','altın · sınır doldu','+0 TP','günlük sınır doldu'),
 ('çok kısa maç',0,[3600,3500,1200],{'gold':500,'added':0,'xp':300,'why':'erken'},0,'+0','altın · kısa maç','+0 TP','çok kısa maç'),
 ('takım savaşı',1,[3600,0,3500,0],{'gold':500,'added':60,'xp':462,'xm':462,'xadd':87},0,'+60','altın','+87 TP',None)]
# sunucu yerine geçen nesne: bilet açar, maç kapanınca denemenin yanıtını döner
SAHTE="""()=>{window.SAHTE=()=>{const S={friends:{},msgMine:async()=>[],friendBoard:async()=>({rows:[]}),session:async()=>({user:{id:'u1'}}),goldEarn:async()=>null,matchOpen:async()=>'t1',matchClose:async()=>window.__R,wallet:async()=>({gold:458,admin:!!window.__Y,owned:[],equipped:{}})};
 window.FA_SRV=Object.assign(window.FA_SRV||{},{__supa:new Proxy(S,{get:(o,k)=>k in o?o[k]:typeof k=='string'&&k!='then'?async()=>null:undefined})})}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--mute-audio'])
    for w,h,Y in [(w,h,y) for w,h in ((932,430),(667,375),(568,320)) if w in EN for y in (0,1)]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,service_workers='block');p=c.new_page();er=[];p.on('pageerror',lambda e:er.append(str(e)[:300]))
        c.route('**/*',lambda r:r.fulfill(body='{"v":"1","apk":6,"google":1}',content_type='application/json') if 'version.json' in r.request.url else r.continue_() if '127.0.0.1' in r.request.url else r.abort())
        # sahte sunucu oyunun ilk isteğinden önce takılır: gerçek istemciye giden bir oturum sorusu geç dönerse cüzdanı siler
        p.add_init_script(g['INIT']+";try{localStorage.setItem('fa_tk7','1')}catch(e){};window.__Y=%d;if(self===top)addEventListener('DOMContentLoaded',()=>{(%s)();SAHTE()});"%(Y,SAHTE));p.goto(g['U']);p.wait_for_timeout(3700)
        for ad,m4,sc,r,yon,A,AY,T,TN in D:
            if yon!=Y:continue
            p.evaluate("([m,sc,r,y])=>{document.querySelectorAll('.ovl,.jsel,.cfm').forEach(e=>e.remove());M4REQ=!!m;M4ON=false;$('menu').style.display='none';TUT.on=false;DF=1;BJ=1;window.__R=r;window.__Y=y;SAHTE();start()}",[m4,sc,r,yon])
            p.wait_for_selector('.jsel .jtl',timeout=8000)
            if yon:p.wait_for_function("()=>walD()=='∞'",timeout=8000) # maç bitmeden cüzdan gelmiş olmalı
            p.evaluate("""([m,sc])=>{GID++;stopSel();document.querySelectorAll('.ovl,.jsel').forEach(e=>e.remove());ph='war';round=ROUNDS;const n=m?4:3;elim=OWN().map((p,i)=>!sc[i]);RG.forEach((r,i)=>{r.cap=false;r.hp=0;r.v=0;r.o=i<n?(sc[i]?i:0):0});bonus=OWN().map(()=>0);sc.forEach((v,i)=>{if(v)RG[i].v=v});draw();
             MAC.q=19;MAC.ok=10;showEnd(0,m?TSC(0):SC(0),false)}""",[m4,sc]);p.wait_for_timeout(2300)
            y=p.evaluate("""()=>{const E=document.querySelector('.ovl.end'),q=s=>E.querySelector(s),R=e=>e.getBoundingClientRect(),K=[...E.querySelectorAll('.msks')].map(k=>{const b=k.querySelector('.mskb'),i=k.querySelector('i'),s=k.querySelector('strong'),a=R(b),c=R(i);return[+k.className.match(/msk(\\d)/)[1],s?s.textContent:'',i.offsetWidth>0?i.textContent:'',c.top>=a.top-1&&c.bottom<=a.bottom+3]}),g=q('.gnp'),x=q('.xpn'),t=[...E.querySelectorAll('.gnp,.xpn,.gnp *,.xpn *,.eb button')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth&&getComputedStyle(e).display!='inline').map(e=>e.className+':'+e.textContent.slice(0,30));
             return{K:K.sort((a,b)=>a[0]-b[0]),g:g&&[g.querySelector('b').textContent,g.querySelector('small').textContent],x:x&&[x.querySelector('b').textContent,x.querySelector('em').textContent],yan:g&&x&&Math.abs(R(g).top-R(x).top)<3,t,alt:R(q('.eb')).bottom<=innerHeight+1,tas:g&&x&&[g,x].every(e=>[...e.children].every(c=>R(c).left>=R(e).left-1&&R(c).right<=R(e).right+1))}}""")
            L=[sc[0]+sc[2],sc[1]+sc[3]] if m4 else sc;S=sorted(L,reverse=True);ek='%dx%d %s: '%(w,h,ad)
            bak(ek+'kürsüde her sıranın numarası görünüyor, 0 puan yazmıyor',[k[0] for k in y['K']]==list(range(1,len(S)+1)) and all(k[2]==str(k[0]) and k[3] and k[1]==(str(v) if v else '') for k,v in zip(y['K'],S)),y['K'])
            bak(ek+'altın ve TP yan yana yazıyor',y['g']==[A,AY] and y['x'] and y['x'][0]==T and (y['x'][1]==TN if TN else '/' in y['x'][1]) and y['yan'] and y['tas'] and not y['t'] and y['alt'],y)
            if RES:p.screenshot(path=RES+'/bitis-%d-%s.png'%(w,ad.split()[0].strip(',')))
        bak('%dx%d%s sayfa hatası yok'%(w,h,' yönetici' if Y else ''),not er,er);c.close()
    b.close()
print('SONUÇ:','TAMAM' if not HT else '%d HATA'%HT);sys.exit(1 if HT else 0)
