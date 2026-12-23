# Profil ekranı kayma ölçümü: ağ yanıtları 400-900 ms gecikmeli
G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt2.py',encoding='utf-8').read().split("if __name__")[0].replace('PORT=8781','PORT=8786'),'vt','exec'))
O='/tmp/claude-0/s/974029130000/scratchpad/vit/'
SMP="""()=>{window.__k=[];const top=e=>{let y=0;while(e&&e.id!='menu'){y+=e.offsetTop;e=e.offsetParent}return y},t0=performance.now();const f=()=>{const q=s=>document.querySelector(s),a=q('#pfe');if(a){const i=q('#ppid'),o=[top(a),a.offsetHeight,top(q('.pin')),q('.pin').offsetHeight,q('#pcs').textContent,q('#pem').offsetHeight,i.hidden||getComputedStyle(i).visibility=='hidden'?'':i.textContent,(q('#menu .pgd .bdg')||{}).textContent||''].join('|');const l=window.__k;if(!l.length||l[l.length-1][1]!=o)l.push([Math.round(performance.now()-t0),o])}if(performance.now()-t0<2600)requestAnimationFrame(f)};requestAnimationFrame(f)}"""
CL="document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());"
SLOW="""(()=>{const s=SBX();for(const [k,d] of [['myStats',700],['myPid',400],['badgeRewards',500]]){const o=s[k];if(o)s[k]=async(...a)=>{await new Promise(r=>setTimeout(r,d));return o.apply(s,a)}}})()"""
try:
  with sync_playwright() as p:
    for w,h in ((844,390),(568,320),(1024,768)):
      b,pg,errs=open_(p,ST,w,h);pg.evaluate(CL+SLOW)
      for ad in ('ilk açılış','Kariyer>geri','İstatistik>geri'):
        if ad=='ilk açılış':pg.evaluate("("+SMP+")();OLH.profile()")
        else:
          pg.locator('.pgd .mi').nth(0 if 'Kar' in ad else 2).click();pg.wait_for_timeout(1500);pg.evaluate("("+SMP+")()")
          pg.locator('.bkb').first.click()
        if w==844:pg.wait_for_timeout(150);pg.screenshot(path=O+'kay-'+ad[:3]+'.png')
        pg.wait_for_timeout(2700);print(w,ad);[print('   ',x) for x in pg.evaluate('window.__k')]
      print('hata',errs);b.close()
finally: SRV.kill()
