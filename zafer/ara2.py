import re,subprocess,json,concurrent.futures as cf,sys
Q=dict(
mehter=["zurna","davul","ottoman","turkish march","turkish","middle eastern battle","oriental orchestra","marching drums brass","zurla tapan","bendir","oriental epic","persian epic"],
nese=["celebration jingle","win jingle","happy jingle","victory jingle","fanfare happy","success jingle music","whistle happy music","folk dance happy"],
canlar=["bells fanfare","glockenspiel victory","celesta magical music","carillon","bells orchestra","magical victory"],
ejder=["choir epic","orchestral choir","epic victory","dragon","choir victory","epic drums choir"],
firtina=["battle victory orchestra","epic trailer","epic short","action orchestra","epic march","storm music"],
deniz=["pirates","shanty","accordion jig","fiddle jig","hurdy gurdy","sea music adventure","celtic tavern"],
golge=["stealth","ninja","mystery jingle","suspense strings","pizzicato","koto","shakuhachi"],
col=["oud","arabic music","darbuka","ney flute","arabian orchestra","qanun","persian music"],
savas=["taiko","battle horn drums","war horn drums","epic drums","marching war drums","cinematic drums","roman march"],
anka=["triumphant","glorious orchestra","uplifting orchestral","inspirational cinematic","epic ending","choir uplifting"])
L="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
def al(kq):
    k,q=kq;r=subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/search/?q={q.replace(' ','+')}&f={L}+duration%3A%5B4+TO+300%5D"],capture_output=True,text=True).stdout;return k,q,r
R={}
with cf.ThreadPoolExecutor(4) as ex:
    for k,q,h in ex.map(al,[(k,q) for k,l in Q.items() for q in l]):
        n=0
        for m in re.finditer(r'data-sound-id="(\d+)"(.*?)data-num-downloads="(\d+)"(.*?)(?=data-sound-id|$)',h,re.S):
            g=lambda a:(re.search(a+r'="([^"]*)"',m.group(2)) or [0,''])[1]
            li='CC0' if re.search(r'Creative Commons 0|cc0|zero',m.group(4),re.I) else('BY' if 'Attribution' in m.group(4) else '?')
            if 'NonCommercial' in m.group(4):continue
            x=R.setdefault(k,{}).setdefault(m.group(1),dict(t=g('data-title'),u=g('data-username'),d=float(g('data-duration') or 0),dl=int(m.group(3)),mp3=g('data-mp3'),li=li,q=[]));x['q'].append(q);n+=1
        if not n:print('BOŞ',k,q,len(h))
json.dump(R,open('aday2.json','w'))
for k,v in R.items():
    print('##',k,len(v))
    for i,x in sorted(v.items(),key=lambda z:-(len(z[1]['q'])*400+z[1]['dl']))[:22]:print(' ',i,x['dl'],round(x['d'],1),x['li'],x['t'][:58],'|',x['u'])
