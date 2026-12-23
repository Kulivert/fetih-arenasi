const VTG=[["Zafer",["ilk_zafer","g10","g50","g100"]],["Savaş",["ilk_oyun","o25","o100"]],["Seri",["seri3","seri5"]],["Ligler",["bronz","gumus","altin","elmas","efsane"]]];
const VSZ=["sezon_sampiyon","sezon_top3","sezon_top10","sezon_katilim"];
const VLK='<svg class="vlk" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10V8a5 5 0 0 1 10 0v2" fill="none" stroke="currentColor" stroke-width="2.4"/><rect x="5" y="10" width="14" height="10" rx="2.5" fill="currentColor"/></svg>';
// Rozet ilerlemesi: [değer, hedef, birim]; sezon rozetlerinde yoktur
const vPrg=(k,c)=>{const n=(BD[k]||["","","",""])[3];if(k=="ilk_oyun")return[c.games,1,"maç"];if(k=="ilk_zafer")return[c.wins,1,"galibiyet"];if(k[0]=="g"&&n.startsWith("t:"))return[c.wins,+n.slice(2),"galibiyet"];if(k[0]=="o"&&n.startsWith("t:"))return[c.games,+n.slice(2),"maç"];if(k=="seri3"||k=="seri5")return[c.best_streak,+k.slice(4),"galibiyet"];const t=TIERS.find(x=>x[0]==k);return t?[c.best_cups,t[2],"kupa",1000]:null};
const vRat=(k,c)=>{const p=vPrg(k,c);if(!p)return 0;const b=p[3]||0;return Math.max(0,Math.min(1,((+p[0]||0)-b)/(p[1]-b)))};
const vBar=r=>`<i class="vbr"><i style="transform:scaleX(${r.toFixed(3)})"></i></i>`;
async function vitrinScreen(u,ctx){
 shell("Kupa Vitrini","Yükleniyor…","");
 if(u){if(!(await frAuth()))return}
 else{let s0=null;const sb=SBX();try{s0=sb&&await sb.session()}catch(e){__ce(e)}if(!s0){if(!(await frAuth()))return;try{s0=await SBX().session()}catch(e){__ce(e)}}if(s0)MEID=s0.user.id}
 try{await looksLoad([u||ME_ID()].filter(Boolean))}catch(e){__ce(e)}
 const bk=()=>ctx=="rf"?rankScreen("f","fr"):ctx=="rg"?rankScreen("g",null):ctx=="fr"?friendsScreen(null):ctx=="pf"?profileScreen():back();
 let c;try{c=u?await SBX().playerCard(u):await SBX().myStats()}catch(e){return kFail(e,bk)}
 if(!c)return kFail("Oyuncu bulunamadı.",bk);if(!u)kCache(c);
 const oth=!!u&&u!==ME_ID(),bg=c.badges||[],have=new Set(bg.filter(x=>!x.season).map(x=>x.code)),ss=bg.filter(x=>x.season>0);
 const ti=Math.max(0,TIERS.findIndex(t=>t[0]==c.tier)),nx=TIERS[ti+1],cur=TIERS[ti];
 const pg=nx?Math.max(0,Math.min(1,(c.cups-cur[2])/(nx[2]-cur[2]))):1,wr=c.games?Math.round(c.wins/c.games*100):0;
 const all=VTG.flatMap(g=>g[1]),own=all.filter(k=>have.has(k)).length,got=t=>t==0||t<=ti||have.has(TIERS[t][0])||c.best_cups>=TIERS[t][2];
 const goal=all.filter(k=>!have.has(k)).sort((a,b)=>vRat(b,c)-vRat(a,c))[0]||null;
 // son girişten beri kazanılan rozetler "Yeni" etiketi alır (yalnızca bu cihazda tutulur)
 let fresh=new Set();if(!oth){try{const k="fa_vsn_"+ME_ID(),o=JSON.parse(localStorage.getItem(k)||"null"),now=[...have,...ss.map(x=>x.code+x.season)];if(o)fresh=new Set(now.filter(x=>!o.includes(x)));localStorage.setItem(k,JSON.stringify(now))}catch(e){__ce(e)}}
 const calm=matchMedia("(prefers-reduced-motion:reduce)").matches||document.body.classList.contains("lite2");
 const num=n=>n==null?"–":Number(n).toLocaleString("tr-TR");
 const b=shell("Kupa Vitrini","",`<div class="vx"><div class="vxh"><span></span><div class="vxt" role="tablist"><button type="button" role="tab" data-t="lig">Lig</button><button type="button" role="tab" data-t="roz">Rozetler<em>${own}/${all.length}</em></button><button type="button" role="tab" data-t="sez">Sezon</button></div><div class="vxe">${oth?'<button type="button" class="vxm">Bildir / Engelle</button>':""}</div></div><div class="vxb"></div></div>${btn("‹","Geri")}`);
 b.parentNode.classList.add("wd");wire(b,[bk]);
 const X=b.querySelector(".vxb"),R=()=>rankScreen(u?"g":"f",ctx=="pf"?"pf":null);
 {const m=b.querySelector(".vxm");if(m)m.onclick=()=>{sfx("tikla");window.pMod(u,c.nick)}}
 const who=`<div class="vwo">${avH(LOOK[u||ME_ID()]||(oth?null:lkSelf()),38,c.nick)}<div><b>${esc(c.nick)}</b><small>${tierName(c.tier)} Lig</small></div></div>`;
 const tabs={
 lig(){
  X.innerHTML=`<div class="vlg"><div class="vli">${who}<div class="vcu"><b id="vcn">${num(c.cups)}</b><small>kupa</small></div>${vBar(pg)}<small class="vnx">${nx?`${nx[1]} Lig için <b>${num(Math.max(0,nx[2]-c.cups))}</b> kupa kaldı`:"En üst ligdesin"}</small><button type="button" class="vrk"><span>${c.rank?`<b>${num(c.rank)}.</b> sıradasın`:"Sıralama"}</span></button></div><div class="vst"><i class="vry"></i><i class="vgw"></i><div class="vtp"></div><i class="vpd"></i><div class="vcs"></div></div><div class="vlr"><div class="vtl"><div class="vwr"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="27"/><circle cx="32" cy="32" r="27" pathLength="100" stroke-dasharray="${wr} 100" transform="rotate(-90 32 32)"${wr?"":' style="opacity:0"'}/></svg><b>%${wr}</b><small>Kazanma</small></div><div><b>${num(c.games)}</b><small>Maç</small></div><div><b>${num(c.wins)}</b><small>Galibiyet</small></div><div><b>${num(c.best_streak)}</b><small>En iyi seri</small></div><div><b>${num(c.best_cups)}</b><small>En yüksek kupa</small></div></div>${goal&&!oth?`<button type="button" class="vgo"><span class="vgi">${medSvg(goal)}</span><span class="vgt"><small>Sıradaki rozet</small><b>${BD[goal][0]}</b>${vBar(vRat(goal,c))}</span></button>`:""}</div><div class="vpt"><i class="vln"><i style="transform:scaleX(${((ti+(nx?pg:0))/(TIERS.length-1)).toFixed(3)})"></i></i>${TIERS.map((t,i)=>`<button type="button" data-i="${i}" class="${i==ti?"cur ":""}${got(i)?"":"lk"}" aria-label="${t[1]} Lig"><span>${cupSvg(t[0])}${got(i)?"":VLK}</span><b>${t[1]}</b><small>${i?num(t[2]):"Başlangıç"}</small></button>`).join("")}</div></div>`;
  if(oth){const e=X.querySelector(".vnx");if(!nx)e.textContent="En üst ligde";const r=X.querySelector(".vrk span");if(c.rank)r.innerHTML=`<b>${num(c.rank)}.</b> sırada`}
  const st=X.querySelector(".vst"),show=(i,an)=>{const t=TIERS[i],ok=got(i),p=PAL[t[0]];st.style.setProperty("--c1",p[0]);st.style.setProperty("--c2",p[1]);st.classList.toggle("lk",!ok);X.querySelectorAll(".vpt button").forEach((x,j)=>x.classList.toggle("on",j==i));
   st.querySelector(".vtp").innerHTML=`<div class="${an?"vpo":""}">${cupSvg(t[0])}${ok?"":VLK}</div>`;
   st.querySelector(".vcs").innerHTML=`<b>${t[1]} Lig</b><small>${i==ti?(oth?"Şu anki ligi":"Şu anki ligin"):ok?"Kazanıldı":oth?num(t[2])+" kupa":num(t[2]-c.cups)+" kupa kaldı"}</small>`};
  show(ti,true);
  X.querySelectorAll(".vpt button").forEach(x=>x.onclick=()=>{sfx("tikla");show(+x.dataset.i,true)});
  X.querySelector(".vrk").onclick=()=>{sfx("tikla");R()};
  {const g=X.querySelector(".vgo");if(g)g.onclick=()=>{sfx("tikla");open("roz",goal)}}
  if(!calm&&!tabs.cnt&&c.cups>0){tabs.cnt=1;const e=X.querySelector("#vcn"),t0=performance.now(),f=t=>{if(!e.isConnected)return;const k=Math.min(1,(t-t0)/800);setTxt(e,num(Math.round(c.cups*(1-Math.pow(1-k,3)))));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
 },
 roz(sel){
  sel=sel||[...fresh].find(k=>BD[k]&&all.includes(k))||(oth?all.find(k=>have.has(k)):goal)||all[0];
  X.innerHTML=`<div class="vrz"><div class="vdt"></div><div class="vsh">${VTG.map(([n,l])=>`<section><h4>${n}<em>${l.filter(k=>have.has(k)).length}/${l.length}</em></h4><div class="vrw">${l.map(k=>{const ok=have.has(k);return`<button type="button" data-k="${k}" class="${ok?"":"lk"}"><span>${medSvg(k)}${ok?"":VLK}${fresh.has(k)?'<em class="vyn">Yeni</em>':""}</span><b>${BD[k][0]}</b>${ok?"":vBar(vRat(k,c))}</button>`}).join("")}</div></section>`).join("")}</div></div>`;
  const D=X.querySelector(".vdt"),show=k=>{const d=BD[k],ok=have.has(k),p=vPrg(k,c),pl=PAL[d[2]];D.style.setProperty("--c1",pl[0]);D.style.setProperty("--c2",pl[1]);D.classList.toggle("lk",!ok);X.querySelectorAll(".vrw button").forEach(x=>x.classList.toggle("on",x.dataset.k==k));
   D.innerHTML=`<i class="vgw"></i><div class="vpo">${medSvg(k)}${ok?"":VLK}</div><b>${d[0]}</b><p>${d[1]}</p>${ok?'<span class="vok">Kazanıldı</span>':p?`${vBar(vRat(k,c))}<small>${num(Math.min(p[0]||0,p[1]))} / ${num(p[1])} ${p[2]}</small>`:""}`};
  show(sel);X.querySelectorAll(".vrw button").forEach(x=>x.onclick=()=>{sfx("tikla");show(x.dataset.k)});
  const o=X.querySelector(".vrw .on"),h=X.querySelector(".vsh");if(o&&o.offsetTop+o.offsetHeight>h.clientHeight)h.scrollTop=o.closest("section").offsetTop-6
 },
 sez(){
  const r=+c.rank||0,q=!c.games?-1:r==1?0:r&&r<=3?1:r&&r<=10?2:3,past=[...new Set(ss.map(x=>x.season))].sort((a,b)=>b-a);
  X.innerHTML=`<div class="vsz"><div class="vsn"><small>Devam eden</small><b>Sezon ${esc(c.season)}</b><div class="vcd">${kLeft(c.season_end,c.now)}<small>kaldı</small></div><p>${oth?(r?`${num(r)}. sırada`:"Henüz sıralamada değil"):q<0?"Katılmak için bir online maç oyna":r?`${num(r)}. sıradasın`:"Henüz sıralamada değilsin"}</p><button type="button" class="vrk"><span>Sıralama</span></button></div><div class="vsr"><h4>Sezon sonu rozetleri</h4><div class="vsl">${VSZ.map((k,i)=>`<div class="${i==q?"on":""}"><span>${medSvg(k)}</span><b>${BD[k][0].replace(/^Sezon /,"")}</b><small>${i==q?(oth?"Şu anki yeri":"Şu anki yerin"):["1. sıra","İlk 3","İlk 10","Sezonu bitir"][i]}</small></div>`).join("")}</div><h4>Geçmiş sezonlar</h4>${past.length?`<div class="vps">${past.map(n=>`<div><b>Sezon ${n}</b>${ss.filter(x=>x.season==n).sort((a,b)=>VSZ.indexOf(a.code)-VSZ.indexOf(b.code)).map(x=>`<span title="${esc((BD[x.code]||[""])[0])}">${medSvg(x.code)}${fresh.has(x.code+x.season)?'<em class="vyn">Yeni</em>':""}</span>`).join("")}</div>`).join("")}</div>`:`<div class="vem">${oth?"Tamamlanmış sezonu yok":"İlk sezon rozetin sezon bitince burada yer alacak"}</div>`}</div></div>`;
  X.querySelector(".vrk").onclick=()=>{sfx("tikla");R()}
 }};
 const open=(t,a)=>{b.querySelectorAll(".vxt button").forEach(x=>{const on=x.dataset.t==t;x.classList.toggle("on",on);x.setAttribute("aria-selected",on)});tabs[t](a)};
 b.querySelectorAll(".vxt button").forEach(x=>x.onclick=()=>{sfx("tikla");open(x.dataset.t)});
 if([...fresh].some(k=>all.includes(k))){sfx("badge");open("roz")}else open("lig")}
