import numpy as np,subprocess
F='/root/.claude/uploads/a486668b-59a3-508a-a7a7-a0643812a11d/fa861492-456969__funwithsound__success-resolution-video-game-fanfare-sound-effect-with-drum-roll.mp3'
SR=44100;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
y=x[int(4.0*SR):int(10.35*SR)].copy();k=int(.05*SR);y[:k]*=np.linspace(0,1,k)[:,None];q=int(.7*SR);y[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]
r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=y.astype('f4').tobytes(),capture_output=True).stderr.decode();I=float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0]);y*=min(10**((-15.5-I)/20),.8/abs(y).max())
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','192k','dinle2/03-neseli-secim.mp3'],input=y.astype('f4').tobytes());print('neşeli',len(y)/SR,'sn, LUFS',I,'tepe',abs(y).max())
