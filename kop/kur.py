# izleme satırları eklenmiş kopya: python3 -I kur.py KAYNAK HEDEF
import sys,subprocess,os,shutil
K,H=sys.argv[1:3]
shutil.rmtree(H,ignore_errors=True);os.makedirs(H)
subprocess.run("tar --exclude=./.git --exclude=./node_modules --exclude=./android --exclude=./docs -cf - . | tar -xf - -C '%s'"%H,shell=True,cwd=K,check=True)
p=H+'/js/cevrimici.js';s=open(p,encoding='utf-8').read()
def ed(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
L=lambda ad,x='""':'window.__lg&&__lg("%s",%s);'%(ad,x)
ed('function peerLeft(peer){','function peerLeft(peer){'+L('peerLeft','peer+" slot "+(H&&RS().find(x=>H.slots[x]&&H.slots[x].peer===peer))'))
ed('async function admit(m,d){','async function admit(m,d){'+L('admit','m.peer+" by "+m.by+" gone "+JSON.stringify(H&&H.gone)+" slots "+JSON.stringify(H&&H.slots)'))
ed('function rejoin(c,pw){','function rejoin(c,pw){'+L('rejoin','c+" son "+(Date.now()-RJT)+" ms once"'))
ed('function dropRoom(){','function dropRoom(){'+L('dropRoom'))
ed('function hostGone(){','function hostGone(){'+L('hostGone'))
ed('function migrate(){','function migrate(){'+L('migrate'))
ed('function becomeHost(){','function becomeHost(){'+L('becomeHost'))
ed('async function joinRoom(code,pw,rs){','async function joinRoom(code,pw,rs){'+L('joinRoom','rs'))
ed(' if(d.t=="welcome"){',' if(d.t=="welcome"||d.t=="deny"||d.t=="init"){'+L('gelen','d.t+" slot "+d.slot+" neden "+d.why+" hostPeer "+hostPeer')+'}\n if(d.t=="welcome"){')
ed(' if(d.t=="hb"){if(RV){',' if(d.t=="hb"){'+L('hb','JSON.stringify({by:m.by,me:ME.id,p:m.peer===hostPeer,hu:d.hu,RV:!!RV,g:OL.g,st:OL.st,SESS:!!SESS})')+'if(RV){')
open(p,'w',encoding='utf-8').write(s)
