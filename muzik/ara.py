import re,subprocess,json,concurrent.futures as cf
Q=["medieval music loop","epic battle music loop","fantasy battle music","strategy game music","medieval game music","adventure music loop","orchestral loop game","epic loop drums strings","ottoman music","war drums music loop","rpg battle music","heroic music loop","castle music","kingdom music"]
L="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
R={}
def al(q):
    return subprocess.run(['curl','-sS','-m','20','-L',f"https://freesound.org/search/?q={q.replace(' ','+')}&f={L}+duration%3A%5B25+TO+240%5D"],capture_output=True,text=True).stdout
with cf.ThreadPoolExecutor(3) as ex:
    for q,h in zip(Q,ex.map(al,Q)):
        n=0
        for m in re.finditer(r'data-sound-id="(\d+)"(.*?)data-num-downloads="(\d+)"(.*?)(?=data-sound-id|$)',h,re.S):
            g=lambda k:(re.search(k+r'="([^"]*)"',m.group(2)) or [0,''])[1]
            li='CC0' if re.search(r'Creative Commons 0|cc0|zero',m.group(4),re.I) else ('BY' if re.search('Attribution',m.group(4)) else '?')
            nc='NC' if 'NonCommercial' in m.group(4) else ''
            R.setdefault(m.group(1),dict(t=g('data-title'),u=g('data-username'),d=float(g('data-duration') or 0),dl=int(m.group(3)),mp3=g('data-mp3'),li=li+nc,q=q));n+=1
        print(q,n)
json.dump(R,open('aday.json','w'))
for k,v in sorted(R.items(),key=lambda x:-x[1]['dl'])[:60]:print(k,v['dl'],round(v['d']),v['li'],v['t'][:60],'|',v['u'])
