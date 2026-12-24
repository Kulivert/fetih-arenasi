import numpy as np,sys
D=float(sys.argv[1]);s=open('/tmp/claude-0/s/974029130000/scratchpad/gecis2/kare2.py').read();ns={'np':np};i=s.index('def hiz(');j=s.index('if __name__');exec(s[i:j],ns);k=s.index('YU=lambda');l=s.index('ykn=');exec(s[k:l],ns)
print(' '.join('%.2f:%.2f/%.2f'%(t*D,ns['AC'](t),ns['hiz'](t)) for t in np.arange(0,1.001,1/28)))
t=np.linspace(0,1,1001);a=np.array([ns['AC'](q) for q in t]);print('tam örtü (a<-.1): %.2f - %.2f sn'%(t[a<-.1].min()*D,t[a<-.1].max()*D),' en küçük %.2f'%a.min(),' görünür bulut (a<.6): %.2f - %.2f sn'%(t[a<.6].min()*D,t[a<.6].max()*D))
