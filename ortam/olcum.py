# ölçüm: python3 -I olcum.py KÖK ŞABLON senaryo ÇIKTI.json [süre_dk]   senaryolar: menu, oyna, gir, oda, dur, arka, ses, acilis, dusuk
import sys,json,time,importlib.util,statistics as stt
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,SN,OUT=sys.argv[1:5];DK=float(sys.argv[5]) if len(sys.argv)>5 else 10
ENS="""(()=>{const PN=performance.now.bind(performance);const W=window.__o={raf:0,ivc:0,toc:0,iv:new Map(),dec:[],ac:0,mo:0,live:new Set()};
 const r=window.requestAnimationFrame.bind(window),si=window.setInterval.bind(window),ci=window.clearInterval.bind(window),st=window.setTimeout.bind(window);
 window.requestAnimationFrame=f=>r(t=>{W.raf++;f(t)});
 window.setInterval=(f,t,...a)=>{const id=si(typeof f==='function'?(...x)=>{W.ivc++;f(...x)}:f,t,...a);W.iv.set(id,t);return id};
 window.clearInterval=id=>{W.iv.delete(id);ci(id)};
 window.setTimeout=(f,t,...a)=>st(typeof f==='function'?(...x)=>{W.toc++;f(...x)}:f,t,...a);
 const A=window.AudioContext;if(A){const d=A.prototype.decodeAudioData;A.prototype.decodeAudioData=function(b,ok,no){const n=b.byteLength;const p=d.call(this,b,x=>{W.dec.push([Math.round(performance.now()),n,x.length*x.numberOfChannels*4,new WeakRef(x)]);ok&&ok(x)},no);return p};
  window.AudioContext=new Proxy(A,{construct(t,a){W.ac++;return new t(...a)}});window.webkitAudioContext=window.AudioContext}
 const M=window.MutationObserver;window.MutationObserver=class extends M{constructor(f){super((...a)=>{W.mo++;f(...a)})}};
 window.__say=()=>({raf:W.raf,ivc:W.ivc,toc:W.toc,mo:W.mo,iv:[...W.iv.values()].sort((a,b)=>a-b),ac:W.ac,decN:W.dec.length,decMB:+(W.dec.reduce((s,x)=>s+(x[3].deref()?x[2]:0),0)/1048576).toFixed(1),net:window.__net?__net.L.length:0,t:PN(),el:document.getElementsByTagName('*').length,ch:window.__CH?__CH.size:0})})();"""
OTO="""()=>{if(window.__oto)return;window.__oto=1;window.__mac=0;
 const vis=e=>e.offsetParent&&e.getBoundingClientRect().width>0;
 window.__bas=()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=(window.__mac%3)==2;document.getElementById('menu').style.display='none';window.__mac++;start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},900)};
 let ov=0;setInterval(()=>{if(window.__oto!==1)return;if(ph==='over'){if(!ov)ov=Date.now();if(Date.now()-ov>9000){ov=0;showMenu();setTimeout(__bas,2500)}return}ov=0;
  const o=[...document.querySelectorAll('#q button')].filter(vis);if(o.length){o[Math.floor(Math.random()*o.length)].click();return}
  const e=[...document.querySelectorAll('.ovl button')].filter(vis);if(e.length&&/[İi]zle|devam/i.test(e.map(x=>x.textContent).join(' '))){const b=e.find(x=>/[İi]zle|devam/i.test(x.textContent));b&&b.click();return}
  let r=[...document.querySelectorAll('svg path.can')];if(!r.length)r=[...document.querySelectorAll('svg path[data-i], svg [data-r]')];if(r.length)r[Math.floor(Math.random()*r.length)].dispatchEvent(new MouseEvent('click',{bubbles:true}))},1100);__bas()}"""
def met(cd,gc=True):
    if gc:
        for _ in range(2):cd.send('HeapProfiler.collectGarbage')
    x={a['name']:a['value'] for a in cd.send('Performance.getMetrics')['metrics']}
    return {'heap':round(x['JSHeapUsedSize']/1048576,1),'node':int(x['Nodes']),'lis':int(x['JSEventListeners']),'doc':int(x['Documents']),'task':x['TaskDuration'],'script':x['ScriptDuration'],'lay':int(x['LayoutCount']),'sty':int(x['RecalcStyleCount'])}
def olc(g,cd,ad,once=None):
    s=met(cd);s.update(g.evaluate('()=>__say()'));s['ad']=ad
    if once:
        d=(s['t']-once['t'])/1000;s['hiz']={'cpu%':round((s['task']-once['task'])/d*100,1),'raf/sn':round((s['raf']-once['raf'])/d,1),'iv/sn':round((s['ivc']-once['ivc'])/d,1),'mo/sn':round((s['mo']-once['mo'])/d,2),'net/dk':round((s['net']-once['net'])/d*60,1),'yerlesim/sn':round((s['lay']-once['lay'])/d,1),'stil/sn':round((s['sty']-once['sty'])/d,1)}
    R.append(s);json.dump(R,open(OUT,'w'),ensure_ascii=False);return s
