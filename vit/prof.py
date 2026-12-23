G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt2.py',encoding='utf-8').read().split("if __name__")[0].replace('PORT=8781','PORT=8783'),'vt','exec'))
O='/tmp/claude-0/s/974029130000/scratchpad/vit/'
FPS="""()=>new Promise(r=>{let n=0,t0=performance.now(),l=t0,mx=0;const f=t=>{n++;mx=Math.max(mx,t-l);l=t;t-t0<3000?requestAnimationFrame(f):r([Math.round(n/3),Math.round(mx)])};requestAnimationFrame(f)})"""
try:
  with sync_playwright() as p:
    b,pg,errs=open_(p,ST,844,390)
    pg.evaluate("document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());OLH.profile()");pg.wait_for_timeout(1700);pg.screenshot(path=O+'d-profil.png')
    pg.locator('.pgd .mi').first.click();pg.wait_for_timeout(1800)
    cd=pg.context.new_cdp_session(pg);cd.send('Emulation.setCPUThrottlingRate',{'rate':4});print('4x yavaş işlemci, Lig [kare/sn, en uzun ms]:',pg.evaluate(FPS))
    pg.locator('.bkb').click();pg.wait_for_timeout(1500);print('geri -> profil',pg.locator('.pcard').count(),errs);b.close()
finally: SRV.kill()
