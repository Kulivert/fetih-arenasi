import re
p='js/oyun.js';s=open(p,encoding='utf-8').read()
def ed(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
def coz(d):   # alt yolları mutlak başlangıçlı ayrı yollar yapar
    o=[];x=y=sx=sy=0.;c=''
    for m in re.finditer(r'([MmLlz])([^MmLlz]*)',d):
        t=m[1];v=[float(q) for q in re.findall(r'-?\d*\.?\d+',m[2])]
        if t=='z':o.append(c+'z');c='';x,y=sx,sy;continue
        if t in'Mm':
            x,y=(v[0],v[1]) if t=='M' else (x+v[0],y+v[1]);sx,sy=x,y;c='M%g %g'%(round(x,1),round(y,1));r=v[2:]
            if r:c+=('l' if t=='m' else 'L')+' '.join('%g'%q for q in r)
            if t=='m':
                for q in range(0,len(r),2):x+=r[q];y+=r[q+1]
            elif r:x,y=r[-2],r[-1]
        else:
            c+=t+m[2]
            if t=='l':
                for q in range(0,len(v),2):x+=v[q];y+=v[q+1]
            else:x,y=v[-2],v[-1]
    return o
for ad,ilk,ikinci,ayir in(('İstanbul','İstanbul','İstanbul Anadolu',lambda o:(o[:1],o[1:])),('Çanakkale','Çanakkale','Gelibolu',lambda o:(o[1:],o[:1]))):
    m=re.search(r'\{n:"%s",d:"([^"]+)",o:-1\}'%ad,s);o=coz(m[1]);a,b=ayir(o);print(ad,len(o),'parça',[len(q) for q in o],'→',ilk,len(a),ikinci,len(b))
    s=s.replace(m[0],'{n:"%s",d:"%s",o:-1},{n:"%s",d:"%s",o:-1}'%(ilk,''.join(a),ikinci,''.join(b)),1)
ed('["İstanbul","İstanbul"]','["İstanbul","İstanbul,İstanbul Anadolu"]');ed('["G.Marmara","Çanakkale,Balıkesir,Bursa"]','["G.Marmara","Çanakkale,Gelibolu,Balıkesir,Bursa"]')
ed('const LPC={n:81,','const LPC={n:83,')
open(p,'w',encoding='utf-8').write(s)
q='tools/harita/orta.py';t=open(q,encoding='utf-8').read()
for a,b in((r"new Path2D(p.g.getAttribute('d'))","new Path2D(p.d)"),(r'r"const LPC=\{n:81,c:',r'r"const LPC=\{n:83,c:'),('"const LPC={n:81,c:["','"const LPC={n:83,c:["')):
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
open(q,'w',encoding='utf-8').write(t)
q='tools/harita/harita.py';t=open(q,encoding='utf-8').read();print([l[:300] for l in t.split('\n') if '81' in l])
