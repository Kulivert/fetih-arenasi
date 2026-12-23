// ===== OYUNCU SANCAKLARI (v6.21): eşleşme, oda ve bekleme ekranları =====
// o: {n: ad, u: kimlik, me, bot, t: alt yazı}; null: beklenen yer (w yazısı). Kumaş maç geçişlerindekiyle aynıdır (.gc-k).
const snRk=i=>cv(CL[(window.PMN||[0,1,2])[i%3]]).trim(),snBt='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V5M9.500 13h.01M14.500 13h.01M9.500 16.200h5M3 12.500v3M21 12.500v3"/></svg>',
 snAv=o=>o.bot?snBt:o.me?avMe(96,o.n0||o.n):avH(LOOK[o.u]||null,96,o.n),
 snKy=o=>o?o.me?"ben":o.u||o.n:"",
 snMd=o=>`<span class="gc-m"><i class="sq-a${o.bot?" bos":""}"${o.u&&!o.me?` data-snu="${esc(o.u)}" data-n="${esc(o.n)}"`:""}>${snAv(o)}</i></span>`,
 snAd=n=>`<b${[...String(n)].length>9?' class="uz"':""}>${esc(n)}</b>`,
 snBk=w=>`<span class="san-b"><i></i><u>?</u></span><b class="bk">${w}</b>`;
// ekrandaki sancaklar: yalnızca yeni gelenin sancağı iner
const snEs=()=>{const e=document.querySelector(".san-r");return e?(e.dataset.k||"").split("|"):null};
function snR(L,w,c){const es=snEs();let j=0;const rk=o=>snRk(o.me?0:++j);return`<div class="san-r n${L.length}" data-k="${esc(L.map(snKy).join("|"))}">${L.map((o,i)=>`<div class="san${o?"":" bos"}${!es||o&&!es.includes(snKy(o))?" yeni":""}"${o?` data-b="${esc(snKy(o))}"`:""} style="--i:${i}${o?";--c:"+(c?c(o,i):rk(o)):""}"><div class="gc-k"></div><div class="san-i">${o?snMd(o)+snAd(o.n)+(o.t?`<small>${o.t}</small>`:""):snBk(w)}</div></div>`).join("")}</div>`}
// başka oyuncuların profil resimleri sonradan gelir
function snLk(L){const q=L.filter(o=>o&&o.u&&!o.me&&!LOOK[o.u]).map(o=>o.u);if(q.length)looksLoad(q).then(()=>document.querySelectorAll("[data-snu]").forEach(e=>{const l=LOOK[e.dataset.snu];if(l)e.innerHTML=avH(l,96,e.dataset.n)})).catch(()=>{})}
// takım savaşı: iki büyük sancak, dokunulan takım seçilir. P: [ad, takım, ben mi, kimlik]
function tmHtml(P,mine,bots){const es=snEs(),o=x=>({n:x[2]?"Sen":x[0],n0:x[0],me:x[2],u:x[3]}),S=[0,1].map(t=>P.filter(x=>x[1]===t).map(o)),k=x=>snKy(x);window.setTimeout(()=>snLk([].concat(...S)),0);return`<div class="san-r tk" data-k="${esc([].concat(...S).map(k).join("|"))}">${S.map((L,t)=>`<div class="san tmc${mine===t?" me":""}${es?"":" yeni"}" data-t="${t}" role="button" style="--i:${t};--c:${window.PMN&&mine!=null?cv(CL[window.PMN[mine===t?0:1]]):TMP?cv(CL[TMP[t]]):TMC[t]}"><div class="gc-k"></div><div class="san-i"><h5>Takım ${t+1}</h5><div class="san-2">${[0,1].map(i=>`<span class="san-p${L[i]&&es&&!es.includes(k(L[i]))?" gir":""}">${L[i]?snMd(L[i])+snAd(L[i].n):snBk(bots?"Bot":"Boş")}</span>`).join("")}</div><em>${mine===t?"Senin takımın":L.length<2?"Bu takıma geç":"Dolu"}</em></div></div>`).join("")}</div>`}
// oda sahibinin gördüğü sıra: önce kendisi, sonra yerler
const snH=()=>{const L=[{n:"Sen",n0:ME.nick,me:1,t:H.auto?"":"Ev sahibi"}].concat(RS().slice(0,H.need).map(s=>H.slots[s]&&H.slots[s].nick?{n:H.slots[s].nick,u:H.slots[s].by}:null));if(H.mode==2)L.push({n:"Bot",bot:1});window.setTimeout(()=>snLk(L),0);return L};
let LBU=[];
