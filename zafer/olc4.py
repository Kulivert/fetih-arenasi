import json,subprocess,re,os,html,numpy as np,concurrent.futures as cf
R={}
for f in('aday3.json','aday4.json','aday5.json','aday6.json'):R|=json.load(open(f))
W=sorted(set("""145415 145451 145450 90057 669533 422548 638362 256665 342364 475246 26197 518418 108248 202245 216657 641690 513976 131308 119636 34135 249896 316789 612609 506016 59591""".split()))
print([w for w in W if w not in R])
def bir(k):
    v=R.get(k)
    if not v:return
    f=f'on3/{k}.mp3'
    if not os.path.exists(f):subprocess.run(['curl','-sS','-m','40','-o',f,v['mp3'].replace('-lq','-hq')])
    h=subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/s/{k}/"],capture_output=True,text=True).stdout
    li=sorted(set(re.findall(r'creativecommons\.org/((?:licenses|publicdomain)/[^"\s<>]+)',h)))
    ds=re.search(r'id="soundDescriptionSection"[^>]*>(.*?)</div>',h,re.S);ds=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',ds[1]))).strip() if ds else ''
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar','22050','-ac','1','-'],capture_output=True).stdout,'f4')
    n=len(x)//220;e=np.sqrt((x[:n*220].reshape(n,220)**2).mean(1)+1e-12);db=20*np.log10(e/e.max())
    a=np.where(db>-40)[0];s,t=a[0]/100,(a[-1]+1)/100
    d=np.maximum(0,np.diff(np.convolve(e,np.ones(3)/3,'same'),prepend=0));on=[i for i in range(3,n-3) if d[i]>d.mean()+1.2*d.std() and d[i]==d[max(0,i-6):i+7].max()]
    son=on[-1]/100 if on else 0
    return k,dict(v,li=li,ds=ds[:300],bas=s,bit=t,net=round(t-s,1),son=round(t-son,1),kuyruk=round(float(db[-8:].mean())),bas50=round(float(db[a[0]:a[0]+25].max())),nota=len(on))
with cf.ThreadPoolExecutor(6) as ex:B=dict(x for x in ex.map(bir,W) if x)
json.dump(B,open('bilgi4.json','w'),ensure_ascii=False,indent=0)
for k,v in B.items():print(k,v['t'][:36],'|',v['u'][:12],'|',','.join(l[:14] for l in v['li']),'| net',v['net'],'son nota',v['son'],'kuyruk',v['kuyruk'],'baş',v['bas50'],'nota',v['nota'],'|',v['ds'][:150])
