import json,subprocess,re,concurrent.futures as cf
R=json.load(open('aday.json'));A="250856 416632 646460 511311 723857 755409 770059 683261 321220 399034 815470 611182 561391 324923 648491 611603".split()
def bir(k):
    v=R[k];f=f'on/{k}.mp3'
    subprocess.run(['curl','-sS','-m','200','-o',f,v['mp3']])
    h=subprocess.run(['curl','-sS','-m','25','-L',f"https://freesound.org/s/{k}/"],capture_output=True,text=True).stdout
    li=re.findall(r'creativecommons\.org/(?:licenses|publicdomain)/[^"\s<>]+',h)
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',e);L=re.findall(r'LRA:\s+([\d.]+) LU',e)
    return k,v['t'][:40],v['u'],round(v['d'],1),sorted(set(li)),'I',I[-1:],'LRA',L[-1:]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(bir,A):print(*r,flush=True)
