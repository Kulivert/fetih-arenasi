# pencere taraması: python3 -I tara.py PORT KÖK WxH ÖLÇEK liste.json [ad,ad]   -> g/AD_W.png
import os,sys,json;PN,KOK,BY,OL,LI=sys.argv[1:6];SEC=sys.argv[6].split(',') if len(sys.argv)>6 else None;os.environ['PN']=PN
import builtins
_ac=builtins.open
class _Y:
    def __init__(s,t):s.t=t
    def read(s,*a):return s.t
    def __enter__(s):return s
    def __exit__(s,*a):pass
def open(p,*a,**k):
    f=_ac(p,*a,**k)
    return _Y(f.read().replace('/home/user/fetih-arenasi',KOK).replace('new_context(','new_context(device_scale_factor=%s,'%OL)) if str(p).endswith(('gw.py','vt2.py','h.py')) else f
builtins.open=open
exec(open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read())
D='/tmp/claude-0/s/974029130000/scratchpad/pencere/'
SIL="()=>{document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.shq,.tst,.dlgw,.drg,#updb,.ovl,.srl,.tmo,.ntf,.rdx,.ojt,.olw,.wtb,.mup,.vbu,.jsel,.rkg').forEach(e=>e.remove())}"
W,H=map(int,BY.split('x'));L=json.load(_ac(LI))
try:
 with sync_playwright() as p:
    b,pg,errs=ac(p,W,H,own=['fr_anka','av_anka','un_anka','kt_deniz'],eq={'un':'un_anka'},look={'a':15,'p':None,'f':'fr_anka'},extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_shopnews2','1');")
    pg.wait_for_timeout(600);pg.add_style_tag(content="#updb{display:none!important}")
    for ad,js,ms in L:
        if SEC and ad not in SEC:continue
        pg.evaluate(SIL)
        try:x=pg.evaluate(js)
        except Exception as e:x='HATA '+str(e)[:220]
        pg.wait_for_timeout(ms);pg.screenshot(path=f'{D}g/{ad}_{W}.png')
        if x is not None:print(ad,json.dumps(x,ensure_ascii=False)[:260])
    if errs:print('sayfa hataları',errs[:5])
    b.close()
finally: SRV.kill()
