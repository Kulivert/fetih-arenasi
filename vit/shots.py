import sys
sys.argv=['x']+sys.argv[1:]
G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt.py',encoding='utf-8').read().split("if __name__")[0],'vt','exec'))
O='/tmp/claude-0/s/974029130000/scratchpad/vit/'
jobs=[a.split(':') for a in sys.argv[1:]] or [['ST','844x390']]
try:
  with sync_playwright() as p:
    for d,sz in jobs:
      w,h=map(int,sz.split('x'));b,pg,errs=open_(p,globals()[d],w,h)
      pg.evaluate("document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());OLH.vitrin()");pg.wait_for_timeout(1900)
      for t in('lig','roz','sez'):
        pg.evaluate("t=>document.querySelector('.vxt [data-t='+t+']').click()",t);pg.wait_for_timeout(700)
        pg.screenshot(path=O+f'{d}-{sz}-{t}.png')
        ov=pg.evaluate("""()=>{const r=[];document.querySelectorAll('.vx *').forEach(e=>{if(e.closest('svg')||!e.childNodes.length)return;const s=getComputedStyle(e);if([...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())&&e.scrollWidth>e.clientWidth+1&&s.display!='inline')r.push(e.className+'|'+e.textContent.slice(0,30)+'|'+e.scrollWidth+'>'+e.clientWidth)});const X=document.querySelector('.vxb');for(const k of ['.vli','.vlr','.vst','.vdt','.vsn']){const e=X.querySelector(k);if(e&&e.scrollHeight>e.clientHeight+2)r.push(k+' dikey '+e.scrollHeight+'>'+e.clientHeight)}return r}""")
        print(d,sz,t,ov,errs)
      b.close()
finally: SRV.kill()
