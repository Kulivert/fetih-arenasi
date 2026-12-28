import json,base64,io,subprocess
from PIL import Image
R='/home/user/fetih-arenasi/';o=lambda s:json.loads(s[s.index('=',s.index('||{})'))+1:].rstrip().rstrip(';'))
M=o(subprocess.run(['git','-C',R,'show','1f63e7f:data/menu.js'],capture_output=True,text=True,check=True).stdout);print({k:len(v)//1024 for k,v in M.items()})
b=io.BytesIO();Image.open('/tmp/claude-0/s/974029130000/scratchpad/b3d/z6/giris.png').convert('RGB').save(b,'WEBP',quality=78,method=6)
d={'z':base64.b64encode(b.getvalue()).decode(),'b0':M['b0'],'b1':M['b1']}
open(R+'data/giris.js','w',encoding='utf-8').write('(self.FA_D=self.FA_D||{}).giris='+json.dumps(d)+';\n');print({k:len(v)//1024 for k,v in d.items()})
