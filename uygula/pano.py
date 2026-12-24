# başlıklı görüntü panosu: python3 pano.py çıktı.png "BAŞLIK" sütun "yazı=dosya" ...
import sys
from PIL import Image,ImageDraw,ImageFont
C,T,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);L=[a.split('=',1) for a in sys.argv[4:]]
F=lambda k,b:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%k,b)
W=1120;P=34;Y=58;im=[]
for y,d in L:
    i=Image.open(d).convert('RGB');im.append((y,i.resize((W,round(i.height*W/i.width)),Image.LANCZOS)))
R=[im[k:k+N] for k in range(0,len(im),N)];H=[max(i.height for _,i in r)+Y+P for r in R]
S=Image.new('RGB',(N*W+(N+1)*P,sum(H)+130),(8,20,38));g=ImageDraw.Draw(S);g.text((P,34),T,font=F('ExtraBold',54),fill=(255,218,130))
y=130
for r,h in zip(R,H):
    for c,(t,i) in enumerate(r):
        x=P+c*(W+P);g.text((x+4,y),t,font=F('SemiBold',34),fill=(226,236,248));S.paste(i,(x,y+Y-8));g.rectangle((x-1,y+Y-9,x+W,y+Y-8+i.height),outline=(227,183,92),width=2)
    y+=h
S.save(C,optimize=True) if C.endswith('png') else S.save(C,quality=90);print(C,S.size)
