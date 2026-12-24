import sys;sys.path.insert(0,'/tmp/claude-0/s/974029130000/scratchpad/titre/venv')
import cv2,numpy as np
D='/tmp/claude-0/s/974029130000/scratchpad/gecis2/f63/%04d.png';o=cv2.imread(D%40).astype(float);r=[]
for i in range(41,92):
    a=cv2.imread(D%i).astype(float);r.append('%d:%.1f'%(i,np.abs(a-o).mean()));o=a
print(' '.join(r))
