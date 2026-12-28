# sahneye kar bulutu tavanı: üstte kapalı, ufukta açık şerit. python3 bulut.py VAKİT  (z/ham_* -> z/bul_*)
import sys,numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as G,map_coordinates
ad=sys.argv[1];D=np.load('z/ham_%s.npz'%ad);im=D['im'].astype(np.float32);ka=D['ka'].astype(np.float32);UF=float(D['UF']);H,W=ka.shape;F=lambda *v:np.array(v,np.float32)
#        koyu göbek, gölgeli alt, ışık alan yüz, kenar parıltısı, ışığın yeri x,y, güç, örtü
V=dict(safak=((30,32,72),(66,58,112),(206,112,128),(255,176,150),.80,UF,.85,.02),
 dogus=((92,98,142),(140,138,176),(250,178,140),(255,232,184),.80,UF-.03,1.,.0),
 gunduz=((128,144,170),(164,178,202),(232,238,246),(255,252,242),.24,UF-.10,.75,-.05),
 batim=((62,52,100),(116,78,124),(248,134,86),(255,214,140),.21,UF-.026,1.,.02),
 alaca=((20,22,54),(44,38,84),(178,82,104),(244,146,120),.21,UF,.80,.02),
 gece=((11,17,36),(24,34,62),(70,94,140),(176,200,236),.243,.182,.80,-.02))[ad]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);x=(xx+.5)/W;y=(yy+.5)/H
uf=(np.argmax(ka>.5,0)/H).astype(np.float32);uf=G(uf,30)[None];e=np.clip(uf-y,0,1)                 # ufkun üstündeki yükseklik
t=1/(e+.030);X=(x-.5)*t*120+900;Z=t*88                                                           # bulut tavanı: uzaklaştıkça sıklaşır
r=np.random.default_rng(23);N=2048
def okt(s):q=G(r.standard_normal((N,N)).astype(np.float32),s,mode='wrap');return q/q.std()
O=[(okt(s),s,w) for s,w in((110,.50),(52,.42),(24,.30),(11,.20),(5,.13),(2.4,.08))]
def yog(dx=0,dz=0):
    o=np.zeros((H,W),np.float32)
    for q,s,w in O:
        so=np.clip(1.6-(t*t*88/H)/s*1.1,0,1)                                                     # uzakta küçük ayrıntı silinir
        o+=w*so*map_coordinates(q,[(Z+dz)%N,(X+dx)%N],order=1,mode='wrap')
    return o/.75
d=yog();ac=np.clip((e-.052)/.052,0,1)                                                              # ufuk şeridi açık kalır
ka2=np.clip((e-.026)/.04,0,1);or_=1.06+V[7]-1.62*(1-ac)+.10*np.clip((e-.17)/.1,0,1)
if ad in('gece','gunduz'):or_=or_-1.9*np.exp(-((x-V[4])/.050)**2-((y-V[5])/.050)**2)*(1. if ad=='gece' else .62)    # ay ve güneş için aralık
q=d+or_*1.6;a=np.clip(q/.75,0,1)*ka2;a=a*a*(3-2*a);kal=np.clip((q-.2)/1.9,0,1)                      # örtü ve kalınlık
gx,gy=V[4],V[5];vx,vy=gx-x,(gy-y)*2;u=np.sqrt(vx*vx+vy*vy)+1e-3
s=yog(24*np.sign(vx)*np.minimum(np.abs(vx)*4,1),26*np.where(gy>y,1,-.6));yz=np.clip((d-s)*.75+.42,0,1)   # ışığa dönük yüz
yak=np.exp(-(u/.42)**1.3);alt=np.exp(-np.maximum(e-.055,0)/.080)                                    # ışığa yakınlık, bulut tavanının açık kenarı
isk=np.clip(V[6]*(yz*(.30+.55*yak+.45*alt)+.30*yak*alt),0,1);ken=np.clip(1-kal*2.1,0,1)*(.25+.75*yak)*V[6]
c=F(*V[0])*kal[...,None]+F(*V[1])*(1-kal[...,None]);c=c+(F(*V[2])-c)*np.clip(isk*(1.15-.45*kal),0,1)[...,None];c=c+(F(*V[3])-c)*(ken*np.clip(isk*1.5,0,1)*.85)[...,None]
# uzaktaki kar perdeleri: buluttan ufka inen yumuşak, eğik gri örtü
pr=np.zeros((H,W),np.float32)
for x0,g,k in((.50,.075,.55),(.665,.045,.40),(.965 if gx<.5 else .06,.07,.60),(.385,.030,.28)):pr+=k*np.exp(-((x+(y-.2)*.22-x0)/g)**2)
st=G(r.standard_normal((H,W)).astype(np.float32),(70,11));st/=st.std();pr=np.clip(pr*(1+.13*st),0,.62)*np.clip((e+.012)/.02,0,1)*np.clip(1-(e-.10)/.09,0,1);pk=(F(*V[1])*.72+F(*V[2])*.28)
gk=(1-ka)[...,None];o=im;o=o+(pk-o)*(pr*.80)[...,None]*gk;o=o+(c-o)*(a*.97)[...,None]*gk
# ışığın çevresinde hafif parıltı ve bulutun yere düşen yumuşak gölgesi
gl=np.exp(-((x-gx)/.10)**2-((y-gy)/.07)**2);o=o+(F(*V[3])*gl[...,None]*(.10 if ad=='gunduz' else .22 if ad not in('safak','alaca') else .08))*gk
b=G(r.standard_normal((H,W)).astype(np.float32),(26,85));b/=b.std();gs=np.clip(b*.5+.35,0,1)*np.clip((y-UF)/.1,0,1);o=o*(1-(gs*(.17 if ad in('gunduz','dogus','batim') else .08))[...,None]*(ka[...,None]))
np.savez('z/bul_%s.npz'%ad,im=o.clip(0,255).astype(np.float16),dd=D['dd'],ka=D['ka'],UF=UF,i=D['i'])
