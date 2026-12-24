# il çokgenlerinin ortak kenarları birebir tutuyor mu, 18 bölgelik harita yeniden üretilebiliyor mu
import re,json,collections
s=open('/home/user/fetih-arenasi/js/oyun.js',encoding='utf-8').read();i=s.index('const P=[');P=re.findall(r'n:"([^"]+)",d:"([^"]+)"',s[i:s.index('\n',i)])
def coz(d):
    o=[];c=[];x=y=sx=sy=0.
    for m in re.finditer(r'([MmLlz])([^MmLlz]*)',d):
        t=m[1];v=[float(q) for q in re.findall(r'-?\d*\.?\d+',m[2])]
        if t=='z':
            if len(c)>2:o.append(c)
            c=[];x,y=sx,sy;continue
        k=0
        if t in'Mm':
            if len(c)>2:o.append(c)
            x,y=(v[0],v[1]) if t=='M' else (x+v[0],y+v[1]);sx,sy=x,y;c=[(round(x,1),round(y,1))];k=2;t='L' if t=='M' else 'l'
        while k<len(v):x,y=(v[k],v[k+1]) if t=='L' else (x+v[k],y+v[k+1]);c.append((round(x,1),round(y,1)));k+=2
    if len(c)>2:o.append(c)
    return o
E=collections.defaultdict(list)
for n,d in P:
    for c in coz(d):
        for a,b in zip(c,c[1:]+c[:1]):
            if a!=b:E[(min(a,b),max(a,b))].append(n)
print('kenar',len(E),collections.Counter(len(v) for v in E.values()))
R=re.findall(r'\["([^"]+)","([^"]+)"\]',s[s.index('const RG=[['):s.index('const RG=[[')+1400]);RB={x:k for k,(n,l) in enumerate(R) for x in l.split(',')};print(len(R),len(RB))
m=re.search(r'BRD=mk\("path",\{[^}]*d:"([^"]+)"',s) or re.search(r'BRD[^"]{0,80}d:"([^"]+)"',s);bd=m[1] if m else '';S0=[tuple(float(v) for v in q) for q in re.findall(r'M([\d.-]+) ([\d.-]+)L([\d.-]+) ([\d.-]+)',bd)];print('eldeki parça',len(S0),S0[:2])
A={(min((a,b),(c,d)),max((a,b),(c,d))) for a,b,c,d in S0};B={k for k,v in E.items() if len(v)==1 or len({RB[x] for x in v})>1}
print('üretilen',len(B),'ortak',len(A&B),'yalnız eski',len(A-B),'yalnız yeni',len(B-A));print(list(A-B)[:4],list(B-A)[:4])
print('--- 22 bölge')
t=open('/home/user/fetih-arenasi/data/map22.js',encoding='utf-8').read();i=t.index('=',t.index('.map22'))+1;M=json.loads(t[i:t.rindex('}')+1]);RB={x:k for k,l in enumerate(M['lists']) for x in l.split(',')}
S0=[tuple(float(v) for v in q) for q in re.findall(r'M([\d.-]+) ([\d.-]+)L([\d.-]+) ([\d.-]+)',M['BRD'])];SD=M['SD']
A={(min((a,b),(c,d)),max((a,b),(c,d))):(int(SD[2*n],36)-1,int(SD[2*n+1],36)-1) for n,(a,b,c,d) in enumerate(S0)};B={k:v for k,v in E.items() if len(v)==1 or len({RB[x] for x in v})>1}
print('eldeki',len(S0),'tekil',len(A),'üretilen',len(B),'ortak',len(A.keys()&B.keys()));ya=[k for k in A if k not in B];yb=[k for k in B if k not in A]
print('yalnız eski',len(ya),collections.Counter('kıyı' if -1 in A[k] else 'iç' for k in ya),'yalnız yeni',len(yb),collections.Counter('kıyı' if len(B[k])==1 else 'iç' for k in yb))
import math
print('eski uzunluk %.0f yeni uzunluk %.0f'%(sum(math.dist(*k) for k in A),sum(math.dist(*k) for k in B)),'en uzun yeni',sorted((round(math.dist(*k),1) for k in yb),reverse=True)[:6]);print(ya[:3],yb[:3])
# yönlülük: a hep solda mı?
o=collections.Counter()
for n,(a,b,c,d) in enumerate(S0):
    k=(min((a,b),(c,d)),max((a,b),(c,d)))
    if k in B and len(B[k])==1:o['kıyı ilk taraf '+('kara' if SD[2*n]!='0' else 'deniz')]+=1
print(o)
# komşuluk
from itertools import combinations
C=collections.Counter()
for k,v in B.items():
    r={RB[x] for x in v}
    if len(r)==2:C[tuple(sorted(r))]+=math.dist(*k)
N=[sorted({b if a==q else a for a,b in C if q in(a,b)}) for q in range(22)];print('komşuluk farkı',[(M['names'][q],[M['names'][x] for x in set(N[q])^set(M['RN'][q])]) for q in range(22) if set(N[q])!=set(M['RN'][q])]);print('en kısa ortak sınırlar',sorted((round(v,1),M['names'][a],M['names'][b]) for (a,b),v in C.items())[:6])
