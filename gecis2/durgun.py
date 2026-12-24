# kalesiz durgun sahneler: python3 durgun.py 0|1   (0: giriş -> ../giris/g/son.png, 1: menü -> ../menu2/zemin.png)
import sys;UC=int(sys.argv[1]);sys.argv=['kare.py','g/st','2048','2','1'];exec(open('kare.py',encoding='utf-8').read().split("if __name__=='__main__':")[0])
im,_=kare(float(UC),False,False);p='../giris/g/son.png' if UC==0 else '../menu2/zemin.png';Image.fromarray(im).resize((2048,1024),Image.LANCZOS).save(p);print(p)
