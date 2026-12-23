# sayfa yapısı: python3 -I yapi.py PORT KÖK WxH adım... -> son adımdan sonra #menu ağacı (sınıf, kutu, zemin)
import os,sys;PN,KOK,BY=sys.argv[1:4];ST_=sys.argv[4:];os.environ['PN']=PN
import subprocess;_P=subprocess.Popen
def _p(a,**k):
    if k.get('cwd')=='/home/user/fetih-arenasi': k['cwd']=KOK
    return _P(a,**k)
subprocess.Popen=_p
exec(open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read())
src=open('/tmp/claude-0/s/974029130000/scratchpad/menu3/gez.py',encoding='utf-8').read();i=src.index('TEM=');j=src.index('try:\n with');exec(src[i:j])
AGAC="""()=>{const o=[];const g=(e,d)=>{if(d>7||o.length>140)return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(r.width<2||c.display=='none')return;const t=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.textContent.trim()).join(' ').slice(0,24);const bg=c.backgroundImage!='none'?c.backgroundImage.slice(0,60):c.backgroundColor;if(e.tagName!='svg')o.push(' '.repeat(d)+e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&e.className.baseVal===undefined?'.'+String(e.className).trim().replace(/ +/g,'.'):'')+' ['+[r.x,r.y,r.width,r.height].map(Math.round)+'] '+(bg!='rgba(0, 0, 0, 0)'?bg:'')+(t?' "'+t+'"':''));if(e.tagName!='svg')[...e.children].forEach(x=>g(x,d+1))};g(document.getElementById('menu'),0);return o.join('\\n')}"""
try:
 with sync_playwright() as p:
    W,H=map(int,BY.split('x'));b,pg,errs=ac(p,W,H,own=['fr_anka','av_anka','un_anka','kt_deniz'],eq={'un':'un_anka'},look={'a':15,'p':None,'f':'fr_anka'})
    pg.evaluate(TEM);pg.evaluate(DOLU)
    for j in ST_:
        if j.startswith('dosya:'):j="js:"+open(j[6:],encoding="utf-8").read()
        if j.startswith('js:'):pg.evaluate(j[3:])
        else:
            c,_,t=j[4:].partition('|');x=pg.evaluate("([c,t])=>{const e=[...document.querySelectorAll(c)].filter(e=>e.offsetParent!==null&&(!t||e.textContent.includes(t)))[0];if(!e)return 'BULUNAMADI '+c+' '+t;e.click()}",[c,t]);x and print(x)
        pg.wait_for_timeout(900);pg.evaluate(TEM)
    print(pg.evaluate(AGAC));b.close()
finally: SRV.kill()
