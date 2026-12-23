import re,subprocess,json,concurrent.futures as cf,html
Lc="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
J="arabian|arabic|egypt|egyptian|desert|oriental|persian|turkish|ottoman|middle eastern|oud|sitar melody|bellydance|snake charmer|bagpipe|marching band|military band|military march|snare march|parade|bugle|trumpet call|pirate|shanty|sailor|accordion|hornpipe|jig|irish|fiddle|concertina|harmonica ending|ninja|samurai|japanese|koto|shamisen|shakuhachi|chinese|pentatonic|spy|detective|noir|sneaky|pizzicato|war drums|taiko|battle drums|timpani|drum ensemble|percussion ensemble|drum solo ending".split('|')
def al(q):return q,subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/search/?q={q.replace(' ','+')}&f={Lc}+duration%3A%5B3+TO+13%5D&s=num_downloads+desc"],capture_output=True,text=True).stdout
R={}
with cf.ThreadPoolExecutor(6) as ex:
    for q,h in ex.map(al,J):
        for m in re.finditer(r'data-sound-id="(\d+)"(.*?)data-num-downloads="(\d+)"(.*?)(?=data-sound-id|$)',h,re.S):
            g=lambda a:html.unescape((re.search(a+r'="([^"]*)"',m.group(2)) or [0,''])[1])
            if 'NonCommercial' in m.group(4):continue
            x=R.setdefault(m.group(1),dict(t=g('data-title'),u=g('data-username'),d=float(g('data-duration') or 0),dl=int(m.group(3)),mp3=g('data-mp3'),q=[]));x['q'].append(q)
json.dump(R,open('aday6.json','w'),ensure_ascii=False)
E={}
for f in('aday3.json','aday4.json','aday5.json'):E|=json.load(open(f))
kot=re.compile(r'scream|laugh|voice|speech|talk|fail|lose|death|\bloop|\bbpm|\d\d ?bpm|beep|laser|whoosh|gun|footstep|robot|door|slash|spell|creature|ambien|impact|swoosh|\bhit\b|riser|katana|sword|single|sustain|note|[A-G]#?\d|_\d\d\d|water|cannon|kick|clap',re.I)
v='';n=0
for i,x in R.items():
    if i in E or kot.search(x['t']):continue
    if x['q'][0]!=v:v=x['q'][0];print('##',v)
    print(' ',i,x['dl'],round(x['d'],1),x['t'][:50],'|',x['u'][:14])
