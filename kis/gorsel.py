# yalnızca resimler: gorsel.py SİTE
import sys;from PIL import Image
G='/tmp/claude-0/s/974029130000/scratchpad/site3/g/';D=sys.argv[1]+'/gorsel/'
g=Image.open(G+'genis.png').convert('RGB');g.save(D+'sahne.webp',quality=80,method=6);w=860;g.crop((960-w//2,0,960+w//2,1000)).save(D+'sahne-dik.webp',quality=78,method=6)
for a in('mac','soru','online'):Image.open(G+a+'.png').convert('RGB').resize((1120,517),Image.LANCZOS).save(D+a+'.webp',quality=80,method=6)
