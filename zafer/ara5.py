import re,subprocess,json,concurrent.futures as cf,html
Lc="license%3A%28%22Attribution%22+OR+%22Creative+Commons+0%22%29"
J=[('SilverIllusionist',q) for q in "victory|mission complete|level up|fanfare|jingle|sting|pirate|arabian|desert|ninja|war|drums|choir|bells|celebration|win|triumph|march|epic|quest".split('|')]
J+=[('TommasoMotteran',q) for q in "stinger|victory|orchestral|level up|fantasy|viking|japanese|arabian|pirate|epic|success".split('|')]
J+=[('Qvantor',q) for q in "fanfare|level|reward|win|complete".split('|')]+[('qubodup',q) for q in "fanfare|victory|win".split('|')]+[('Fupicat','win'),('CogFireStudios','victory'),('colorsCrimsonTea','fanfare'),('LittleRobotSoundFactory','jingle')]
J+=[('',q) for q in "arabian stinger|desert stinger|egyptian stinger|pirate stinger|accordion stinger|viking stinger|asian stinger|samurai|shamisen|taiko stinger|orchestral sting|victory choir|hallelujah|church bells short|tubular bells|war horn drums|battle won|medieval victory|medieval jingle|medieval stinger|rpg victory|quest completed|boss defeat|heroic jingle|brass ending|timpani roll cymbal|orchestra finale|final chord orchestra|cadence orchestra|ta da orchestra|sitar|oud riff|zurna|davul zurna|darbuka roll|turkish music|flamenco ending|mariachi ending|polka ending|steel drum jingle|tavern".split('|')]
def al(a):
    u,q=a;f=(f"username%3A%22{u}%22+" if u else '')+Lc+"+duration%3A%5B2.5+TO+9.5%5D"
    return u,q,subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/search/?q={q.replace(' ','+')}&f={f}"],capture_output=True,text=True).stdout
R={}
with cf.ThreadPoolExecutor(6) as ex:
    for u,q,h in ex.map(al,J):
        for m in re.finditer(r'data-sound-id="(\d+)"(.*?)data-num-downloads="(\d+)"(.*?)(?=data-sound-id|$)',h,re.S):
            g=lambda a:html.unescape((re.search(a+r'="([^"]*)"',m.group(2)) or [0,''])[1])
            if 'NonCommercial' in m.group(4):continue
            x=R.setdefault(m.group(1),dict(t=g('data-title'),u=g('data-username'),d=float(g('data-duration') or 0),dl=int(m.group(3)),mp3=g('data-mp3'),q=[]));x['q'].append(q)
json.dump(R,open('aday5.json','w'),ensure_ascii=False)
E=json.load(open('aday3.json'))|json.load(open('aday4.json'))
kot=re.compile(r'scream|laugh|voice|speech|applause|fail|lose|death|game.?over|\bloop|beep|laser|whoosh|gun|footstep|horror|glitch|robot|door|slash|spell|creature|ambien|impact|swoosh|hit\b|riser',re.I)
for i,x in sorted(R.items(),key=lambda z:(z[1]['u'] not in('SilverIllusionist','TommasoMotteran'),z[1]['u'],z[1]['t'])):
    if i not in E and not kot.search(x['t']):print(i,x['dl'],round(x['d'],1),x['t'][:58],'|',x['u'][:14],'|',x['q'][0][:18])
