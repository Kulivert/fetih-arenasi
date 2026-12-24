# yavaş telefon benzetimi: işlemci N kat yavaşlatılır, ekran akıcılığı ölçülür.  python3 -I hiz.py PORT KÖK KAT
import os,sys;PN,KOK,KT=sys.argv[1:4];os.environ['PN']=PN
import builtins
_ac=builtins.open
class _Y:
    def __init__(s,t):s.t=t
    def read(s,*a):return s.t
    def __enter__(s):return s
    def __exit__(s,*a):pass
def open(p,*a,**k):
    f=_ac(p,*a,**k)
    return _Y(f.read().replace('/home/user/fetih-arenasi',KOK).replace('new_context(','new_context(device_scale_factor=2,')) if str(p).endswith(('gw.py','vt2.py','h.py')) else f
builtins.open=open
exec(open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read())
OLC="t=>new Promise(r=>{const a=[];let s=performance.now(),e=s+t;const f=n=>{a.push(n-s);s=n;n<e?requestAnimationFrame(f):r({fps:Math.round(a.length/(t/1000)),uzun:Math.round(Math.max(...a.slice(1))),takilma:a.filter(x=>x>50).length})};requestAnimationFrame(f)})"
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.cfb,.shq,.tst,.dlgw,.drg,#updb').forEach(e=>e.remove())"
try:
 with sync_playwright() as p:
    b,pg,errs=ac(p,932,430,own=['fr_anka','av_anka'],look={'a':15,'p':None,'f':'fr_anka'},extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');")
    pg.wait_for_timeout(1500);pg.evaluate(TEM);cd=pg.context.new_cdp_session(pg);cd.send('Emulation.setCPUThrottlingRate',{'rate':float(KT)})
    def ol(ad,ms=3000):print('%-26s'%ad,pg.evaluate(OLC,ms),pg.evaluate("()=>document.body.className"))
    pg.evaluate("()=>showMenu()");pg.wait_for_timeout(1500);pg.evaluate(TEM);ol('ana menü')
    pg.evaluate("()=>showSettings()");pg.wait_for_timeout(800);ol('ayarlar',2000)
    pg.evaluate("()=>showMenu()");pg.wait_for_timeout(600);pg.evaluate("()=>{M4REQ=false;offGo()}");ol('maça geçiş',2500)
    pg.evaluate("()=>{try{jsForce()}catch(e){}}");pg.wait_for_timeout(1500);pg.evaluate("()=>{const e=document.querySelector('.rkg');e&&e.click()}");ol('bulutlar açılır',2500)
    pg.wait_for_timeout(1500);pg.evaluate(_ac('/tmp/claude-0/s/974029130000/scratchpad/uygula/sahne3.js').read());pg.wait_for_timeout(800);ol('maç, harita')
    b.close()
finally:
    try:SRV.kill()
    except Exception:pass
