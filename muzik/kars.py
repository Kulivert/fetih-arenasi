import sys;sys.path.insert(0,'.')
from izge import *
B=[(60,90),(90,130),(130,180),(180,250),(250,350),(350,500),(500,800),(800,1300),(1300,2200),(2200,4000)]
print('bant      '+' '.join(f'{a}-{b}'.rjust(9) for a,b in B))
for n in '0123':
    x=oku('ince%s.wav'%n).mean(1);r=[]
    for a,b in B:
        y=sosfiltfilt(butter(4,[a,b],'bandpass',fs=SR,output='sos'),x);h=int(.03*SR);d=20*np.log10(np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1))+1e-7);r.append((20*np.log10(np.sqrt((y**2).mean())),np.percentile(d,95)))
    print('sürüm',n,'  '+' '.join(f'{p:.0f}/{q:.0f}'.rjust(9) for p,q in r))
    u=np.concatenate([oku('ince%s.wav'%n)[-int(1.2*SR):],oku('ince%s.wav'%n)[:int(1.2*SR)]]).mean(1);m=int(.12*SR);print('   dikiş:',(20*np.log10(np.sqrt((u[:len(u)//m*m].reshape(-1,m)**2).mean(1)))).round().astype(int).tolist())
ciz(oku('ince3.wav'),14,23.2,'izge3.png');ciz(oku('ince2.wav'),14,23.2,'izge2b.png')
a=Image.open('izge2b.png');b=Image.open('izge3.png');s=Image.new('RGB',(a.width,a.height*2+10),(255,255,255));s.paste(a,(0,0));s.paste(b,(0,a.height+10));s.save('s.png')
