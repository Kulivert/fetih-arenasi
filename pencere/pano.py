# adlı küçük resim panosu: python3 pano.py çıktı.png sütun genişlik dosya...
import sys,os
from PIL import Image,ImageDraw,ImageFont
C,N,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:]
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',20);im=[]
for d in F:
    i=Image.open(d).convert('RGB');im.append((os.path.basename(d)[:-4],i.resize((W,round(i.height*W/i.width)),Image.LANCZOS)))
H=max(i.height for _,i in im)+30;R=(len(im)+N-1)//N
s=Image.new('RGB',(N*(W+8),R*H),(30,30,34));g=ImageDraw.Draw(s)
for k,(t,i) in enumerate(im):
    x,y=k%N*(W+8),k//N*H;g.text((x+4,y+3),t,font=f,fill=(255,220,130));s.paste(i,(x,y+28))
s.save(C);print(C,s.size)
