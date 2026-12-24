import sys;sys.argv=['x','/tmp/x','480','1','1'];exec(open('kare3.py',encoding='utf-8').read().split("if __name__=='__main__'")[0])
from scipy.optimize import fsolve
# hedefler: oyundaki duran sahnelerin kale yerleri (GR işaretlemesi ve ANK)
H={0:[('g',.50,.572,.086),('b',.1309,.6462,.12),('r',.8599,.632,.12)],1:[('b',.2442,.5977,.086),('r',.7522,.5818,.086),('g',.4632,.6015,.114)]}
for T,L in H.items():
    im,d=kare(float(T),kale=False,bulut=False);esk=dict((n,(p,w)) for n,p,w in(KG if T==0 else KM));o=[]
    for n,x,y,w in L:
        f=lambda q:(lambda r:[(r[0]-x)*100,(r[1]-y)*100])(d['yer'](q[0],q[1]));q,i,ok,m=fsolve(f,esk[n][0],full_output=1,epsfcn=1e-4);a=d['yer'](*esk[n][0]);c=d['yer'](*q)
        o.append((n,(round(float(q[0]),3),round(float(q[1]),3)),round(float(w*c[2]/d['FO']),3)));print(T,n,'eski yer farkı px',round((a[0]-x)*2796,2),round((a[1]-y)*1398,2),'boy oranı',round(esk[n][1]*d['FO']/a[2]/w,4),'çözüm',ok,'yeni fark',round((c[0]-x)*2796,3),round((c[1]-y)*1398,3))
    print('KG' if T==0 else 'KM',o)
