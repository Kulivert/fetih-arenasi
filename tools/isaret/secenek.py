# kullanıcının seçtiği işaretler (kilic2, kalkan4, bayrak2, cekic5) ve öbür seçenekler; yardımcılar model.py'den
import sys,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'model.py')).read();bas,son=src.split("AYAR={");exec(bas);son='f,EN,YK'+son.split('\nf,EN,YK',1)[1]
D=os.path.join(os.getcwd(),'r','');os.makedirs(D,exist_ok=True)
mal('gumus',(.90,.91,.94),.55,.30,0,coat=.5);mal('fildisi',(.78,.72,.60),0,.35,0,coat=.5);mal('tel',(.62,.62,.62),0,.45,.3,60,coat=.3)
if AD in('kilic2','kalkan4'):mal('celik',(.95,.96,1),.82 if AD=='kilic2' else .55,.24,.03,26,coat=.5)
def grup(fn,mat):
    e=set(bpy.data.objects);fn();bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in e]:o.matrix_world=mat@o.matrix_world
def dn(derece,x=0,z=0,y=0,k=1):return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(derece),4,'Y')@Matrix.Scale(k,4)
def yg(p,m,y0,y1,bev=.018):
    V=[(x,y0,z) for x,z in p]+[(x,y1,z) for x,z in p];k=len(p);F=[tuple(range(k)),tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)];o=orgu('k',V,F,m,0);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE';return o
def burc(x0,x1,z0,z1,d,h):
    w=(x1-x0)/(2*d-1);P=[(x0,z0)]
    for i in range(d):P+=[(x0+2*i*w,z1),(x0+(2*i+1)*w,z1)]+([(x0+(2*i+1)*w,z1-h),(x0+(2*i+2)*w,z1-h)] if i<d-1 else [])
    return P+[(x1,z0)]
def kale(k,ox,oz,y,m='altins',b='deri'):
    q=lambda P:[(ox+x*k,oz+z*k) for x,z in P]
    yg(q(burc(-.40,.40,-.36,.10,5,.085)),m,y,y-.10*k);yg(q(burc(-.47,-.23,-.38,.28,3,.08)),m,y,y-.13*k);yg(q(burc(.23,.47,-.38,.28,3,.08)),m,y,y-.13*k);yg(q(burc(-.165,.165,-.36,.46,3,.10)),m,y,y-.16*k)
    yg(q([(-.095,-.37)]+[(.095*C(a),-.17+.12*S(a)) for a in np.linspace(PI,0,14)]+[(.095,-.37)]),b,y-.1*k,y-.175*k,.003)
def yildiz(r,ox,oz,y0,y1,m='altins'):
    P=[]
    for i in range(16):a=PI*i/8+PI/8*0;R=r if i%2==0 else r*.765;P.append((ox+R*C(a),oz+R*S(a)))
    yg(P,m,y0,y1,.02)
# ---- düz kılıç (ucu yukarıda)
def duz():
    n=70;V=[];F=[];L=2.0
    for i in range(n+1):
        t=i/n;w=.265-.055*t
        if t>.78:w*=max(0,1-((t-.78)/.22)**1.25)
        w=max(w,.002);d=.052*(1-.4*t)*min(1,w/.05);V+=[Vector((x*w,y*d,.10+t*L)) for x,y in((-1,0),(-.42,-.95),(-.30,-.35),(0,-.25) if t<.62 else (0,-1),(.30,-.35),(.42,-.95),(1,0),(.42,.95),(0,1),(-.42,.95))]
    k=10
    for i in range(n):
        for j in range(k):F.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    F.append(tuple(range(k)));orgu('namlu',V,F,'celik',aci=14)
    boru([(x,0,.05+.17*abs(x/.5)**2.4) for x in np.linspace(-.5,.5,41)],[.082-.030*abs(x/.5)+.035*math.exp(-((abs(x)-.5)/.05)**2) for x in np.linspace(-.5,.5,41)],'altin')
    yg([(-.15,-.06),(-.17,.12),(0,.30),(.17,.12),(.15,-.06),(0,-.12)],'altin',.10,-.115,.03);torna([(0,.05),(.05,.045),(.085,.02),(.09,0)],'boya',ek='y',yer=(0,-.115,.07))
    torna([(0,-.70),(.078,-.69),(.10,-.50),(.092,-.35),(.10,-.14),(.09,-.04),(0,-.03)],'boya')
    boru([(.103*C(a),.103*S(a),-.10-.58*a/(2*PI*7)) for a in np.linspace(0,2*PI*7,220)],.014,'altin',8)
    torna([(0,-.12),(.13,-.10),(.17,0),(.13,.10),(0,.12)],'altin',ek='y',yer=(0,0,-.84),n=48);torna([(0,.045),(.06,.035),(.085,0)],'boya',ek='y',yer=(0,-.115,-.84))
