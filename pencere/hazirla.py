# tarama kopyası: çevrim içi kapanışındaki pencereleri dışarı açar (yalnız ekran denemesi için)
import re,os,shutil,sys
S='/tmp/claude-0/s/974029130000/scratchpad/';K=S+'pencere/k/'
for f in 'js/oyun.js js/cevrimici.js js/sunucu.js js/rakip.js js/egitim.js css/oyun.css index.html'.split():shutil.copy(S+'kopya/'+f,K+f)
p=K+'js/cevrimici.js';s=open(p,encoding='utf-8').read();a='return api})();';assert s.count(a)==1
T='sonOnay gstOv gOutWarn gBonusShow gLinkOv gNickOv gOff tmOvl triBotAsk tmBotAsk NTF invModal devMsgs vitrinScreen rankScreen statsScreen mastScreen kFx kupaSeason avatarScreen avAsk lvUp nickAsk dlgShow lvLockPop shopAsk setAsk setDone ktDone kiOpen girPlay envScreen profileScreen joinScreen waitScreen waitTeams blkListCard pMod miniProf voteFx showRq resolveDlg fbScreen addFriendScreen friendsScreen createScreen blocked recoveryScreen lobbySend hostLobby showBn kupaShow ME OL SBX WAL LOOK FR SHOP SETS rshell unavailable specE'.split()
var=[t for t in T if re.search(r'(function|const|let|var|,)\s*%s\b'%t,s)]
s=s.replace(a,'window.__T={'+','.join('get %s(){return %s}'%(t,t) for t in var)+'};'+a);open(p,'w',encoding='utf-8').write(s);print(len(var),'açıldı; yok:',[t for t in T if t not in var])
