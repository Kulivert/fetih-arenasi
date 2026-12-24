# mağaza ve envanterde zafer müziği plakları: python3 -I gor.py W H PORT KÖK ad
import os,sys;W,H,PN,K,AD=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5];os.environ['PN']=PN
import builtins
_ac=builtins.open
class _Y:   # test yardımcılarını okurken depo yolunu verilen kökle değiştirir
    def __init__(s,t):s.t=t
    def read(s,*a):return s.t
    def __enter__(s):return s
    def __exit__(s,*a):pass
def open(p,*a,**k):
    f=_ac(p,*a,**k)
    return _Y(f.read().replace('/home/user/fetih-arenasi',K)) if str(p).endswith(('gw.py','vt2.py','h.py')) else f
builtins.open=open
kod=open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read()
exec(kod)
O='/tmp/claude-0/s/974029130000/scratchpad/madalya/g/';os.makedirs(O,exist_ok=True)
try:
    with sync_playwright() as p:
        b,pg,errs=ac(p,W,H,gold=1800,own=['fr_altin','mu_epik','mu_anka','av_kurt','jk7','un_bilge'],eq={'un':'un_bilge','mu':'mu_epik'},deals=[['mu_canlar',30,175],['fx_kilic',25,450],['un_serdar',20,920]],extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');")
        pg.wait_for_timeout(700);pg.evaluate("()=>{document.querySelectorAll('.cfm,.ovl,#gacv').forEach(e=>e.remove());shopScreen('mu')}");pg.wait_for_timeout(1500);print(pg.evaluate("()=>[...document.querySelectorAll('.stb')].map(e=>e.dataset.t)"))
        pg.evaluate("()=>{const e=document.querySelector('.stb[data-t=mu]');e&&e.click()}");pg.wait_for_timeout(900);pg.screenshot(path=O+AD+f'_mu_{W}.png')
        pg.evaluate("()=>{const m=document.querySelector('#menu .mb'),L=[m,...m.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+8&&/auto|scroll/.test(getComputedStyle(e).overflowY));L.forEach(e=>e.scrollTop=9999)}");pg.wait_for_timeout(500);pg.screenshot(path=O+AD+f'_mu2_{W}.png')
        print(pg.evaluate("()=>[...document.querySelectorAll('.plk img')].map(e=>[e.dataset.m,e.complete&&e.naturalWidth])"))
        pg.evaluate("()=>{const e=document.querySelector('.stb[data-t=set]')||document.querySelector('.stb');e.click()}");pg.wait_for_timeout(900);pg.screenshot(path=O+AD+f'_set_{W}.png');print(errs[:4]);b.close()
finally:SRV.kill()