def kilic2():grup(duz,dn(180,0,.62))
def kilic3():grup(duz,dn(-38,.50,-.62,-.12));grup(duz,dn(38,-.50,-.62,.14))
def balta():
    boru([(0,0,z) for z in np.linspace(-1.35,1.12,24)],[.070+.010*C(z*5) for z in np.linspace(-1.35,1.12,24)],'ahsap',28)
    for sg in(-1,1):
        nu,nv=34,40;V=[];F=[];G=[]
        for yz in(-1,1):
            for i in range(nu+1):
                u=i/nu
                for j in range(nv+1):
                    v=j/nv*2-1;h=.17+.44*u**1.9;x=.07+u*(.46+.13*(1-v*v));y=yz*(.085*(1-u)**.8+.003)*(1-.25*v*v)+(yz*.012 if .22<u<.66 and abs(v)<.62 else 0);V.append((sg*x,y,.72+v*h))
        w=nv+1;b=(nu+1)*w
        for q in(0,b):
            for i in range(nu):
                for j in range(nv):
                    F.append((q+i*w+j,q+i*w+j+1,q+(i+1)*w+j+1,q+(i+1)*w+j));u=(i+.5)/nu;v=abs((j+.5)/nv*2-1);G.append(1 if .27<u<.61 and v<.56 else 2 if .20<u<.68 and v<.66 else 0)
        for j in(0,nv):
            for i in range(nu):F.append((i*w+j,(i+1)*w+j,b+(i+1)*w+j,b+i*w+j));G.append(0)
        o=orgu('agiz',V,F,['celik','boya','altin'],aci=40);o.data.polygons.foreach_set('material_index',G)
    for z in(.48,.96):torna([(.06,-.06),(.115,-.055),(.13,0),(.115,.055),(.06,.06)],'altin',yer=(0,0,z))
    torna([(.075,-.2),(.11,-.17),(.11,.17),(.075,.2)],'altin',yer=(0,0,.72));kure((0,-.105,.72),.075,'yakut',(1,.5,1));torna([(.09,1.08),(.10,1.14),(.05,1.26),(0,1.42)],'altin')
    torna([(.075,-1.22),(.098,-1.2),(.098,-.62),(.075,-.6)],'boya');boru([(.10*C(a),.10*S(a),-1.18+.54*a/(2*PI*6)) for a in np.linspace(0,2*PI*6,180)],.013,'altin',8);kure((0,0,-1.38),.115,'altin')
def baltalar():grup(balta,dn(36,.30,-.0,.10));grup(balta,dn(-36,-.30,0,-.12))
# ---- kalkanlar
def kalkan2():
    PR=[(1.0,-.06),(1.02,.0),(1.0,.07),(.95,.095),(.90,.07)];torna(PR,'altin',ek='y')
    def hal(r0,r1,m,dal=1):
        P=[]
        for i in range(61):
            r=r1+(r0-r1)*i/60;P.append((r,.07+.30*(1-(r/.92)**2)+(.012*abs(S(PI*(r1-r)/.047)) if dal else 0)))
        torna(P,m,ek='y')
    hal(.62,.905,'boya');hal(.56,.62,'altin',0);hal(.33,.56,'boya');hal(.27,.33,'altin',0)
    torna([(.27,.33),(.25,.40),(.19,.46),(.10,.50),(.055,.56),(0,.66)],'altin',ek='y')
    for i in range(12):a=2*PI*i/12;r=.76;kure((r*C(a),-(.07+.30*(1-(r/.92)**2))-.01,r*S(a)),.052,'altin',(1,.7,1))
    for i in range(8):a=2*PI*(i+.5)/8;r=.445;kure((r*C(a),-(.07+.30*(1-(r/.92)**2))-.01,r*S(a)),.040,'yakut',(1,.7,1))
    for i in range(36):a=2*PI*i/36;kure((.955*C(a),-.095,.955*S(a)),.026,'altin')
