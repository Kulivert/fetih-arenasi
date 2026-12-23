import re,subprocess,json,concurrent.futures as cf,sys
Q=dict(
mehter=["ottoman march","turkish military band","mehter","zurna davul","turkish drums zurna","janissary","turkish folk music","middle eastern war drums"],
epik=["epic victory fanfare","orchestral victory","brass fanfare triumph","epic orchestral win","heroic fanfare orchestra","victory theme orchestra"],
nese=["happy victory jingle","cheerful win music","joyful celebration music","happy ukulele jingle","level complete happy music","upbeat celebration jingle"],
canlar=["victory bells music","church bells celebration","tubular bells music","bells triumphant orchestra","winter bells music","christmas orchestral bells"],
ejder=["epic choir drums","dark epic choir","dragon music","epic orchestral choir hit","boss victory music","dark fantasy music"],
firtina=["thunder epic music","storm orchestral music","fast epic strings","epic action music","dramatic strings staccato","epic percussion trailer"],
deniz=["pirate music","sea shanty","pirate victory","sailor accordion music","pirate adventure orchestra","irish jig celebration"],
golge=["mystery stealth music","ninja music","dark mysterious music","spy music short","night stealth theme","mysterious pizzicato"],
col=["arabian music","desert music oud","darbuka rhythm","egyptian music","middle eastern music","oriental percussion music"],
savas=["war drums","taiko drums epic","battle drums horn","gladiator music","viking drums horn","tribal war drums"],
anka=["epic rising orchestral","uplifting orchestral ending","rebirth cinematic music","triumphant orchestral ending","ethereal choir uplifting","cinematic hopeful orchestra"])
L="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
def al(kq):
    k,q=kq;r=subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/search/?q={q.replace(' ','+')}&f={L}+duration%3A%5B4+TO+150%5D"],capture_output=True,text=True).stdout;return k,q,r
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
json.dump(R,open('aday.json','w'))
for k,v in R.items():
    print('##',k,len(v))
    for i,x in sorted(v.items(),key=lambda z:-(len(z[1]['q'])*400+z[1]['dl']))[:26]:print(' ',i,x['dl'],round(x['d'],1),x['li'],x['t'][:58],'|',x['u'])
