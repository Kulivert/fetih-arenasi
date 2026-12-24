# maç içi üst satır yaması: python3 -I yama.py KÖK
import sys,re
K=sys.argv[1]+'/';D='/tmp/claude-0/s/974029130000/scratchpad/hud/';A=lambda p:open(p,encoding='utf-8').read()
def yaz(p,s):open(p,'w',encoding='utf-8').write(s)
s=A(K+'css/oyun.css')
def sil(a,b=''):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
def arasi(a,b,n=''):   # a ile başlayan, b'den hemen önce biten parça
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+n+s[j:]
arasi('#top{display:flex;gap:6px}#bar{flex:1;','\n');s=s.replace('\n\n','\n')
arasi('.sc{position:relative;flex:1;display:flex;align-items:center;gap:10px;padding:5px 12px;','\n')
sil('#go{border:0;border-radius:8px;background:var(--p0);color:#fff;font-weight:700;padding:0 12px;font-size:13px}')
arasi('.sc.act{box-shadow:0 0 0 2px #fff,0 0 22px var(--c)}','\n')
sil('#top{position:relative}body.endd #top{z-index:13}','body.endd #top{z-index:13}')
sil('#top{position:relative;z-index:7}\n')
arasi('.sc i.tm2{width:auto;height:auto;border-radius:0;','.cfb.mpb{width:min(620px')
arasi('.sc:not(:has(.tm2)){min-width:0}','\n')
arasi('.scu{font-style:normal;font-size:10.5px;','\n')
arasi('.sc[data-un]:not([data-un=""])>span:not(.kt){display:grid;','\n')
arasi('@media(max-width:779px){.sc[data-un]:not([data-un=""])>span:not(.kt){display:block}.sc.hk{isolation:isolate}','\n')
sil('.sc.hk>.kt{--px:100%;-webkit-mask:linear-gradient(90deg,#0000 22%,#000c 70%);mask:linear-gradient(90deg,#0000 22%,#000c 70%)}.sc.hk b,.sc.hk small{text-shadow:0 1px 3px #000c}')
sil('#top,#ord{transition:opacity .25s}','#ord{transition:opacity .25s}')
s=s.rstrip('\n')+'\n'+A(D+'hud.css');yaz(K+'css/oyun.css',s)
h=A(K+'index.html');a='<button id="go">☰ Menü</button>';assert h.count(a)==1
h=h.replace(a,'<button id="go" aria-label="Menü"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round" aria-hidden="true"><path d="M4.500 6.500h15M4.500 12h15M4.500 17.500h15"/></svg></button>');yaz(K+'index.html',h)
p=K+'js/oyun.js';s=A(p)
sil('<span><small>${n}</small><b>${SH[k]}</b></span></div>`).join("")}','<span><small>${n}</small><b>${SH[k]}</b></span><s class="scw"></s><s class="sco"></s></div>`).join("")}')
sil('[...$("bar").children].forEach(e=>e.classList.toggle("act",ph!="over"&&+e.dataset.k===turn));','{const P=OWN().map(SC),m=Math.max(...P),l=ph=="war"&&P.filter(x=>x===m).length==1?P.indexOf(m):-1;[...$("bar").children].forEach(e=>{const k=+e.dataset.k;e.classList.toggle("act",ph!="over"&&k===turn);e.classList.toggle("lid",k===l);e.classList.toggle("out",!!elim[k])})}')
yaz(p,s)
p=K+'js/cevrimici.js';s=A(p)
sil('width:34px;height:34px;border-radius:11px;border:1.5px solid #ffffff55;background:linear-gradient(180deg,#1d3550ee,#0c1b2dee);color:#ffd54a;display:none;align-items:center;justify-content:center;box-shadow:0 3px 8px #0007;padding:0;margin:0}#chb.on{display:flex}#chb svg{width:20px;height:20px;',
 'width:max(31px,calc(34*var(--tu)));height:max(31px,calc(34*var(--tu)));border-radius:50%;border:0;background:linear-gradient(180deg,#24507f,#0b1f3b);color:#ffe6a6;display:none;align-items:center;justify-content:center;box-shadow:0 0 0 1.4px #e3b75c,0 0 0 2.6px #38210a,0 3px 8px #0008;padding:0;margin:0}#chb.on{display:flex}#chb svg{width:58%;height:58%;')
sil('x=Math.round(Math.max(4,r.right-42)),y=Math.round(r.top+r.height/2-17);','z=b.offsetWidth||34,x=Math.round(Math.max(4,r.right-z-r.height*.16)),y=Math.round(r.top+(r.height-z)/2);')
yaz(p,s);print('üst satır yaması tamam')
