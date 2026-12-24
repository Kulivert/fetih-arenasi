# giriş yapılmış hesapla görüntü: python3 -I gor2.py PORT KÖK ad js boy1,boy2 [ölçek]
import os,sys;PN,KOK,AD,JS,BY=sys.argv[1:6];SC=float(sys.argv[6]) if len(sys.argv)>6 else 1;os.environ['PN']=PN
import subprocess;_P=subprocess.Popen
def _p(a,**k):
    if k.get('cwd')=='/home/user/fetih-arenasi': k['cwd']=KOK
    return _P(a,**k)
subprocess.Popen=_p
HS=open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read()
exec(HS)
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.cfb,.shq,.tst,.dlgw,.drg,#updb').forEach(e=>e.remove())"
ADM=[x for x in JS.split('@@')]
try:
 with sync_playwright() as p:
  for r in BY.split(','):
    W,H=map(int,r.split('x'));b,pg,errs=ac(p,W,H,own=['fr_anka','av_anka','un_anka','kt_deniz'],eq={'un':'un_anka'},look={'a':15,'p':None,'f':'fr_anka'},extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_egt','1');")
    if SC!=1:
        cdp=pg.context.new_cdp_session(pg);cdp.send('Emulation.setDeviceMetricsOverride',dict(width=W,height=H,deviceScaleFactor=SC,mobile=False))
    pg.evaluate(TEM)
    for i,j in enumerate(ADM):
        x=pg.evaluate(j) if j!='-' else None;pg.wait_for_timeout(1700);pg.evaluate(TEM);pg.wait_for_timeout(250)
        pg.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/menu3/g/'+f'{AD}{i if len(ADM)>1 else ""}_{W}.png')
        if x is not None:print(r,i,json.dumps(x,ensure_ascii=False)[:1200])
    if errs:print('HATA',errs[:3])
    b.close()
finally: SRV.kill()