def govde(ren,k=1):
    P=kpts(k);n=len(P);V=[];F=[]
    for sc,h in[(1,-.08),(1,0),(1.0,.06),(.95,.10),(.88,.10),(.85,.05)]:V+=[(x*sc,-h,z*sc) for x,z in P]
    for i in range(5):
        for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    orgu('cerceve',V,F,'altin',aci=50);R=list(np.linspace(.87,.02,26));V=[];F=[];G=[]
    for r in R:V+=[(x*r,-.05-.23*(1-(r/.87)**2.2),z*r) for x,z in P]
    for i in range(len(R)-1):
        for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j));c=(Vector(V[i*n+j])+Vector(V[(i+1)*n+(j+1)%n]))/2;G.append(ren(c.x,c.z))
    F.append(tuple(range((len(R)-1)*n,len(R)*n)));G.append(ren(0,0));o=orgu('yuz',V,F,['boya','celik']);o.data.polygons.foreach_set('material_index',G);return P,n
def kalkan3():
    def tuy(L,w,ac,x,z,y,m):
        n=22;V=[];F=[]
        for i in range(n+1):
            t=i/n;g=w*max(0,min(1,.35+t*2.2)*(1-max(0,(t-.62)/.38)**2.0));b=.13*L*t*t
            for q,h in((-1,0),(0,-.035),(1,0)):V.append((t*L,h+y,q*g+b))
        for i in range(n):
            for j in(0,1):F.append((i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j))
        a=math.radians(ac);V=[(vx*C(a)-vz*S(a)+x,vy,vx*S(a)+vz*C(a)+z) for vx,vy,vz in V]
        for sg in(1,-1):o=orgu('tuy',[(sg*a,b,c) for a,b,c in V],F,m,aci=80);q=o.modifiers.new('k','SOLIDIFY');q.thickness=.03
    for i in range(7):tuy(1.50-.13*i,.215,64-14*i,.30,.36-.085*i,.20-.012*i,'gumus')
    for i in range(6):tuy(1.02-.09*i,.175,58-15*i,.34,.30-.085*i,.06-.010*i,'altins')
    govde(lambda x,z:0,.92);yildiz(.43,0,.10,-.12,-.33);torna([(0,.06),(.09,.05),(.15,.02),(.16,0)],'boya',ek='y',yer=(0,-.325,.10))
def kalkan4():
    P,n=govde(lambda x,z:0 if x*(z-.12)<0 else 1);yy=lambda r:-.05-.23*(1-min(1,r/.87)**2.2)
    def serit(L,yat):
        V=[];F=[];w=.075
        for t in L:
            r=abs(t)/.80 if yat else abs(t-0)/(.93 if t>0 else 1.09);y=yy(r)-.035
            for q,h in((-w,.05),(-w*.8,0),(w*.8,0),(w,.05)):V.append((t,y+h,.12+q) if yat else (q,y+h,t))
        for i in range(len(L)-1):
            for j in range(3):F.append((i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j))
        orgu('serit',V,F,'altin',aci=30)
    serit(np.linspace(-.90,.80,50),0);serit(np.linspace(-.69,.69,40),1)
    torna([(.24,.0),(.235,.07),(.20,.09),(.19,.13),(.12,.19),(0,.22)],'altin',ek='y',yer=(0,-.27,.12))
    for x,z in((-.5,.12),(.5,.12),(0,.62),(0,-.35),(0,-.68)):kure((x,yy(math.hypot(x/.8,z/1.0))-.05,z),.045,'altin')
    d=[0];[d.append(d[-1]+math.dist(P[i],P[(i+1)%n])) for i in range(n)];T=d[-1]
    for i in range(22):q=T*(i+.5)/22;j=max(k for k in range(n) if d[k]<=q);kure((P[j][0]*.925,-.11,P[j][1]*.925),.030,'altin')