R=[];O=m.Ortam(K,TPL)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--js-flags=--expose-gc','--enable-precise-memory-info'])
    c=b.new_context(viewport={'width':932,'height':430},has_touch=True)
    def ac(u,init='',**k):
        g=O.sayfa(c,u,init=ENS+init,**k);cd=c.new_cdp_session(g);cd.send('Performance.enable');cd.send('HeapProfiler.enable');return g,cd
    if SN in('menu','oyna'):
        g,cd=ac(m.UID(31),bekle=6000);g.mouse.click(466,20);s=olc(g,cd,'başta')
        if SN=='oyna':g.evaluate(OTO)
        t0=time.time();i=0
        while time.time()-t0<DK*60:
            g.wait_for_timeout(60000);i+=1;s2=olc(g,cd,'%d. dk'%i,s);s2['mac']=g.evaluate('()=>window.__mac||0');s2['ph']=g.evaluate("()=>ph+'/'+round");s=s2
        json.dump({'olcum':R,'net':g.evaluate('()=>__net.L'),'sayfa_hata':g.hata,'yutulan':g.evaluate("()=>(window.__ce&&__ce.a||[]).map(x=>x.m)"),'sunucu_hata':O.hata,'iv':g.evaluate("()=>[...__o.iv.values()]")},open(OUT,'w'),ensure_ascii=False)
    if SN=='gir':
        g,cd=ac(m.UID(31),bekle=5000);olc(g,cd,'menü 0')
        for i in range(10):
            g.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=%s;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}"%('true' if i%2 else 'false'));g.wait_for_timeout(9000);g.evaluate("()=>showMenu()");g.wait_for_timeout(1500);olc(g,cd,'menü %d'%(i+1))
    if SN=='oda':
        g,cd=ac(m.UID(31),bekle=5000);olc(g,cd,'menü 0')
        for i in range(10):
            g.evaluate("()=>OLH.open()");g.wait_for_timeout(1000)
            tik=lambda t:g.evaluate("t=>{const x=[...document.querySelectorAll('#menu button')].find(x=>x.offsetParent&&x.innerText.toLocaleUpperCase('tr').includes(t.toLocaleUpperCase('tr')));if(x){x.click();return true}return false}",t)
            for t in('Oda Kur','3 Kişilik','Odayı Aç'):
                if not tik(t):print('yok',t)
                g.wait_for_timeout(700)
            g.wait_for_timeout(500)
            if not tik('Odayı Kapat'):print('kapat yok')
            g.wait_for_timeout(500);g.evaluate("()=>showMenu()");g.wait_for_timeout(700);olc(g,cd,'oda %d'%(i+1))
    if SN=='dur':
        g,cd=ac(m.UID(31),bekle=4000);g.evaluate(OTO);g.wait_for_timeout(9000);g.evaluate("()=>{window.__oto=2}")
        a=olc(g,cd,'maç');g.wait_for_timeout(10000);a=olc(g,cd,'maç 10 sn',a);print('açık pencere:',g.evaluate("()=>[...document.querySelectorAll('.cfm,.ovl')].map(x=>x.className+': '+x.innerText.slice(0,60))"),g.evaluate('()=>[ph,round,OL.on]'));g.evaluate("()=>{document.querySelectorAll('.cfm').forEach(x=>x.remove());gameMenu()}");g.wait_for_timeout(1500);g.screenshot(path=OUT.replace('.json','.png'));print('duraklı mı',g.evaluate("()=>__paused()"));a=olc(g,cd,'duraklatıldı');g.wait_for_timeout(10000);a=olc(g,cd,'duraklama 10 sn',a)
        g.evaluate("()=>{const x=[...document.querySelectorAll('.cfm button,.ovl button')].filter(x=>x.offsetParent);const y=x.find(b=>/devam/i.test(b.textContent))||x[0];y&&y.click()}");g.wait_for_timeout(1500);print('sürüyor mu',not g.evaluate("()=>__paused()"));a=olc(g,cd,'devam');g.wait_for_timeout(10000);olc(g,cd,'devam 10 sn',a)
    if SN=='arka':
        g,cd=ac(m.UID(31),bekle=6000)
        for ad in('menü','maç'):
            if ad=='maç':g.evaluate(OTO);g.wait_for_timeout(9000)
            a=olc(g,cd,ad+' açık');g.wait_for_timeout(15000);a=olc(g,cd,ad+' açık 15 sn',a)
            g.evaluate("()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});Object.defineProperty(document,'visibilityState',{get:()=>'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'))}");g.wait_for_timeout(1500);a=olc(g,cd,ad+' arka');g.wait_for_timeout(45000);a=olc(g,cd,ad+' arka 45 sn',a);a['net_liste']=g.evaluate("()=>__net.L.slice(-20)")
            g.evaluate("()=>{delete document.hidden;delete document.visibilityState;document.dispatchEvent(new Event('visibilitychange'))}");g.wait_for_timeout(2000)
    if SN=='ses':
        for ad,init in(('ses açık',''),('müzik kapalı',"localStorage.setItem('fa_mus','0');localStorage.setItem('fa_mu','0');"),('hepsi kapalı',"localStorage.setItem('fa_snd','0');localStorage.setItem('fa_mus','0');localStorage.setItem('fa_mute','1');")):
            g,cd=ac(m.UID(31),init,bekle=4000);g.mouse.click(466,20);g.wait_for_timeout(9000);a=olc(g,cd,ad);a['liste']=g.evaluate("()=>__o.dec.map(x=>[x[0],x[1],+(x[2]/1048576).toFixed(2)])");g.evaluate(OTO);g.wait_for_timeout(12000);olc(g,cd,ad+' maçta');g.close()
    b.close()
O.kapat()
if SN in('dur','gir','oda','arka','ses'):json.dump(R,open(OUT,'w'),ensure_ascii=False)
for s in R:print(s['ad'],{k:s[k] for k in('heap','node','lis','el','decMB','decN','ac','ch','net')},s.get('hiz',''),'iv',len(s['iv']))
