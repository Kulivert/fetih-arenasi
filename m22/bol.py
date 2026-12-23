# 81 ili 22 dengeli, derli toplu bölgeye ayırır (tavlama): python3 bol.py TOHUM SÜRE
import sys,json,math,random,time,numpy as np
D=np.load('iller.npz');AD=json.load(open('iller.json'));A,mx,my,mr,B=[D[k] for k in('A','mx','my','mr','B')];A=A.tolist();mx=mx.tolist();my=my.tolist();mr=mr.tolist();N=len(AD);K=22;AO=sum(A)/K
KM=[[(j,B[i,j]) for j in range(N) if j!=i and B[i,j]>.5] for i in range(N)];DI=[B[i,-1] for i in range(N)]
YK=[[j for j,l in KM[i] if l>7] for i in range(N)]
def yakin(a,b):
    i,j=AD.index(a),AD.index(b);YK[i].append(j);YK[j].append(i)
for i in range(N):
    if not YK[i]:print('yalnız',AD[i]);YK[i]=[j for j,_ in KM[i]]
W=[float(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else [1.5,.62,.34,0]
def puan(a,x,y,r,p):
    if a<=0:return 9.
    v=r/a-(x/a)**2-(y/a)**2;q=2*math.pi*v/a;c=p/(2*math.sqrt(math.pi*a));s=a/AO-1
    return W[0]*s*s+(14*(.80-a/AO)**2 if a<.80*AO else 0)+(4*(a/AO-1.28)**2 if a>1.28*AO else 0)+W[1]*(q-1)+W[2]*(c-1)+W[3]*max(0,q-1.22)
def bagli(u,L,R):   # u çıkınca R tek parça kalır mı
    k=[j for j in YK[u] if L[j]==R]
    if len(k)<2:return True
    g={k[0]};S=[k[0]];he=set(k)
    while S:
        q=S.pop()
        for j in YK[q]:
            if j!=u and L[j]==R and j not in g:g.add(j);S.append(j)
    return he<=g
def kos(seed,t1):
    rn=random.Random(seed);t0=time.time()
    # başlangıç: rastgele tohumlardan büyüt
    L=[-1]*N;TR=[AD.index(q) for q in('Edirne','Kırklareli','Tekirdağ','İstanbul/A','Çanakkale/A')];T=[TR[0]]+rn.sample([i for i in range(N) if i not in TR],K-1);a=[0.]*K
    for k,u in enumerate(T):L[u]=k;a[k]=A[u]
    while -1 in L:
        o=[(a[L[j]],i,L[j]) for i in range(N) if L[i]<0 for j in YK[i] if L[j]>=0];_,i,k=min(o);L[i]=k;a[k]+=A[i]
    M=[[0.]*5 for _ in range(K)];n=[0]*K
    for i in range(N):
        k=L[i];n[k]+=1
        for q,v in enumerate((A[i],mx[i],my[i],mr[i],DI[i]+sum(l for j,l in KM[i] if L[j]!=k))):M[k][q]+=v
    F=[puan(*M[k]) for k in range(K)];E=sum(F);en=(E,L[:]);it=0
    while True:
        it+=1
        if it%500==0:
            f=(time.time()-t0)/t1
            if f>1:break
            Tm=.22*(1-f)**2+.0015
        elif it==1:Tm=.22
        i=rn.randrange(N);s=L[i]
        if n[s]==1:continue
        j=rn.choice(YK[i]);d=L[j]
        if d==s or not bagli(i,L,s):continue
        ls=sum(l for q,l in KM[i] if L[q]==s);ld=sum(l for q,l in KM[i] if L[q]==d);tot=DI[i]+sum(l for _,l in KM[i])
        x,y=M[s],M[d];xs=(x[0]-A[i],x[1]-mx[i],x[2]-my[i],x[3]-mr[i],x[4]-(tot-ls)+ls);xd=(y[0]+A[i],y[1]+mx[i],y[2]+my[i],y[3]+mr[i],y[4]+tot-2*ld)
        ps,pd=puan(*xs),puan(*xd);dE=ps+pd-F[s]-F[d]
        if dE<=0 or rn.random()<math.exp(-dE/Tm):
            L[i]=d;M[s]=list(xs);M[d]=list(xd);F[s]=ps;F[d]=pd;n[s]-=1;n[d]+=1;E+=dE
            if E<en[0]-1e-9:en=(E,L[:])
    return en,it
if __name__=='__main__':
    sd,su=int(sys.argv[1]),float(sys.argv[2]);R=[]
    for q in range(int(sys.argv[3]) if len(sys.argv)>3 else 4):
        (E,L),it=kos(sd*100+q,su);g={}
        for i,k in enumerate(L):g.setdefault(k,[]).append(AD[i])
        R.append((E,sorted(g.values(),key=lambda v:sum(mx[AD.index(x)] for x in v)/sum(A[AD.index(x)] for x in v))));print(sd,q,round(E,3),it,flush=True)
    json.dump(sorted(R,key=lambda r:r[0]),open('s%d.json'%sd,'w'),ensure_ascii=False)