# ---- bayraklar
def direk(z0,z1,uc='alem'):
    boru([(0,0,z) for z in np.linspace(z0,z1,30)],[.055]*30,'ahsap',24);torna([(0,z0-.17),(.015,z0-.11),(.064,z0+.01),(.060,z0+.07)],'celik')
    for z in(z0+.3,z1-.11):torna([(.05,-.05),(.078,-.045),(.088,0),(.078,.045),(.05,.05)],'altin',yer=(0,0,z))
    if uc=='alem':kure((0,0,z1+.06),.10,'altin');torna([(.04,z1+.12),(.07,z1+.16),(.115,z1+.25),(.06,z1+.40),(0,z1+.56)],'altin')
    if uc=='mizrak':
        torna([(.075,z1-.04),(.085,z1+.02),(.05,z1+.10)],'altin');V=[];n=24;F=[]
        for i in range(n+1):
            t=i/n;w=.155*(min(1,t/.30)**.7 if t<.3 else (1-((t-.3)/.7)**1.25))+.004;V+=[(-w,0,z1+.08+t*.62),(0,-.05*min(1,w/.05),z1+.08+t*.62),(w,0,z1+.08+t*.62),(0,.05*min(1,w/.05),z1+.08+t*.62)]
        for i in range(n):
            for j in range(4):F.append((i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j))
        orgu('uc',V,F,'celik',aci=12)
def bez(nx,nz,nok,yer,kal=.014):
    V=[nok(i/nx,j/nz) for j in range(nz+1) for i in range(nx+1)];F=[];G=[]
    for j in range(nz):
        for i in range(nx):
            m=yer((i+.5)/nx,(j+.5)/nz)
            if m>=0:F.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i));G.append(m)
    me=bpy.data.meshes.new('bez');me.from_pydata(V,[],F);o=bpy.data.objects.new('bez',me);s.collection.objects.link(o);me.materials.append(M['kumas']);me.materials.append(M['sirma']);me.polygons.foreach_set('material_index',G);me.polygons.foreach_set('use_smooth',[True]*len(F));q=o.modifiers.new('k','SOLIDIFY');q.thickness=kal
def kaleI(x,z,k):
    x/=k;z/=k
    if abs(x)<.10 and -.37<z<-.12 and (z<-.2 or math.hypot(x,z+.2)<.10):return 0
    def b(x0,x1,z0,z1,d,h):
        if not(x0<x<x1 and z0<z<z1):return 0
        return 1 if z<z1-h else int((x-x0)/((x1-x0)/(2*d-1)))%2==0
    return int(b(-.40,.40,-.37,.10,5,.09) or b(-.50,-.24,-.37,.28,3,.09) or b(.24,.50,-.37,.28,3,.09) or b(-.17,.17,-.37,.47,3,.11))
def bayrak2(): # asma sancak, 12 karede salınır
    ph=2*PI*max(KARE,0)/12
    direk(-1.35,1.30);boru([(x,-.09,1.12) for x in np.linspace(-.84,.84,20)],.045,'altin')
    for q in(-1,1):kure((q*.88,-.09,1.12),.085,'altin')
    torna([(.05,-.07),(.10,-.06),(.10,.06),(.05,.07)],'altin',yer=(0,0,1.12));W,H=1.5,1.95
    def nok(u,v):x=(u-.5)*W;return(x*(1+.03*S(4*v))+.05*v*v*S(ph),-.13-.10*v-.085*v**.8*S(3.2*PI*u+1.6*v+.6-ph)-.035*v*S(5*v+2*u-ph),1.14-H*v+.03*v*C(5*u-ph))
    def yer(u,v):
        x=(u-.5)*W;z=-v*H;ax=abs(x);alt=-(H-.02-.42*abs(ax/(W/2)-.5)*2 if 1 else H)
        alt=-(H-.45*abs(2*ax/W-.5)*2)  # iki kuyruk
        if z<alt:return -1
        kn=min(W/2-ax,(z-alt)*.83)
        if kn<.075 or .115<kn<.140 or z>-.085:return 1
        return kaleI(x,z+.80,.86)
    bez(280,360,nok,yer)
    for i in range(23):
        x=(i/22-.5)*W*.985;v=(H-.45*abs(2*abs(x)/W-.5)*2)/H;p=nok(x/W+.5,v);kure((p[0],p[1],p[2]-.035),.034,'altin',(1,1,1.5))
