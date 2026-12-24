# onay görüntüleri (2 kat): python3 -I cek.py PORT KÖK ad WxH[,WxH] adım1 adım2 ...  (adım: "js:..." ya da "tik:CSS|metin"; başında "-" varsa görüntü alınmaz)
import os,sys;PN,KOK,AD,BY=sys.argv[1:5];ST_=sys.argv[5:];os.environ['PN']=PN
import builtins
_ac=builtins.open
class _Y:   # test yardımcılarını okurken depo yolunu verilen kökle değiştirir, görüntü 2 kat çözünürlükte alınır
    def __init__(s,t):s.t=t
    def read(s,*a):return s.t
    def __enter__(s):return s
    def __exit__(s,*a):pass
def open(p,*a,**k):
    f=_ac(p,*a,**k)
    return _Y(f.read().replace('/home/user/fetih-arenasi',KOK).replace('new_context(','new_context(device_scale_factor=2,')) if str(p).endswith(('gw.py','vt2.py','h.py')) else f
builtins.open=open
exec(open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read())
TEM="()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.cfb,.shq,.tst,.dlgw,.drg,#updb').forEach(e=>e.remove())"
# dolu arkadaş listesi, sıralama ve istatistik
DOLU="""()=>{const S=window.FA_SRV&&FA_SRV.__supa;if(!S)return 'supa yok';const n=Date.now(),L=[['f1','Zeynep','friend',5e3],['f2','Kaptan_Mert','friend',9e3],['f3','ElifNur','in',0],['f4','BilgeKağan','friend',72e5],['f5','Tarihci34','friend',4e8],['f6','GeceKuşu','out',0],['f7','Deniz','friend',9e7]];
 S.friends=async()=>L.map(x=>({id:x[0],nick:x[1],rel:x[2],last:x[3]?Date.now()-x[3]:0,srv:Date.now()}));
 S.friendBoard=async()=>({rows:L.filter(x=>x[2]=='friend').map((x,i)=>({id:x[0],nick:x[1],cups:[2140,1660,980,410][i]||300,tier:['elmas','altin','gumus','bronz'][i]||'acemi',rank:i+1}))});
 S.looksGet=async ids=>ids.map((id,i)=>({id,avatar:(i*7+3)%20,photo:null,frame:['fr_anka','fr_deniz','fr_altin','','fr_gece'][i%5]||null}));
 S.levelsGet=async ids=>ids.map((id,i)=>({id,level:[23,14,7,3,31,9,12][i%7]}));return 'tamam'}"""
try:
 with sync_playwright() as p:
  for r in BY.split(','):
    W,H=map(int,r.split('x'));b,pg,errs=ac(p,W,H,own=['fr_anka','av_anka','un_anka','kt_deniz'],eq={'un':'un_anka'},look={'a':15,'p':None,'f':'fr_anka'},extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');")
    pg.evaluate(TEM);print(pg.evaluate(DOLU));n=0
    for j in ST_:
        if j.startswith("dosya:"):j="-js:"+open(j[6:],encoding="utf-8").read()
        TK=not j.startswith('+');j=j.lstrip('+')   # '+' ile başlayan adımda açık pencereler kapatılmaz
        g=not j.startswith('-');j=j.lstrip('-')
        try:
            if j.startswith('js:'):x=pg.evaluate(j[3:])
            else:
                c,_,t=j[4:].partition('|');x=pg.evaluate("([c,t])=>{const e=[...document.querySelectorAll(c)].filter(e=>e.offsetParent!==null&&(!t||e.textContent.includes(t)))[0];if(!e)return 'BULUNAMADI '+c+' '+t;e.click()}",[c,t])
        except Exception as e:x=str(e)[:200]
        pg.wait_for_timeout(1500 if g else 700);TK and pg.evaluate(TEM)
        if x is not None:print(r,j[:60],json.dumps(x,ensure_ascii=False)[:400])
        if g:pg.wait_for_timeout(200);pg.screenshot(path=f'/tmp/claude-0/s/974029130000/scratchpad/uygula/g/{AD}{n}_{W}.png');n+=1
    if errs:print('HATA',errs[:4])
    b.close()
finally: SRV.kill()
