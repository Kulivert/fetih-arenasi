# harita işaretleri: kılıç, çekiç, kalkan, madalyon, sancak.  python model.py AD [BOY] [ORNEK] [KARE]
import bpy,math,sys,numpy as np
from mathutils import Vector,Euler,Matrix
A=sys.argv[1:];AD=A[0];BOY=int(A[1]) if len(A)>1 else 300;ORN=int(A[2]) if len(A)>2 else 48;KARE=int(A[3]) if len(A)>3 else -1
PI=math.pi;S,C=math.sin,math.cos;D=__import__('os').path.join(__import__('os').getcwd(),'r','');import os;os.makedirs(D,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;M={}
def mal(ad,renk,me=0,ro=.4,kaba=0,ol=20,coat=0,uzun=None):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Metallic'].default_value=me;b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if kaba:
        N=t.nodes.new;L=t.links.new;c=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=ol;n.inputs['Detail'].default_value=8
        if uzun:p=N('ShaderNodeMapping');p.inputs['Scale'].default_value=uzun;L(c.outputs['Object'],p.inputs[0]);L(p.outputs[0],n.inputs['Vector'])
        else:L(c.outputs['Object'],n.inputs['Vector'])
        u=N('ShaderNodeBump');u.inputs['Strength'].default_value=kaba;u.inputs['Distance'].default_value=.02;L(n.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal'])
        r=N('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=ro*.7;r.inputs[4].default_value=ro*1.35;L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Roughness'])
    M[ad]=m
mal('altin',(1.0,.58,.15),1,.20,.03,9);mal('altins',(1.0,.50,.08),.72,.36,.04,9,coat=.4);mal('altink',(.62,.33,.07),1,.38,.3,16);mal('celik',(.80,.84,.90),1,.17,.10,26,uzun=(6,1,.35));mal('celikk',(.42,.46,.53),1,.30,.25,14);mal('deri',(.13,.035,.02),0,.55,.6,30);mal('ahsap',(.30,.135,.05),0,.45,.7,7,coat=.4,uzun=(7,7,.6));mal('yakut',(.55,.01,.02),0,.06,coat=1);mal('boya',(.56,.56,.56),0,.34,.10,12,coat=.6);mal('kumas',(.62,.62,.62),0,.7,.10,90);mal('sirma',(1.0,.62,.18),.85,.42,.5,120)
def orgu(ad,V,F,m,yum=1,aci=35):
    me=bpy.data.meshes.new(ad);me.from_pydata([tuple(v) for v in V],[],F);me.validate();o=bpy.data.objects.new(ad,me);s.collection.objects.link(o)
    for q in (m if isinstance(m,(list,tuple)) else [m]):me.materials.append(M[q])
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
    if yum:bpy.ops.object.shade_smooth_by_angle(angle=math.radians(aci))
    o.select_set(False);return o
def boru(P,R,m,n=20,kapa=1):
    """P noktaları boyunca, R yarıçaplı tüp"""
    P=[Vector(p) for p in P];V=[];F=[];up=Vector((0,1,0))
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();a=t.cross(up);a=a.normalized() if a.length>1e-4 else Vector((1,0,0));b=a.cross(t).normalized();r=R[i] if isinstance(R,(list,tuple)) else R
        V+=[p+(a*C(2*PI*k/n)+b*S(2*PI*k/n))*r for k in range(n)]
    for i in range(len(P)-1):
        for k in range(n):F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if kapa:F+=[tuple(range(n)),tuple(range((len(P)-1)*n,len(P)*n))]
    return orgu('boru',V,F,m)
def kure(p,r,m,ol=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=20,radius=r,location=p);o=bpy.context.object;o.scale=ol;o.data.materials.append(M[m]);bpy.ops.object.shade_smooth();o.select_set(False);return o
def torna(PR,m,n=96,ek='z',yer=(0,0,0)):
    """(yarıçap, yükseklik) çizgisini döndürür; ek='y' ise öne bakar"""
    V=[];F=[]
    for r,h in PR:V+=[((r*C(2*PI*k/n),-h,r*S(2*PI*k/n)) if ek=='y' else (r*C(2*PI*k/n),r*S(2*PI*k/n),h)) for k in range(n)]
    V=[Vector(v)+Vector(yer) for v in V]
    for i in range(len(PR)-1):
        for k in range(n):F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if PR[0][0]<.02:F.append(tuple(range(n)))
    if PR[-1][0]<.02:F.append(tuple(range((len(PR)-1)*n,len(PR)*n)))
    return orgu('torna',V,F,m)
# ---- kılıç: eğri namlu, ucu genişler (kilij)
def kilic():
    n=90;V=[];F=[];L=2.05
    e=lambda t:-.30*t**2.1
    for i in range(n+1):
        t=i/n;z=t*L;w=.172-.040*t+.066*math.exp(-((t-.80)/.12)**2)
        if t>.80:w*=max(.0,1-((t-.80)/.20)**1.7)
        w=max(w,.002);d=.050*(1-.45*t)*min(1,w/.05);sag=e(t)+(.045*((t-.8)/.2)**2*-1 if t>.8 else 0)
        V+=[Vector((sag+x*w,y*d,z)) for x,y in((-1,-.9),(-.62,-1),(-.34,-.45),(-.10,-1),(.35,-.95),(1,0),(.35,.95),(-.10,1),(-1,.9))]
    k=9
    for i in range(n):
        for j in range(k):F.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    F.append(tuple(range(k)));orgu('namlu',V,F,'celik',aci=18)
    P=[(x,0,.02-.13*abs(x/.36)**2.2*(-1)) for x in np.linspace(-.36,.36,31)];boru(P,[.074-.020*abs(p[0]/.36) for p in P],'altin');[kure((q*.375,0,.155),.080,'altin') for q in(-1,1)]
    torna([(.0,-.055),(.10,-.05),(.115,0),(.10,.05),(0,.055)],'altin',yer=(0,0,.02));kure((0,-.10,.02),.066,'yakut',(1,.55,1))
    torna([(0,-.62),(.070,-.60),(.090,-.42),(.080,-.25),(.090,-.10),(.085,-.03),(0,-.02)],'deri')
    for i in range(9):boru([(.092*C(a)*(.93+.07*C((i-4)*.7)),.092*S(a)*(.93+.07*C((i-4)*.7)),-.10-.055*i+.012*S(a)) for a in np.linspace(0,2*PI,40)],.012,'altin',8)
    kure((.012,0,-.67),.118,'altin',(1,.9,1));torna([(.066,-.60),(.105,-.585),(.066,-.57)],'altin');kure((.012,-.095,-.67),.052,'yakut',(1,.5,1))
def cekic():
    boru([(0,0,z) for z in np.linspace(-1.05,.98,20)],[.075+.012*C(z*4) for z in np.linspace(-1.05,.98,20)],'ahsap',32)
    for z,r in((-.98,.105),(-.62,.094),(.42,.10)):torna([(.07,-.045),(r,-.04),(r+.012,0),(r,.04),(.07,.045)],'altin',yer=(0,0,z))
    kure((0,0,-1.08),.10,'altin',(1,1,.75))
    # baş: köşeleri pahlı dökme çelik
    def blok(x0,x1,h0,h1,m,p=.055):
        V=[];F=[];K=[(x0,h0-p),(x0+p,h0),(x1-p,h1),(x1,h1-p)]
        for x,h in K:
            c=min(p*1.3,h*.4);V+=[(x,a,.72+b) for a,b in((-h,-h+c),(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c))]
        for i in range(len(K)-1):
            for j in range(8):F.append((i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j))
        F+=[tuple(range(8)),tuple(range((len(K)-1)*8,len(K)*8))];orgu('blok',V,F,m,aci=25)
    blok(-.62,-.30,.27,.25,'celik');blok(.30,.62,.25,.27,'celik');blok(-.34,.34,.215,.215,'celikk',.03);blok(-.36,-.25,.265,.265,'altin',.02);blok(.25,.36,.265,.265,'altin',.02);blok(-.115,.115,.235,.235,'altin',.025)
    torna([(0,.02),(.06,.016),(.09,0)],'yakut',ek='y',yer=(0,-.235,.72))
    torna([(0,.12),(.07,.10),(.09,.03),(.09,0)],'altin',yer=(0,0,.95))
def kpts(sc=1,n=40):
    """kalkan çevresi (x,z), ortası 0"""
    P=[]
    ust=[(-.80+1.6*t,.86+.10*math.exp(-((t-.5)/.10)**2)-.10*S(PI*t)*0+.05*abs(2*t-1)**3) for t in np.linspace(0,1,n)]
    sag=[(.80*(1-t**2.25)**.72 if t<1 else 0,.91-2.0*t) for t in np.linspace(0,1,n+20)]
    sol=[(-x,z) for x,z in sag[::-1]];Q=ust+sag[1:]+sol[1:-1];return [(x*sc,z*sc) for x,z in Q]
def kalkan():
    P=kpts();n=len(P);V=[];F=[];K=[(1,0),(1.0,.06),(.95,.10),(.88,.10),(.85,.05)]
    # çerçeve
    for sc,h in K:V+=[(x*sc,-h,z*sc-.0*(1-sc)) for x,z in P]
    for i in range(len(K)-1):
        for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    orgu('cerceve',V,F,'altin',aci=50)
    # bombeli yüz
    R=[.87,.80,.70,.58,.45,.30,.15,.02];V=[];F=[]
    for r in R:V+=[(x*r,-.05-.23*(1-(r/.87)**2.2),z*r) for x,z in P]
    for i in range(len(R)-1):
        for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    F.append(tuple(range((len(R)-1)*n,len(R)*n)));orgu('yuz',V,F,'boya')
    # çerçevede perçinler
    d=[0];[d.append(d[-1]+math.dist(P[i],P[(i+1)%n])) for i in range(n)];T=d[-1]
    for i in range(18):
        q=T*(i+.5)/18;j=max(k for k in range(n) if d[k]<=q);a=(q-d[j])/(d[j+1]-d[j]);x=P[j][0]+(P[(j+1)%n][0]-P[j][0])*a;z=P[j][1]+(P[(j+1)%n][1]-P[j][1])*a;kure((x*.925,-.11,z*.925),.034,'altin')
    # kabartma: burçlu kale
    def yg(p,m,y0,y1,bev=.018):
        V=[(x,y0,z) for x,z in p]+[(x,y1,z) for x,z in p];k=len(p);F=[tuple(range(k)),tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)];o=orgu('k',V,F,m,0);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE';return o
    def burc(x0,x1,z0,z1,d,h):
        w=(x1-x0)/(2*d-1);P=[(x0,z0)]
        for i in range(d):P+=[(x0+2*i*w,z1),(x0+(2*i+1)*w,z1)]+([(x0+(2*i+1)*w,z1-h),(x0+(2*i+2)*w,z1-h)] if i<d-1 else [])
        return P+[(x1,z0)]
    yg(burc(-.40,.40,-.36,.10,5,.085),'altins',-.16,-.325);yg(burc(-.47,-.23,-.38,.28,3,.08),'altins',-.16,-.35);yg(burc(.23,.47,-.38,.28,3,.08),'altins',-.16,-.35);yg(burc(-.165,.165,-.36,.46,3,.10),'altins',-.16,-.375)
    kp=[(-.095,-.37)]+[(.095*C(a),-.17+.12*S(a)) for a in np.linspace(PI,0,14)]+[(.095,-.37)];yg(kp,'deri',-.30,-.386,.004)
    for x,z,w,h in((0,.17,.030,.075),(-.35,.03,.024,.06),(.35,.03,.024,.06)):yg([(x-w,z-h)]+[(x+w*C(a),z+h*.5+w*S(a)) for a in np.linspace(PI,0,8)]+[(x+w,z-h)],'deri',-.30,-.384,.002)