def bayrak3(): # üçgen flama, mızraklı; 12 karede dalgalanır
    ph=2*PI*max(KARE,0)/12
    direk(-1.35,1.12,'mizrak');W,H=2.25,1.25
    def nok(u,v):a=.22*u**.8;k=2*PI*1.35*u+.9*v+.5-ph;h=(1-u)*H+.02*u;return(.05+W*u*(1-.05*u),a*S(k)+.04*u*S(2*k+1),1.05-H*.5+(.5-v)*h-.10*u*u+.06*u*S(k+.8))
    def yer(u,v):
        h=(1-u)*H;d=min(v,1-v)*h
        if d<.075 or (.115<d<.14 and u<.80) or u<.03:return 1
        x=u*W-.52;z=(.5-v)*h;q=max(abs(x),abs(z));q2=(abs(x)+abs(z))/math.sqrt(2);m=min(q,q2);r=math.hypot(x,z)
        return 1 if .175<m<.215 or r<.095 else 0
    bez(380,200,nok,yer)
    for t in(.13,.5,.87):torna([(.055,-.035),(.075,-.03),(.075,.03),(.055,.035)],'altin',yer=(0,0,1.05-H*t))
def tug():
    direk(-1.0,1.22);rr=np.random.default_rng(4)
    for zc,R,L,n in((1.02,.44,.86,420),(.44,.52,1.0,520)):
        torna([(.05,-.10),(.19,-.09),(.235,-.03),(.21,.05),(.12,.12),(.05,.14)],'altin',yer=(0,0,zc))
        for i in range(n):
            a=rr.uniform(0,2*PI);r1=R*rr.uniform(.55,1.05);l=L*rr.uniform(.82,1.05);fa=rr.uniform(-.25,.25);P=[]
            for t in np.linspace(0,1,9):r=.17+(r1-.17)*S(t*PI*.62)+.02*S(6*t+fa*9);P.append((r*C(a+fa*t)+.10*t*t,r*S(a+fa*t),zc-.05-l*t))
            boru(P,[.022,.025,.025,.024,.022,.02,.016,.010,.002],'tel',5,0)
        for i in range(14):a=2*PI*i/14;kure((.225*C(a),.225*S(a),zc-.03),.030,'yakut' if i%2 else 'altin')
def igne():
    c=.42;R=.86;U=-1.42;th=math.acos(R/(c-U));P=[(R*C(a),c+R*S(a)) for a in np.linspace(-PI/2+th,PI*1.5-th,90)];P=P+[(P[-1][0]*(1-t),P[-1][1]*(1-t)+U*t) for t in np.linspace(0,1,26)[1:]]+[(P[0][0]*t,U*(1-t)+P[0][1]*t) for t in np.linspace(0,1,26)[1:-1]]
    n=len(P)
    def halka(K,m,kap=0):
        V=[];F=[]
        for sc,h in K:V+=[(x*sc,-h,(z-.30)*sc+.30) for x,z in P]
        for i in range(len(K)-1):
            for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        if kap:F.append(tuple(range((len(K)-1)*n,len(K)*n)))
        orgu('h',V,F,m,aci=45)
    halka([(1,-.16),(1.0,.04),(.97,.10),(.92,.12),(.885,.09),(.87,.03)],'altin');halka([(.88,.03)]+[(.88*r,.03+.20*(1-r**2.4)) for r in(.96,.9,.8,.65,.45,.2,.02)],'boya',1)
    torna([(.62,.12),(.615,.20),(.585,.235),(.55,.235),(.53,.20)],'altin',ek='y',yer=(0,0,c));torna([(.54,.19),(.30,.215),(0,.22)],'fildisi',ek='y',yer=(0,0,c));kale(.88,0,c-.03,-.21)
