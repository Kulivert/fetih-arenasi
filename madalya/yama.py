# zafer müziği plakları yaması (menü yamasından sonra): python3 -I yama.py KÖK
import sys,os,json,base64
K=sys.argv[1]+'/';D='/tmp/claude-0/s/974029130000/scratchpad/madalya/';A=lambda p:open(p,encoding='utf-8').read()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
def deg(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:100]);return s.replace(a,b)
B={f[:-5]:base64.b64encode(open(D+'cik/'+f,'rb').read()).decode() for f in sorted(os.listdir(D+'cik')) if f.endswith('.webp')};assert len(B)==12
yaz(K+'data/plak.js','// zafer müziği plakları (webp, 168 px): tools/plak ile çizildi. Siluetler game-icons.net (CC BY 3.0)\nFA_D.plak='+json.dumps(B,separators=(',',':'))+';\n')
h=A(K+'index.html');h=deg(h,'window.FA_SRC={','window.FA_SRC={"plak":"data/plak.js?v=0000000000",');yaz(K+'index.html',h)
c=A(K+'js/cevrimici.js')
c=deg(c,'fxIc=id=>FXV[id]?','''fxIc=id=>/^mu_/.test(id)?muIc(id):FXV[id]?''')
i=c.index('const FXI={fx_dalga')
c=c[:i]+'''// zafer müzikleri altın plak olarak çizilir (data/plak.js mağaza ya da envanter ilk açılınca yüklenir)
const muSrc=id=>{const D=FA_D.plak;if(D)return"data:image/webp;base64,"+(D[id]||D.mu_klasik);window.FA_get("plak",()=>document.querySelectorAll(".plk img:not([src])").forEach(e=>{e.src=muSrc(e.dataset.m)}));return""},
 muIc=id=>{const s=muSrc(id);return`<span class="spv plk"><img alt="" data-m="${id}"${s?` src="${s}"`:""}></span>`},
 // çalarken plak nabız gibi atar
 muCal=id=>{document.querySelectorAll(".plk.cal").forEach(e=>e.classList.remove("cal"));clearTimeout(muCal.t);document.querySelectorAll(`.sit[data-id="${id}"] .plk`).forEach(e=>e.classList.add("cal"));muCal.t=setTimeout(()=>document.querySelectorAll(".plk.cal").forEach(e=>e.classList.remove("cal")),5200)};
'''+c[i:]
c=deg(c,'if(id=="mu_klasik"?!vicRec("zafer"):!vicPlay(id))toast(mute?"Ses kapalı":"Ses henüz hazır değil")','if(id=="mu_klasik"?!vicRec("zafer"):!vicPlay(id))toast(mute?"Ses kapalı":"Ses henüz hazır değil");else muCal(id)')
# eski düz çizimler kalkar
import re
n0=len(c);c,n=re.subn(r',?\s*"?mu_[a-z]+"?\s*:\s*"<(?:[^"\\]|\\.)*"','',c);print('kaldırılan eski çizim:',n,n0-len(c),'bayt')
yaz(K+'js/cevrimici.js',c)
s=A(K+'css/oyun.css');yaz(K+'css/oyun.css',s.rstrip('\n')+'\n'+'''/* zafer müziği plakları */
.spv.plk{position:relative}.plk img{display:block;width:56px;height:56px;filter:drop-shadow(0 2px 4px #0008)}.plk img:not([src]){visibility:hidden}.plk.cal img{animation:plkN .42s ease-in-out infinite alternate}.plk::after{content:"";position:absolute;left:50%;top:50%;width:56px;height:56px;margin:-28px 0 0 -28px;box-sizing:border-box;border-radius:50%;border:2px solid #ffd679;opacity:0}.plk.cal::after{animation:plkH .84s ease-out infinite}
@keyframes plkN{from{transform:scale(1)}to{transform:scale(1.07)}}@keyframes plkH{from{opacity:.9;transform:scale(1)}to{opacity:0;transform:scale(1.5)}}
''')
p=K+'js/cevrimici.js';s=open(p,encoding='utf-8').read()
for a,b in[(' draw();await Promise.all([walLoad(true),catLoad()',' const ort=()=>{const o=menu().querySelector(".stb.on");if(o&&o.scrollIntoView)o.scrollIntoView({block:"nearest",inline:"center"})};\n draw();ort();await Promise.all([walLoad(true),catLoad()'),
 ('if(au&&CAT&&tab=="jk")tab="on";draw(true);','if(au&&CAT&&tab=="jk")tab="on";draw(true);if(!au)ort();')]:
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
print('plak yaması tamam')
