import sys
from PIL import Image
o=sys.argv[1];fs=sys.argv[2:];W=1000
im=[Image.open(f).convert('RGB') for f in fs];im=[i.resize((W,int(i.height*W/i.width))) for i in im]
r=[im[k:k+2] for k in range(0,len(im),2)];H=sum(max(i.height for i in x) for x in r)
s=Image.new('RGB',(W*2+10,H+10*len(r)));y=0
for x in r:
    for n,i in enumerate(x): s.paste(i,(n*(W+10),y))
    y+=max(i.height for i in x)+10
s.save(o)