def madalyon():
    torna([(1.0,-.10),(1.0,.05),(.985,.10),(.94,.135),(.88,.135),(.845,.10),(.83,.05)],'altin',ek='y')
    torna([(.84,.045),(.80,.055),(.60,.10),(.40,.125),(.20,.14),(0,.145)],'boya',ek='y')
    torna([(.735,.06),(.725,.095),(.71,.10),(.695,.095),(.685,.07)],'altin',ek='y')
    for i in range(40):a=2*PI*i/40;kure((.910*C(a),-.138,.910*S(a)),.030,'altin')
    torna([(1.0,-.10),(0,-.10)],'altink',ek='y')
def sancak(f=0,N=12):
    boru([(0,0,z) for z in np.linspace(-1.25,1.30,30)],[.055]*30,'ahsap',24)
    for z in(-.95,-.22,1.19):torna([(.05,-.05),(.078,-.045),(.088,0),(.078,.045),(.05,.05)],'altin',yer=(0,0,z))
    torna([(0,-1.42),(.015,-1.36),(.064,-1.24),(.060,-1.18)],'celik');kure((0,0,1.36),.100,'altin');torna([(.04,1.42),(.07,1.46),(.115,1.55),(.06,1.70),(0,1.86)],'altin')
    boru([(-.03,0,1.17),(.10,0,1.17)],.03,'altin')
    nx,nz=300,190;W,H=2.0,1.36;V=[];F=[];G=[];ph=2*PI*max(f,0)/N
    for j in range(nz+1):
        v=j/nz
        for i in range(nx+1):
            u=i/nx;a=.235*u**.8*(.75+.30*u);k=2*PI*(1.25*u)-ph+.9*v
            y=a*S(k)+.045*u*S(2*k+1.1);x=.05+W*u*(1-.055*u)-.035*u*C(k)*1.0;z=1.15-H*v-.12*u*u+.050*u*S(k+.8);V.append((x,y,z))
    def yer(u,v):
        x,z=u*W,(v-.5)*H;alt=W-.02-.34*max(0,1-abs(z)/(H*.5)) # kırlangıç kuyruk
        if x>alt:return -1
        kn=min(x+.0,H*.5-abs(z),(alt-x)*.83)
        if kn<.085 and x>.02:return 1
        if .125<kn<.150 and x>.02:return 1
        cx,cz=(x-.80)/1.32,z/1.32;r=math.hypot(cx,cz);aa=math.atan2(cz,cx)
        # sekiz köşeli yıldız: iki kare
        q=max(abs(cx),abs(cz));q2=(abs(cx)+abs(cz))/math.sqrt(2);d=min(q,q2)
        if d<.205 and not d<.170:return 1
        if r<.095:return 1
        if d<.140 and r>.118:return 1 if d>.125 else 0
        return 0
    for j in range(nz):
        for i in range(nx):
            m=yer((i+.5)/nx,(j+.5)/nz)
            if m>=0:F.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i));G.append(m)
    me=bpy.data.meshes.new('bez');me.from_pydata(V,[],F);o=bpy.data.objects.new('bez',me);s.collection.objects.link(o);me.materials.append(M['kumas']);me.materials.append(M['sirma']);me.polygons.foreach_set('material_index',G);me.polygons.foreach_set('use_smooth',[True]*len(F));q=o.modifiers.new('k','SOLIDIFY');q.thickness=.014
