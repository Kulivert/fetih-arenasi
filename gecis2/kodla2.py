# film karelerini H.264'e çevirir: python3 kodla2.py KLASÖR CRF KARE_HIZI -> film.mp4 ve giris/gecis_veri.js
import sys,os,subprocess,base64
K,CRF=sys.argv[1],sys.argv[2];FPS=int(sys.argv[3]);L=sorted(os.listdir(K));open('liste.txt','w').write(''.join(f"file '{os.path.abspath(K)}/{f}'\nduration {1/FPS:.6f}\n" for f in L))
subprocess.run(['ffmpeg','-y','-v','error','-r',str(FPS),'-f','concat','-safe','0','-i','liste.txt','-r',str(FPS),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-profile:v','high','-level','4.0','-preset','veryslow','-tune','film','-crf',CRF,'-g',str(FPS),'-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart','-an','film.mp4'],check=True)
b=open('film.mp4','rb').read();print('film',len(b)//1024,'KB',len(L),'kare')
open('../giris/gecis_veri.js','w').write('(self.FA_D=self.FA_D||{}).gecis={"m":"'+base64.b64encode(b).decode()+'"};\n')
