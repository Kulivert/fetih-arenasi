/* Menüden maça bulutlu geçiş: bulutlar kapanır, joker seçimi ve rakip tanıtımı bulutların üstünde açılır, maç başlarken bulutlar aralanır.
   BLG=0 yapılınca tümüyle kapanır ve her yer eski hâline döner. Zayıf cihaz ayarında (body.low) kendiliğinden çalışmaz. */
const BLG=1;let blE=null,blU=null,blA=0;
const blVar=()=>!!(BLG&&!document.hidden&&!document.body.classList.contains("low")&&!matchMedia("(prefers-reduced-motion:reduce)").matches&&window.FA_D&&FA_D.menu&&FA_D.menu.c0),
blHaz=()=>{if(blU||!blVar())return;const L=[0,1].map(i=>anB(FA_D.menu["c"+i]));L.im=L.map(u=>{const m=new Image();m.src=u;m.decode&&m.decode().catch(()=>{});return m});blU=L},
// bulutlar kapanır, tam örtünce fn çalışır (geçiş kapalıysa hemen); kapanırken gelen ikinci dokunuş yok sayılır
bulKap=fn=>{const f=()=>{fn&&fn()};if(!blVar()){bulAc();return f()}if(blE){if(blE.tam)f();return}blHaz();const e=blE=document.createElement("div"),B=document.body;e.id="blt";
 e.innerHTML="<s></s>"+[[0,""],[1,"sg"],[1,"on"],[0,"on sg"]].map(([i,c])=>`<img alt="" src="${blU[i]}" class="${c}">`).join("")+"<u></u>";B.appendChild(e);B.classList.add("blk","blg");void e.offsetWidth;e.classList.add("kap");
 window.setTimeout(()=>{if(blE!==e)return;e.tam=1;e.classList.add("tam");B.classList.remove("blk");f();blBak(900)},680)},
// örtünün üstünde joker seçimi ya da rakip kartı kalmadıysa bulutlar aralanır
blBak=ms=>{window.setTimeout(()=>{if(blE&&blE.tam&&!document.querySelector(".jsel,.rkg"))bulAc()},ms)},
bulAc=()=>{const e=blE,m=$("map");if(!e)return;blE=null;blA=Date.now();document.body.classList.remove("blk","blg");e.classList.remove("kap","tam");e.classList.add("ac");if(ODK<0&&m.animate)m.animate([{transform:"scale(1.13)"},{transform:"scale(1)"}],{duration:950,easing:"cubic-bezier(.16,.72,.3,1)"});window.setTimeout(()=>e.remove(),1020)},
// ilk hamle bulutlar aralanınca başlar
bulSure=()=>blE||Date.now()-blA<300?760:0;
