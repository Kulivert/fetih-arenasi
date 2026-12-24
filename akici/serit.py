# kareleri zaman yazısıyla yan yana dizer: python3 -I serit.py KLASÖR ÇIKTI SÜTUN SÜRE N
import sys,glob,os
from PIL import Image,ImageDraw
K,O,C,D,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);F=sorted(glob.glob(K+'/*.png'));S=[(int(os.path.basename(f)[:4]),Image.open(f).convert('RGB')) for f in F];w,h=S[0][1].size;R=-(-len(S)//C);o=Image.new('RGB',(w*C,h*R))
for i,(n,s) in enumerate(S):ImageDraw.Draw(s).text((6,4),'%.2f sn'%(n/(N-1)*D),fill=(255,255,0));o.paste(s,((i%C)*w,(i//C)*h))
o.save(O);print(o.size,len(S))
