# sahne görüntüsünü oyunun veri dosyasına koyar: python3 paket.py  (g/son.png -> giris_veri.js)
import base64,json,io
from PIL import Image
b=io.BytesIO();Image.open('g/son.png').convert('RGB').save(b,'WEBP',quality=78,method=6);b=b.getvalue();open('g/z72.webp','wb').write(b)
open('giris_veri.js','w',encoding='utf-8').write('(self.FA_D=self.FA_D||{}).giris='+json.dumps({'z':base64.b64encode(b).decode()})+';\n');print(len(b))
