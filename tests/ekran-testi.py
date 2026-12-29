#!/usr/bin/env python3
"""Ekran uyumluluk testi: destek matrisindeki her boyutta ana ekranları açar,
taşan / kesilen / üst üste binen öğeleri arar, ekran görüntüsü kaydeder.
Kullanım: python3 -I tests/ekran-testi.py [çıktı_klasörü] [--hızlı] [--sahne=ad]
"""
import sys,os,json,re
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEK=next((a[8:] for a in sys.argv[1:] if a.startswith("--sahne=")),None)
OUT=next((a for a in sys.argv[1:] if not a.startswith("--")),"/tmp/matrix")
FAST="--hızlı" in sys.argv
CHROME=os.environ.get("CHROME","/usr/bin/google-chrome")
# (genişlik, yükseklik, ad) — dikey olanlar oyunda 90° döndürülüp yatay gösterilir
SIZES=[(568,320,"kucuk-telefon-yatay"),(640,360,"telefon-yatay"),(667,375,"iphone-8-yatay"),(740,360,"telefon-yatay-2"),
 (844,390,"iphone-14-yatay"),(915,412,"android-buyuk-yatay"),(932,430,"iphone-pro-max-yatay"),(1024,768,"tablet-yatay"),(1280,800,"tablet-buyuk-yatay"),
 (320,568,"kucuk-telefon-dikey"),(360,640,"telefon-dikey"),(375,667,"iphone-8-dikey"),(390,844,"iphone-14-dikey"),(412,915,"android-buyuk-dikey"),(768,1024,"tablet-dikey")]
