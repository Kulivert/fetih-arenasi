# kısa, başı sonu belli zafer parçaları (2,5–9 sn)
import re,subprocess,json,concurrent.futures as cf
Q=dict(
mehter=["turkish fanfare","arabic fanfare","oriental victory","middle eastern jingle","ottoman","zurna","oriental jingle","arabic win","march fanfare drums","military fanfare","royal fanfare drums","turkish win"],
nese=["happy win jingle","victory jingle","level complete","success fanfare","win fanfare","cheerful jingle","happy ending jingle","ukulele jingle","celebration jingle","win music"],
canlar=["bells jingle win","bell fanfare","magical success","chimes victory","glockenspiel jingle","celesta jingle","bells success music","harp victory","fairy win jingle"],
ejder=["epic choir stinger","choir victory","boss defeated","choir ending","epic win choir","dark victory","dragon fanfare","choir fanfare"],
firtina=["epic stinger","cinematic ending","battle victory","orchestral stinger","dramatic ending music","strings ending","trailer ending","orchestra hit ending"],
deniz=["pirate jingle","accordion jingle","accordion ending","fiddle ending","irish jingle","pirate win","folk ending","adventure jingle","sea shanty ending","celtic jingle"],
golge=["ninja jingle","mystery stinger","mystery jingle","spy jingle","suspense ending","stealth win","japanese jingle","koto jingle","asian win","dark jingle"],
col=["arabic jingle","egyptian jingle","desert jingle","oud melody short","arabian win","oriental ending","egypt fanfare","sitar jingle","darbuka ending"],
savas=["war drums ending","drum fanfare","taiko ending","drums victory","tribal win","percussion ending","viking victory","timpani fanfare","snare drum roll fanfare","horn victory"],
anka=["triumphant ending","rising victory","orchestral victory","level up orchestral","glorious fanfare","epic success","orchestral win","orchestral jingle","heroic ending","quest complete"],
genel=["victory","fanfare","victory cue","win jingle orchestra","victory stinger","game win music","you win","triumph","orchestral ending","achievement music"])
L="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
def al(kqp):
    k,q,p=kqp;r=subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/search/?q={q.replace(' ','+')}&f={L}+duration%3A%5B2.5+TO+9%5D&page={p}"],capture_output=True,text=True).stdout;return k,q,r
R={};bos=0
with cf.ThreadPoolExecutor(5) as ex:
    for k,q,h in ex.map(al,[(k,q,p) for k,l in Q.items() for q in l for p in((1,2) if k=='genel' else(1,))]):
        n=0
        for m in re.finditer(r'data-sound-id="(\d+)"(.*?)data-num-downloads="(\d+)"(.*?)(?=data-sound-id|$)',h,re.S):
            g=lambda a:(re.search(a+r'="([^"]*)"',m.group(2)) or [0,''])[1]
            if 'NonCommercial' in m.group(4):continue
            x=R.setdefault(m.group(1),dict(t=g('data-title'),u=g('data-username'),d=float(g('data-duration') or 0),dl=int(m.group(3)),mp3=g('data-mp3'),q=[]));x['q'].append(k+':'+q);n+=1
        bos+=not n
json.dump(R,open('aday3.json','w'),ensure_ascii=False)
print(len(R),'aday, boş sorgu',bos)