def tac():
    n=120;F=[]
    def bant(z0,z1,r,m,d=.0):torna([(r-.05,z0),(r,z0+.0),(r+.02,z0+.03),(r+.02,z1-.03),(r,z1),(r-.05,z1)],m)
    # kadife
    V=[];nu=30
    torna([(.80,-.40),(.84,-.10)]+[(.86*C(a)**.75,-.05+.72*S(a)) for a in np.linspace(.05,PI/2-.02,26)],'kumas')
    bant(-.62,-.36,.92,'altin');bant(-.70,-.60,.96,'altin');bant(-.38,-.30,.96,'altin')
    for i in range(8):
        a=2*PI*i/8-PI/2;P=[(-.20,-.34),(-.165,.02),(-.07,.10),(0,.52),(.07,.10),(.165,.02),(.20,-.34)]
        V=[];
        for y in(.95,1.01):
            for x,z in P:b=a+x/.95;V.append((y*C(b)*(1+.10*max(0,z)),y*S(b)*(1+.10*max(0,z)),z))
        k=len(P);o=orgu('uc',V,[tuple(range(k)),tuple(range(k,2*k))]+[(i_,(i_+1)%k,k+(i_+1)%k,k+i_) for i_ in range(k)],'altins',0);b=o.modifiers.new('b','BEVEL');b.width=.015;b.segments=2
        kure((1.05*C(a),1.05*S(a),.58),.085,'altin');kure((1.03*C(a),1.03*S(a),-.02),.070,'boya',(1,1,1.25))
        a2=a+PI/8;kure((.98*C(a2),.98*S(a2),-.49),.075,'yakut');kure((.98*C(a),.98*S(a),-.49),.085,'boya')
    for k in range(4):
        a=PI*k/4+PI/2;boru([(.90*C(t)**.8*C(a) if C(t)>0 else 0,.90*C(t)**.8*S(a) if C(t)>0 else 0,-.02+.78*S(t)) for t in np.linspace(.1,PI/2-.02,24)],.035,'altin',10)
        a+=PI;boru([(.90*C(t)**.8*C(a),.90*C(t)**.8*S(a),-.02+.78*S(t)) for t in np.linspace(.1,PI/2-.02,24)],.035,'altin',10)
    kure((0,0,.86),.12,'altin');torna([(.03,.95),(.06,1.0),(.10,1.09),(.05,1.2),(0,1.32)],'altin')
# ---- onarma
def cekicR():
    cekic();torna([(.075,-.94),(.112,-.92),(.112,-.24),(.075,-.22)],'boya');boru([(.115*C(a),.115*S(a),-.90+.66*a/(2*PI*7)) for a in np.linspace(0,2*PI*7,200)],.014,'altin',8)
    torna([(.20,.0),(.20,.035),(.17,.05),(.15,.03)],'altin',ek='y',yer=(0,-.235,.72));torna([(.155,.025),(.08,.06),(0,.07)],'boya',ek='y',yer=(0,-.235,.72))
def cekic2():grup(cekicR,dn(24,0,0))
def mala():
    V=[];F=[];P=[(-.36,.30),(-.40,.40),(-.36,.52),(0,1.36),(.36,.52),(.40,.40),(.36,.30),(.12,.22),(-.12,.22)];yg(P,'celik',.03,-.02,.015);yg([(x*.74,.12+z*.80) for x,z in P],'gumus',-.015,-.035,.01)
    boru([(0,-.02,.42),(0,-.13,.32),(0,-.15,.16),(0,-.06,.02),(0,0,-.10),(0,0,-.22)],[.045,.05,.05,.05,.05,.05],'altin',14)
    torna([(0,-1.05),(.09,-1.03),(.125,-.92),(.105,-.66),(.115,-.40),(.085,-.22),(0,-.20)],'boya')
    for z in(-.24,-.94):torna([(.08,-.035),(.13,-.03),(.13,.03),(.08,.035)],'altin',yer=(0,0,z))
