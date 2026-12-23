G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt2.py',encoding='utf-8').read().split("if __name__")[0].replace('PORT=8781','PORT=8789'),'vt','exec'))
O='/tmp/claude-0/s/974029130000/scratchpad/vit/'
GAP="()=>{const a=document.querySelector('#menu .mlogo').getBoundingClientRect(),t=document.querySelector('#menu .mtt').getBoundingClientRect(),m=document.querySelector('#menu');return[m.className,Math.round(t.top-a.bottom),m.scrollHeight-m.clientHeight]}"
try:
  with sync_playwright() as p:
    for w,h in ((932,430),(568,320),(1024,768)):
      b,pg,errs=open_(p,ST,w,h)
      pg.evaluate("document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());OLH.addFriend()");pg.wait_for_timeout(1500)
      print(w,h,pg.evaluate(GAP),errs);pg.screenshot(path=O+f'kale{w}.png');b.close()
finally: SRV.kill()
