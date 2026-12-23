# kalelerin iki uçtaki ekran yerleri (DOM ile film aynı olsun diye): python3 yer.py
import sys;sys.argv=['kare.py','g/d','600','1','1'];exec(open('kare.py',encoding='utf-8').read().split("if __name__=='__main__':")[0])
for T in(0.,1.):
    _,D=kare(T,False,False)
    for n,(x,y),w in KALE(T):
        a,b,s=D['yer'](x,y);print(T,n,'x %.2f%% y %.2f%% w %.2f%%'%(a*100,b*100,w*D['FO']/s*100))
    print('  ufuk %.3f'%D['UF'])
