# her maçta hangi yeni SVG resimleri üretiliyor: python3 -u -I svgiz.py KÖK ŞABLON maç_sayısı
import sys,json,importlib.util
sp=importlib.util.spec_from_file_location('ortam','/tmp/claude-0/s/974029130000/scratchpad/ortam/ortam.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
from playwright.sync_api import sync_playwright
K,TPL,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);O=m.Ortam(K,TPL)
IZ="""(()=>{const G=window.__svg=new Map();let mac=0;window.__yeni=()=>{mac++};
 const bak=(s,nerede)=>{if(typeof s!=='string'||s.indexOf('data:image/svg')<0)return;for(const q of s.matchAll(/data:image\\/svg[^"')]*/g)){const u=q[0];let h=0;for(let i=0;i<u.length;i+=1)h=(h*31+u.charCodeAt(i))|0;const k=u.length+'_'+h;const e=G.get(k)||{n:0,ilk:mac,boy:u.length,yer:nerede,bas:decodeURIComponent(u.slice(0,400).replace(/%[0-9A-F]?$/i,'')).slice(0,170)};e.n++;G.set(k,e)}};
 const d=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');Object.defineProperty(Element.prototype,'innerHTML',{get:d.get,set(v){bak(String(v),'innerHTML '+(this.id||this.className&&this.className.baseVal||this.className||this.tagName));d.set.call(this,v)}});
 const sa=Element.prototype.setAttribute;Element.prototype.setAttribute=function(a,v){bak(String(v),'attr '+a+' '+(this.id||this.tagName));sa.call(this,a,v)};
 const sp=CSSStyleDeclaration.prototype.setProperty;CSSStyleDeclaration.prototype.setProperty=function(a,v,...r){bak(String(v),'style '+a);return sp.call(this,a,v,...r)};
 const is=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{get:is.get,set(v){bak(String(v),'img.src');is.set.call(this,v)}});
 const ih=Element.prototype.insertAdjacentHTML;Element.prototype.insertAdjacentHTML=function(p,v){bak(String(v),'insertAdj '+(this.id||this.tagName));ih.call(this,p,v)};
 const oh=Object.getOwnPropertyDescriptor(Element.prototype,'outerHTML');Object.defineProperty(Element.prototype,'outerHTML',{get:oh.get,set(v){bak(String(v),'outerHTML');oh.set.call(this,v)}})})();"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':932,'height':430},has_touch=True);g=O.sayfa(c,m.UID(31),init=IZ,bekle=5000)
    for i in range(N):
        g.evaluate("()=>{__yeni();document.querySelectorAll('.ovl,.coach,#tut,.updo').forEach(e=>e.remove());M4REQ=%s;document.getElementById('menu').style.display='none';start();setTimeout(()=>{const r=document.getElementById('jrnd');r&&r.click();setTimeout(()=>{const g=document.getElementById('jgo');g&&g.click()},300)},700)}"%('true' if i%2 else 'false'));g.wait_for_timeout(5000);g.evaluate("()=>showMenu()");g.wait_for_timeout(1000)
    L=g.evaluate("()=>[...__svg.values()].sort((a,b)=>a.ilk-b.ilk)")
    from collections import Counter
    print('maç başına ilk kez görülen SVG resmi:',sorted(Counter(x['ilk'] for x in L).items()))
    for x in L:
        if x['ilk']>=2:print(x['ilk'],x['n'],x['boy'],x['yer'][:40],'|',x['bas'][:150].replace('\n',' '))
    b.close()
O.kapat()
