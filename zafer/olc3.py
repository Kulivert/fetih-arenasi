import json,subprocess,re,os,html,numpy as np,concurrent.futures as cf
R={}
for f in('aday3.json','aday4.json','aday5.json'):R|=json.load(open(f))
W=sorted(set("""330955 855457 855458 803823 572935 26198 99961 507872 878608 505259 690264 456966 270545 607407 609028 626259 521639 741975 741976 741977 741118 741973 741979 879934 844831 415504 621592 706753 879383 859080 521645 878450 878598 665203 26875 615603 812467 812468 812469 588392 588390 677859 672801 668888 438935 410548 456967 521641 505237 172565 120090 58969 453392 162483 871764 877423 448203 587009 868220 885366 883076 44349 32803 328744 404024 665206 336725 878605 878610 456968 688845 524848 524849 536190 625715 582970 400163 878617 878615 878611 851915 854025""".split()))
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
json.dump(B,open('bilgi3.json','w'),ensure_ascii=False,indent=0)
for k,v in B.items():print(k,v['t'][:36],'|',v['u'][:12],'|',','.join(l[:14] for l in v['li']),'| net',v['net'],'son nota',v['son'],'kuyruk',v['kuyruk'],'baş',v['bas50'],'nota',v['nota'],'|',v['ds'][:150])