def cekic3():grup(mala,dn(-40,-.10,-.02,.16,1.05));grup(cekicR,dn(40,.12,-.02,-.16))
def cekic4():
    def kut(x0,x1,z0,z1,d,m,b=.04,g=0):
        V=[(x0-g,-d-g,z0),(x1+g,-d-g,z0),(x1+g,d+g,z0),(x0-g,d+g,z0),(x0,-d,z1),(x1,-d,z1),(x1,d,z1),(x0,d,z1)];o=orgu('b',V,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,0);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=4
    kut(-.62,.62,-1.30,-1.12,.42,'altin');kut(-.50,.50,-1.14,-.92,.34,'boya',.05,.05);kut(-.27,.27,-.98,-.58,.22,'boya',.05,.08);kut(-.58,.60,-.62,-.30,.31,'boya',.05,-.10);kut(-.64,.66,-.36,-.16,.35,'celik',.035)
    n=28;V=[];F=[]
    for i in range(20):
        t=i/19;r=.18*(1-t**1.6)+.012;V+=[(-.62-.78*t,1.5*r*C(2*PI*k/n),-.30+.10*t*t+r*S(2*PI*k/n)*(.95)) for k in range(n)]
    for i in range(19):
        for k in range(n):F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    F.append(tuple(range(19*n,20*n)));orgu('boynuz',V,F,'celik');yildiz(.15,0,-.76,-.24,-.30)
    grup(cekicR,dn(-52,.55,.66,-.12,1.0))
AYAR={'kilic2':(kilic2,1.35,3.45,(0,-.05)),'kilic3':(kilic3,2.7,2.6,(0,.12)),'balta':(baltalar,2.85,2.9,(0,.12)),'kalkan2':(kalkan2,2.2,2.2,(0,0)),'kalkan3':(kalkan3,3.7,2.75,(0,.28)),'kalkan4':(kalkan4,1.72,2.12,(0,-.07)),
 'bayrak2':(bayrak2,2.06,3.5,(0,.17)),'cekic5':(cekicR,1.4,2.45,(0,-.05)),'bayrak3':(bayrak3,2.6,3.5,(1.1,.18)),'tug':(tug,1.35,3.55,(.06,.15)),'igne':(igne,1.9,2.9,(0,-.05)),'tac':(tac,2.35,2.4,(0,.25)),
 'cekic2':(cekic2,2.05,2.55,(.1,-.05)),'cekic3':(cekic3,2.7,2.45,(0,.05)),'cekic4':(cekic4,2.95,2.75,(-.02,0)),'cekic1':(cekic,1.4,2.45,(0,-.05)),'sancak':(lambda:sancak(2),2.44,3.42,(1.02,.20))}
son=son.replace("AD in('kalkan','madalyon','sancak')","True").replace("ad in('boya','kumas')","ad in('boya','kumas','tel')").replace("AD=='sancak'","AD in('sancak','bayrak2','bayrak3')");son=son.replace(';f()',''';f()
dg=bpy.context.evaluated_depsgraph_get();q8=math.radians(8);X=[];Z=[]
for o in bpy.data.objects:
    e=o.evaluated_get(dg);m=e.to_mesh();c=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',c);c=c.reshape(-1,3);w=np.array(o.matrix_world);c=c@w[:3,:3].T+w[:3,3];X+=[c[:,0].min(),c[:,0].max()];h=c[:,2]*math.cos(q8)+c[:,1]*math.sin(q8);Z+=[h.min(),h.max()]
EN=(max(X)-min(X))*1.03;YK=(max(Z)-min(Z))*1.03;ox=(max(X)+min(X))/2;oz=(max(Z)+min(Z))/2/math.cos(q8)

if AD=='bayrak2':EN,YK,ox,oz=2.06,3.5,0,.17
if AD=='bayrak3':EN,YK,ox,oz=2.66,3.5,1.07,.19
BY0=BOY;BOY=round(BOY*min(1,1.25*YK/EN))''',1);exec(son)
