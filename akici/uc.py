# film uçlarını oyundaki duran sahnelerle karşılaştırır: python3 -I uc.py İLK.png SON.png
import re,base64,io,sys,numpy as np
from PIL import Image
D='/home/user/fetih-arenasi/data/'
def z(f):s=open(D+f+'.js',encoding='utf-8').read();m=re.search(r'"?z"?:\s*"([^"]+)"',s);return Image.open(io.BytesIO(base64.b64decode(m[1].split(',')[-1]))).convert('RGB').resize((1440,720),Image.LANCZOS)
for f,k in zip(('giris','menu'),sys.argv[1:]):
    a=np.asarray(z(f)).astype(float);b=np.asarray(Image.open(k).convert('RGB')).astype(float);d=np.abs(a-b).mean(-1);print(f,'ortalama fark %.2f'%d.mean(),' fark>30 olan alan %%%.1f'%((d>30).mean()*100))