if FAST:SIZES=[SIZES[0],SIZES[4],SIZES[7],SIZES[9],SIZES[12]]
BASLA="()=>{document.getElementById('menu').style.display='none';start();setTimeout(()=>{const a=document.querySelector('.arp button:not(.al)');a&&a.click();const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}"
SCENES=[
 ("menu","()=>{}"),
 # Güncelleme ve oturuma devam düğmeleri dahil menüdeki her düğme dokunmayı kendisi almalı (v6.28-6.38 hatası)
 ("menu-dugmeler","()=>{localStorage.setItem('fa_sess',JSON.stringify({c:'abcd',pw:'',t:Date.now()}));localStorage.setItem('fa_shopnews2','1');document.querySelectorAll('.ovl,.cfm').forEach(e=>e.remove());window.__tik=1;UPV='9.99';showMenu()}"),
 ("ayarlar","()=>showSettings()"),
 ("joker-katalog","()=>jkCat()"),
 ("istatistik","()=>{localStorage.setItem('fa_gst',JSON.stringify({b:{g:1204,w:903,ok:15570,q:20530,rg:4140,dw:3150,best:16900},o:{g:18,w:13,ok:239,q:351,rg:44,dw:86,best:7500},c:{}}));OLH.stats()}"),
 # Alt sayfa aşağı kaydırılıp başka sayfaya geçilince yeni sayfa en üstten, ana menü de kaymadan açılmalı (v6.36 hatası)
 ("menu-donus","()=>{const m=document.getElementById('menu'),alt=()=>{m.scrollTop=9999;m.scrollLeft=9999;return m.scrollTop};jkCat();alt();showSettings();window.__ky=[m.scrollTop,m.scrollLeft];alt();showMenu();window.__ky.push(m.scrollTop,m.scrollLeft);alt()}"),
 # Önceki sayfanın düzen sınıfı sonraki sayfaya kalmamalı (v6.40 hatası: Arkadaşlar'dan sonra 16 sayfa geniş açılıyordu)
 ("sayfa-izi","()=>{const m=document.getElementById('menu'),iz=window.__iz=[],bak=(ad,f,w)=>{m.className='wd rm frw ayr';f();const c=m.className.split(' ').filter(x=>x&&x!='noan').sort().join(' ');if(c!==w)iz.push(ad+': '+c)};bak('jokerler',()=>jkCat(),'wd');bak('ayarlar',()=>showSettings(),'ayr');bak('menü',()=>showMenu(),'mm');bak('istatistik',()=>OLH.stats(),'wd')}"),
 ("joker-sec","()=>jsOpen({})"),
 ("harita",BASLA),
 ("soru-sikli",BASLA[:-1]+";setTimeout(()=>askMC('Soru: <span class=\"qq\">Türkiye’nin başkenti neresidir?</span>',['Türkiye’nin başkenti neresidir?','Ankara','İstanbul','İzmir','Bursa'],()=>{},null,()=>{},false,{av:[1,1,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0],def:false,send:()=>{}}),5400)}"),
 ("soru-tahmin",BASLA[:-1]+";setTimeout(()=>askNum('Soru: <span class=\"qq\">Kızılay kaç yılında kuruldu?</span>',()=>{},{av:[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],a:1868,send:()=>{}}),5400)}"),
]
if TEK:SCENES=[x for x in SCENES if x[0]==TEK]
CHECK=r"""()=>{
 const vw=innerWidth,vh=innerHeight,res=[];
 const vis=e=>{const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||+s.opacity===0)return false;const r=e.getBoundingClientRect();return r.width>1&&r.height>1};
 const nm=e=>(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')||e.tagName.toLowerCase();
 const tx=e=>(e.innerText||e.textContent||'').trim().replace(/\s+/g,' ').slice(0,40);
 const inScroll=e=>{for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const o=getComputedStyle(p);if(/(auto|scroll)/.test(o.overflowY)&&p.scrollHeight>p.clientHeight)return true}return false};
 const clip=e=>{let r=e.getBoundingClientRect(),L=r.left,T=r.top,R=r.right,B=r.bottom;for(let p=e.parentElement;p&&p!==document.documentElement;p=p.parentElement){const o=getComputedStyle(p);if(o.overflowX!=='visible'||o.overflowY!=='visible'){const q=p.getBoundingClientRect();if(o.overflowX!=='visible'){L=Math.max(L,q.left);R=Math.min(R,q.right)}if(o.overflowY!=='visible'){T=Math.max(T,q.top);B=Math.min(B,q.bottom)}}}return {left:L,top:T,right:R,bottom:B,width:R-L,height:B-T}};
 const top=e=>{const r=clip(e);const l=Math.max(0,r.left),t=Math.max(0,r.top),rr=Math.min(vw,r.right),bb=Math.min(vh,r.bottom);if(rr-l<1||bb-t<1)return 'disarida';const x=Math.min(vw-1,(l+rr)/2),y=Math.min(vh-1,(t+bb)/2);const h=document.elementFromPoint(x,y);return h&&(e===h||e.contains(h)||h.contains(e))};
 const mn=document.getElementById('menu');
 const rot=document.getElementById('rot'); /* dikeyde menünün üstünü "Telefonu yatay çevir" uyarısı bilerek örter */
 if(window.__tik&&!(rot&&vis(rot))){for(const e of mn.querySelectorAll('button')){if(!e.offsetParent||e.disabled)continue;const r=e.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(!h||!e.contains(h))res.push(['tiklanmiyor',nm(e),tx(e),''])}if(!document.getElementById('updb')||!mn.querySelector('[data-k="res"]'))res.push(['dugme-yok','#menu','',''])}
 if(window.__iz&&window.__iz.length)res.push(['onceki-sayfanin-duzeni-kaldi','#menu',window.__iz.join(' / '),'']);
 if(window.__ky&&window.__ky.some(Boolean))res.push(['sayfa-kayik-acildi','#menu',window.__ky.join(','),'']);
 if(mn.classList.contains('mm')&&(mn.scrollTop||mn.scrollLeft))res.push(['menu-kaymis','#menu.mm',mn.scrollTop+','+mn.scrollLeft,'']);
 for(const e of [document.documentElement,document.body])if(e.scrollTop||e.scrollLeft)res.push(['sayfa-kaymis',e.tagName,e.scrollTop+','+e.scrollLeft,'']);
 /* soru açıkken üst satır ve sıra şeridi gizli olmalı, yoksa sorunun başlığına ve şıklarına karışır */
 if(document.body.classList.contains('ing')&&document.querySelector('#q.qth')&&vis(document.getElementById('q')))for(const i of ['top','ord'])if(getComputedStyle(document.getElementById(i)).opacity!=='0')res.push(['soru-ustunde-gorunuyor','#'+i,'','']);
 const all=[...document.querySelectorAll('body *')].filter(e=>!e.closest('svg')&&vis(e)&&top(e));
 const bt=all.filter(e=>e.matches('button,.mi,.btn,input,a,.jtab,.jcd'));
 for(const e of bt){const r=e.getBoundingClientRect();
   if(!inScroll(e)&&(r.right>vw+2||r.bottom>vh+2||r.left<-2||r.top<-2))res.push(['ekran-disi',nm(e),tx(e),Math.round(r.left)+','+Math.round(r.top)+','+Math.round(r.right)+','+Math.round(r.bottom)]);
   if(Math.min(r.width,r.height)<22)if(!e.matches('input')&&tx(e).length>0&&!e.closest('.jss,.jsl'))res.push(['cok-kucuk-dokunma',nm(e),tx(e),Math.round(r.width)+'x'+Math.round(r.height)])}
 for(const e of all){if(!e.childNodes.length)continue;const hasText=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!hasText)continue;
   const s=getComputedStyle(e);
   const tr=document.createRange();tr.selectNodeContents(e);const rr=tr.getBoundingClientRect(),er=e.getBoundingClientRect();const sigar=rr.right<=er.right+1&&rr.left>=er.left-1;
   if(!sigar&&/hidden|clip/.test(s.overflowX)&&e.scrollWidth>e.clientWidth+2&&!/ellipsis/.test(s.textOverflow))res.push(['yazi-kesik-yatay',nm(e),tx(e),e.scrollWidth+'>'+e.clientWidth]);
   if(/hidden|clip/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+2)res.push(['yazi-kesik-dikey',nm(e),tx(e),e.scrollHeight+'>'+e.clientHeight])}
 for(let i=0;i<bt.length;i++)for(let j=i+1;j<bt.length;j++){const a=bt[i],b=bt[j];if(a.contains(b)||b.contains(a))continue;const A=clip(a),B=clip(b);
   const w=Math.min(A.right,B.right)-Math.max(A.left,B.left),h=Math.min(A.bottom,B.bottom)-Math.max(A.top,B.top);
   if(A.width>0&&B.height>0&&w>6&&h>6){const ar=Math.min(A.width*A.height,B.width*B.height);if(w*h>0.25*ar)res.push(['ust-uste',nm(a)+' / '+nm(b),tx(a)+' | '+tx(b),Math.round(w)+'x'+Math.round(h)])}}
 return res}"""
