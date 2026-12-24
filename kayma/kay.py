# ana menü kayması: python3 -I kay.py PORT KÖK [genişlikxyükseklik]
import os,sys,json;PN,KOK=sys.argv[1:3];BY=sys.argv[3] if len(sys.argv)>3 else '932x430';os.environ['PN']=PN
import subprocess;_P=subprocess.Popen
def _p(a,**k):
    if k.get('cwd')=='/home/user/fetih-arenasi': k['cwd']=KOK
    return _P(a,**k)
subprocess.Popen=_p
exec(open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read())
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.cfb,.shq,.tst,.dlgw,.drg,#updb').forEach(e=>e.remove())"
OLC="()=>{const m=document.getElementById('menu'),mb=m.querySelector('.mb'),o=m.querySelector('[data-k=\"new\"]');return{mm:m.classList.contains('mm'),top:m.scrollTop,left:m.scrollLeft,fazlaY:m.scrollHeight-m.clientHeight,fazlaX:m.scrollWidth-m.clientWidth,mbTop:mb?mb.scrollTop:null,mbFazla:mb?mb.scrollHeight-mb.clientHeight:null,html:document.documentElement.scrollTop,body:document.body.scrollTop,oynaAlt:o?Math.round(o.getBoundingClientRect().bottom):null}}"
W,H=map(int,BY.split('x'))
try:
 with sync_playwright() as p:
    b,pg,errs=ac(p,W,H,own=['fr_anka','av_anka'],eq={},look={'a':15,'p':None,'f':'fr_anka'},extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');")
    pg.evaluate(TEM);print('menü ilk  ',pg.evaluate(OLC))
    for ad,ac_js in (('mağaza kaydırılmadan',"()=>shopScreen('jk')"),('mağaza kaydırılıp',"()=>shopScreen('jk')")):
        pg.evaluate(ac_js);pg.wait_for_timeout(1500);pg.evaluate(TEM)
        if 'kaydırılıp' in ad:
            pg.mouse.move(W//2,H-60)
            for _ in range(6):pg.mouse.wheel(0,300);pg.wait_for_timeout(120)
        print('mağaza    ',pg.evaluate(OLC))
        pg.evaluate("()=>document.querySelector('#menu #bk').click()");pg.wait_for_timeout(1500);pg.evaluate(TEM)
        r=pg.evaluate(OLC);print(ad,'→ menü',r)
        pg.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/kayma/%s.png'%('son' if 'kaydırılıp' in ad else 'ilk'))
    if errs:print('HATA',errs[:3])
    b.close()
finally: SRV.kill()
