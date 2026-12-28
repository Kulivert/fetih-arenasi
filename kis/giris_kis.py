# giriş ekranının kış sahnesi: zaman6'nın karlı dünyası + giriş kamerası (giris/kam.py). python3 giris_kis.py ÖLÇEK ÇIKTI
import sys
OL,CK=float(sys.argv[1]),sys.argv[2];sys.argv=['z','dogus','.5']
z=open('zaman6.py',encoding='utf-8').read();z=z[:z.index('# kamera: menü sahnesiyle aynı')]
# ışık ufuktaki güneşten: karşıdan, alçaktan
z=z.replace(")[ad]\n",")[ad]\nV.update(az=22,alt=13,g=(1.12,.74,.52),o=(.29,.32,.55),dn=(.74,.68,.86),sis=.30)\n",1);exec(z)
import numpy as np
m=open('../giris/kam.py',encoding='utf-8').read();m=m[m.index("ss=float(A[1])"):m.index("Image.fromarray(np.clip(im,0,255)")]
m=m.replace("im=im*np.array([.80,.74,.90],np.float32)\n","")
D=np.load('../giris/d1.npz');hy=D['hy']*(1+.30*(1-G(tr,14*k)));cam=[500.,640.,170.,.62,.435,1500.,.5];A=['x',str(OL)]+[str(q) for q in cam]
_l=land;exec(m);Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((2048,1024),Image.LANCZOS).save(CK);print('bitti')