os.makedirs(OUT,exist_ok=True)
rep={}
# #menu'ye eklenen her düzen sınıfını mnUst temizlemeli; yeni sınıf eklenip oraya yazılmazsa burada yakalanır
KOD={f:open(ROOT+"/js/"+f,encoding="utf-8").read() for f in("oyun.js","cevrimici.js")}
SIL=set(re.findall(r'"(\w+)"',"".join(re.findall(r'function mnUst\(.*?classList\.remove\(([^)]*)\)',KOD["oyun.js"]))))
EKLE={c for m in re.finditer(r'b\.parentNode\.classList\.add\(([^)]*)\)',KOD["cevrimici.js"]) for c in re.findall(r'"(\w+)"',m.group(1))}
if EKLE-SIL or not EKLE:rep["sayfa-sinifi|kaynak"]=[["mnUst-temizlemiyor","#menu",",".join(sorted(EKLE-SIL)) or "sınıf bulunamadı",""]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME,args=["--no-sandbox"])
    for w,h,ad in SIZES:
        for sc,fn in SCENES:
            pg=b.new_page(viewport={"width":w,"height":h},device_scale_factor=1,has_touch=True,is_mobile=w<800);errs=[]
            pg.on("pageerror",lambda e:'accounts.google.com' in (e.stack or '') or errs.append(str(e)[:200]))
            pg.add_init_script("localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_jl',JSON.stringify({mc:[8,0,1],num:[4,5],map:[7]}))")
            try:
                pg.goto("file://"+ROOT+"/index.html");pg.wait_for_timeout(1200)
                pg.evaluate("()=>{document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove())}")
                pg.evaluate(fn);pg.wait_for_timeout(7200 if sc.startswith('soru') else 4500 if sc=='harita' else 1300)
                r=pg.evaluate(CHECK)
            except Exception as e:
                r=[['hata','-',str(e)[:120],'']]
            for e in errs:r.append(['js-hatasi','-',e,''])
            rep[f"{sc}|{w}x{h} {ad}"]=r
            pg.screenshot(path=f"{OUT}/{sc}_{w}x{h}.png");pg.close()
    b.close()
tot=0
for k,v in rep.items():
    if v:
        print("##",k)
        for t in v[:12]:print("  ",*t,sep=" | ")
        tot+=len(v)
print("\nTOPLAM SORUN:",tot,"| senaryo:",len(rep))
json.dump(rep,open(OUT+"/rapor.json","w"),ensure_ascii=False,indent=1)
sys.exit(1 if tot else 0)
