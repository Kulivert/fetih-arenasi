# kısa parçaları kesmeden hazırlar: yalnızca baştaki/sondaki sessizlik gider, ses düzeyi eşitlenir
import subprocess,numpy as np,json,concurrent.futures as cf
G=[("01-mehter","256665 803823 572935"),("03-neseli","456966 626259 607407"),("04-zafer-canlari","706753 859080 879383"),("05-ejder","883076 812467 665206"),("06-firtina","438935 456967 410548"),("07-kaptan","505259 621592 615603"),("08-golge","448203 518418 453392"),("09-col","145415 145451 638362"),("10-savas-davullari","404024 342364 108248"),("11-kullerden-dogus","668888 812468 456968")]
B=json.load(open('bilgi3.json'))|json.load(open('bilgi4.json'))
def bir(a):
    ad,k=a;f=f'on3/{k}.mp3';x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar','44100','-ac','2','-'],capture_output=True).stdout,'f4').reshape(-1,2)
    n=len(x)//441;e=np.sqrt((x[:n*441].reshape(n,441,2)**2).mean((1,2))+1e-12);db=20*np.log10(e/e.max());i=np.where(db>-52)[0]
    s=max(0,i[0]*441-441);t=min(len(x),(i[-1]+1)*441+2205);y=x[s:t].copy();m=min(6000,len(y)//8);y[-m:]*=np.linspace(1,0,m)[:,None]**1.5
    o=f'dinle2/{ad}.mp3';r=subprocess.run(['ffmpeg','-y','-hide_banner','-f','f32le','-ar','44100','-ac','2','-i','-','-af','ebur128','-f','null','-'],input=y.tobytes(),capture_output=True).stderr.decode();I=float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
    g=10**((-15-I)/20);p=abs(y*g).max();g*=min(1,.97/p) if p>.97 else 1
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','44100','-ac','2','-i','-','-b:a','160k',o],input=(y*g).astype('f4').tobytes());return ad,k,B[k]['t'],B[k]['u'],B[k]['li'],round(len(y)/44100,1)
L=[(f'{a}-{j}',k) for a,v in G for j,k in enumerate(v.split(),1)]
with cf.ThreadPoolExecutor(4) as ex:R=list(ex.map(bir,L))
json.dump(R,open('dinle2.json','w'),ensure_ascii=False)
for r in R:print(*r,sep=' | ')
