import json,subprocess,re,os,html,concurrent.futures as cf,sys
R={}
for f in('aday.json','aday2.json'):
    for k,v in json.load(open(f)).items():
        for i,x in v.items():R.setdefault(i,x)
G=dict(mehter="331025 316790 202506 568857 161712 545155 401297 186703 222988",epik="404025 468924 505426 592099 317071 842351",nese="270402 688273 830500 270545 521949 819225 478988",canlar="477596 477594 477595 477591 477592 879383 706753",ejder="492563 492554 398067 521781 741118",firtina="474993 496378 575930 382250 643627 685390 255696",deniz="449939 828431 828462 321024 516076 385876",golge="508144 401192 748408 431330 504986 508714 554680",col="511198 353544 510745 545155 433021 690455 128355",savas="173318 209546 530581 491278 459561 632099 341743",anka="120091 492569 569780 704399 663668 719374 568867 622091 689177")
W=sorted({i for v in G.values() for i in v.split()});print(len(W),[i for i in W if i not in R])
def bir(k):
    v=R[k];f=f'on/{k}.mp3'
    if not os.path.exists(f):subprocess.run(['curl','-sS','-m','60','-o',f,v['mp3'].replace('-lq','-hq')])
    h=subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/s/{k}/"],capture_output=True,text=True).stdout
    li=sorted(set(re.findall(r'creativecommons\.org/((?:licenses|publicdomain)/[^"\s<>]+)',h)))
    ds=re.search(r'id="soundDescriptionSection"[^>]*>(.*?)</div>',h,re.S);ds=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',ds[1])))[:260] if ds else ''
    tg=re.findall(r'/browse/tags/([^/"]+)/',h)[:14]
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',e);return k,dict(t=v['t'],u=v['u'],d=v['d'],dl=v['dl'],li=li,ds=ds,tg=tg,I=I[-1] if I else None)
B={}
with cf.ThreadPoolExecutor(5) as ex:
    for k,b in ex.map(bir,[i for i in W if i in R]):B[k]=b
json.dump(B,open('bilgi.json','w'))
for g,v in G.items():
    print('##',g)
    for i in v.split():
        b=B.get(i)
        if b:print(' ',i,b['t'][:44],'|',b['u'],'|',round(b['d'],1),b['li'],b['I'],'|',' '.join(b['tg'])[:120],'|',b['ds'][:170])
