import re,subprocess,json,concurrent.futures as cf,html
U="Qvantor TommasoMotteran SilverIllusionist Victor_Natas xkeril FunWithSound colorsCrimsonTea joshuaempyre MLaudio Sheyvan marlocarlo LittleRobotSoundFactory mokasza JoanStar zenosounds el_boss Beetlemuse".split()
L="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
def al(a):
    u,p=a;return u,subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/search/?q=&f=username%3A%22{u}%22+{L}+duration%3A%5B2.5+TO+14%5D&page={p}"],capture_output=True,text=True).stdout
R={}
with cf.ThreadPoolExecutor(6) as ex:
    for u,h in ex.map(al,[(u,p) for u in U for p in(1,2)]):
        for m in re.finditer(r'data-sound-id="(\d+)"(.*?)data-num-downloads="(\d+)"(.*?)(?=data-sound-id|$)',h,re.S):
            g=lambda a:html.unescape((re.search(a+r'="([^"]*)"',m.group(2)) or [0,''])[1])
            if 'NonCommercial' in m.group(4):continue
            R[m.group(1)]=dict(t=g('data-title'),u=g('data-username'),d=float(g('data-duration') or 0),dl=int(m.group(3)),mp3=g('data-mp3'),q=['seri:'+u])
json.dump(R,open('aday4.json','w'),ensure_ascii=False)
for i,x in sorted(R.items(),key=lambda z:(z[1]['u'],z[1]['t'])):print(i,x['dl'],round(x['d'],1),x['t'][:62],'|',x['u'][:14])
