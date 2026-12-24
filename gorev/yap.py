# sade görevler ekranı: python3 -I yap.py KÖK
import sys,re
K=sys.argv[1]+'/';p=K+'js/oyun.js';s=open(p,encoding='utf-8').read()
i=s.index('function dlShow(){');j=s.index('\nfunction dlToast()',i);old=s[i:j]
AL=re.search(r"AL='(<svg class=\"alv\".*?</svg>)'",old)[1]
yeni='''// iki bölüm: bugünün görevleri ve günlük seri. Seride yalnızca sıradaki ödül gösterilir (kullanıcı kararı: ilk bakışta anlaşılsın)
function dlShow(){if(document.querySelector(".ovl.dl"))return;const o=dlLoad(),T=dlPick(o.d),s=dlStreak(o),e=document.createElement("div"),I={g:"pad",w:"trophy",ok:"help",rg:"flag",dw:"swords"},U=o.l==dlDay(),AL=\''''+AL+'''\',M=n=>`<i class="gvp-m">${n=="alev"?AL:ICO(n)}</i>`,A=(n,z)=>`<strong class="gvp-o">${GC(z||18)}${n}</strong>`,
  nd=T.filter(t=>o.p[t[0]]>=t[1]).length,sr=DLB.find(b=>b[0]>s),h=sr?sr[0]:30;e.className="ovl dl";
 const rows=T.map(t=>{const v=Math.min(o.p[t[0]],t[1]),ok=v>=t[1];return`<div class="gvp-t${ok?" ok":""}">${M(ok?"check":I[t[0]])}<span><b>${t[2]}${ok?"":`<em>${v}/${t[1]}</em>`}</b>${ok?"":`<u class="gvp-b"><s style="transform:scaleX(${(v/t[1]).toFixed(3)})"></s></u>`}</span>${A(10)}</div>`}).join("");
 e.innerHTML=`<div class="gvp"><div class="gvp-h"><b>Görevler</b><button class="b2" aria-label="Kapat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M5 5l14 14M19 5 5 19"/></svg></button></div><div class="gvp-g"><section class="gvp-l"><h4>Bugünün görevleri<small><em id="dlt">${dlLeft()}</em> kaldı</small></h4>${rows}<div class="gvp-a${nd==3?" on":""}"><span>${nd==3?"Hepsi tamam! Yarın yeni görevler gelecek.":"Üçünü de bitir, ek ödül al"}</span>${A("+20")}</div></section><section class="gvp-r"><h4>Günlük seri</h4><div class="gvp-s${s?"":" sf"}">${M("alev")}<b><em>${s}</em> gün</b><p>${U?"Bugünü tamamladın. Yarın yine oyna.":s?"Bugün bir maç oyna, serin bozulmasın.":"Bugün bir maç oyna, serin başlasın."}</p><div class="gvp-y"><span>${sr?`${h} gün üst üste oyna${A(DLR[h],16)}`:"Serinin bütün ödüllerini aldın"}</span><i${h>14?' class="d"':""}>${h>14?`<s style="transform:scaleX(${Math.min(1,s/h).toFixed(3)})"></s>`:Array.from({length:h},(_,i)=>`<u class="${i<s?"f":""}"></u>`).join("")}</i></div></div></section></div></div>`;
'''
k=old.index(' document.body.appendChild(e);');s=s[:i]+yeni+old[k:]+s[j:]
s=s.replace(',DLB=[[3,"Kıvılcım","🔥"],[7,"Alev","🌟"],[14,"Kor","🏅"],[30,"Efsane","👑"]];',',DLB=[[3],[7],[14],[30]];') if s.count('DLB')<=3 else s
open(p,'w',encoding='utf-8').write(s);print('DLB kullanımı',s.count('DLB'))
p=K+'css/oyun.css';L=open(p,encoding='utf-8').read().split('\n')
at=('.gvp-h>small{','.gvp-h>small em{','.gvp-a>i{','.gvp-s>span','.gvp-e{','.gvp-y{','.gvp-y>u','.gvp-n','.gvp-f{','.gvp-s{','.gvp-s .gvp-m{')
o=[];n=0
for l in L:
    if l.startswith(at):n+=1;continue
    if l.startswith('.gvp-g{'):l='.gvp-g{flex:1 1 auto;min-height:0;overflow-y:auto;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(12px,calc(3.6*var(--vh)),20px);padding:clamp(8px,calc(3*var(--vh)),16px) clamp(12px,calc(3.6*var(--vh)),18px) clamp(10px,calc(3.6*var(--vh)),18px)}\n.gvp h4{flex:none;margin:0;display:flex;align-items:baseline;justify-content:space-between;gap:10px;font-size:clamp(14px,calc(3.7*var(--vh)),16px);font-weight:800;line-height:1.25;color:#ffe29a}\n.gvp h4 small{font-size:12px;font-weight:500;color:#cfe0f2}.gvp h4 em{font-style:normal;font-variant-numeric:tabular-nums}'
    if l.startswith('.gvp-a.on{'):l=l.replace('.gvp-a.on>i{display:none}','')
    if l.startswith('.gvp-a>span{'):o.append(l);continue
    if l.startswith('.gvp .gvp-m .alv{'):
        l='''.gvp-s{flex:1 1 auto;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:clamp(8px,calc(2.6*var(--vh)),16px) 14px;border-radius:13px;background:radial-gradient(120% 80% at 50% 0,#7a3214d9,#1a3354e0 72%);border:1.200px solid #ff9d4a77;box-shadow:0 3px 10px #0004,inset 0 1px 0 #ffffff1f}
.gvp-s .gvp-m{width:clamp(40px,calc(15*var(--vh)),66px);height:clamp(40px,calc(15*var(--vh)),66px);color:#fff0c9;background:radial-gradient(circle at 40% 28%,#ffb347,#d4491b 58%,#701c0c);box-shadow:0 0 0 1.500px #ffd38a,0 0 16px #ff7a2a66,0 2px 5px #0007}
.gvp-s>b{margin-top:clamp(3px,calc(1.4*var(--vh)),8px);font-size:clamp(15px,calc(4.2*var(--vh)),19px);font-weight:800;line-height:1.1}.gvp-s>b em{font:800 clamp(24px,calc(8*var(--vh)),36px)/1 FCz,Georgia,serif;font-variant-numeric:lining-nums;color:#ffe9b0}
.gvp-s>p{margin:clamp(2px,calc(1*var(--vh)),5px) 0 0;font-size:clamp(12px,calc(3.2*var(--vh)),13.500px);line-height:1.35;color:#e6eef8;text-wrap:balance}
.gvp-y{align-self:stretch;margin-top:auto;padding-top:clamp(6px,calc(2.4*var(--vh)),12px)}.gvp-y>span{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:clamp(12.500px,calc(3.3*var(--vh)),14px);font-weight:700}
.gvp-y>i{display:flex;gap:4px;margin-top:6px}.gvp-y>i u{flex:1;height:9px;border-radius:9px;background:#04122699;box-shadow:inset 0 1px 2px #0009;text-decoration:none}.gvp-y>i u.f{background:linear-gradient(180deg,#ffe08a,#f08a2c)}
.gvp-y>i.d{height:9px;border-radius:9px;overflow:hidden;background:#04122699;box-shadow:inset 0 1px 2px #0009}.gvp-y>i.d s{display:block;width:100%;border-radius:9px;background:linear-gradient(180deg,#ffe08a,#f08a2c);transform-origin:0 50%}
.gvp .gvp-m .alv{width:62%;height:62%}.gvp .alv .ic2{fill:#d4551b}.gvp-s .alv .ic2{fill:#f08a2c}.gvp-s.sf .alv .ic2{fill:#25405d}'''
    if l.startswith('.gvp .gvp-m .ico{'):l='.gvp .gvp-m .ico{color:inherit!important}'
    if l.startswith('@media(max-height:350px){.gvp-f'):l='@media(max-height:350px){.gvp-g{gap:12px;padding:6px 12px 8px}.gvp-t{padding:4px 9px;gap:8px}.gvp-t>span{gap:4px}.gvp-s{padding:6px 12px}}'
    if l.startswith('@media(max-width:620px){.gvp-h>small'):continue
    o.append(l)
open(p,'w',encoding='utf-8').write('\n'.join(o));print('silinen kural satırı',n)