AYAR={'kilic':(kilic,1.1,3.1,(-.10,.65)),'cekic':(cekic,1.4,2.45,(0,-.05)),'kalkan':(kalkan,1.72,2.12,(0,-.07)),'madalyon':(madalyon,2.1,2.1,(0,0)),'sancak':(lambda:sancak(KARE),2.44,3.42,(1.02,.20))} # en, boy (birim), orta
f,EN,YK,(ox,oz)=AYAR[AD];f()
# ışık: üst soldan anahtar ışık, geniş yumuşak kutular (metalde yansır), koyu mavi zemin
def alan(p,b,e,r,h=(0,0,0)):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size,l.size_y=b;l.energy=e;l.color=r;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
alan(*(((-4.6,-1.9,3.6),(1.8,1.8),520,(1,.95,.86)) if AD=='sancak' else ((-3.2,-4.2,4.6),(2.6,2.6),560,(1,.95,.86))));alan((4.4,-3.0,1.2),(1.0,4.5),190,(.72,.84,1));alan((0,-5.5,-3.2),(5,1.2),110,(1,.80,.55));alan((.5,2.6,4.2),(4,1.4),330,(.85,.92,1))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;t=w.node_tree;b=t.nodes['Background'];g=t.nodes.new('ShaderNodeTexGradient');c=t.nodes.new('ShaderNodeTexCoord');m=t.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,PI/2,0);m.inputs['Location'].default_value=(.5,0,0);r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(.05,.045,.05,1);e[1].color=(.80,.86,1,1);e.new(.47).color=(.16,.13,.12,1);e.new(.55).color=(.55,.60,.72,1)
t.links.new(c.outputs['Generated'],m.inputs[0]);t.links.new(m.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=.75
k=bpy.data.cameras.new('c');k.type='ORTHO';k.ortho_scale=max(EN,YK);o=bpy.data.objects.new('c',k);s.collection.objects.link(o);eg=math.radians(8);o.location=(ox,-20*C(eg),oz+20*S(eg));o.rotation_euler=(Vector((ox,0,oz))-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o
s.render.engine='CYCLES';s.cycles.samples=ORN;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.film_transparent=True;s.render.threads_mode='FIXED';s.render.threads=2;s.render.resolution_x=round(BOY*EN/YK);s.render.resolution_y=BOY;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.12
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';ek=f'_{KARE}' if KARE>=0 else ''
s.render.filepath=D+AD+ek+'.png';bpy.ops.render.render(write_still=True)
if AD in('kalkan','madalyon','sancak'): # boyanacak yerin maskesi
    for ad,q in M.items():
        t=q.node_tree;e=t.nodes.new('ShaderNodeEmission');v=1. if ad in('boya','kumas') else 0.;e.inputs[0].default_value=(v,v,v,1);t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    s.view_settings.view_transform='Raw';s.view_settings.look='None';s.view_settings.exposure=0;s.cycles.samples=16;s.cycles.use_denoising=False;s.render.filepath=D+AD+ek+'_m.png';bpy.ops.render.render(write_still=True)
