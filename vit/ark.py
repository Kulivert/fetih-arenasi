G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt2.py',encoding='utf-8').read().split("if __name__")[0].replace('PORT=8781','PORT=8791'),'vt','exec'))
O='/tmp/claude-0/s/974029130000/scratchpad/vit/'
try:
  with sync_playwright() as p:
    for w,h in ((932,430),(667,375)):
      b,pg,errs=open_(p,ST,w,h)
      pg.evaluate("document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());window.__q=[];SBX().friendAdd=async n=>{__q.push(n);if(n=='#BJK1903'||n=='Hedef')return'sent';throw new Error('Bu kullanıcı adıyla oyuncu bulunamadı.')};OLH.addFriend()");pg.wait_for_timeout(1300)
      pg.screenshot(path=O+f'ark{w}.png')
      for q in ('BJK1903','#XXXXXXX','Yok','#BJK1903','Hedef'):
        pg.fill('#fn',q);pg.locator('#menu .mi.main').click();pg.wait_for_timeout(700);print(w,q,'→',pg.inner_text('#er'))
        if q=='BJK1903':pg.screenshot(path=O+f'arkh{w}.png')
      print(pg.evaluate('__q'),errs);b.close()
finally: SRV.kill()
