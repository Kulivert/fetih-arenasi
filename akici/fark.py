import os,sys,numpy as np
from PIL import Image
D='/tmp/claude-0/s/974029130000/scratchpad/akici/';A,B=(sys.argv[1:3]+['a1','a2'])[:2] if len(sys.argv)>2 else('a1','a2')
for f in sorted(os.listdir(D+A)):
    if not os.path.exists(D+B+'/'+f):print(f,'yeni yok');continue
    a,b=(np.asarray(Image.open(D+x+'/'+f).convert('RGB')).astype(int) for x in(A,B));d=np.abs(a-b).max(-1);y,x=np.where(d>12);print('%-22s farklı nokta %%%.3f'%(f,(d>12).mean()*100),'' if not len(x) else 'alan x%d-%d y%d-%d'%(x.min(),x.max(),y.min(),y.max()))
