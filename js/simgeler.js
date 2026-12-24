
(()=>{
const m=(n,c1,c2,t)=>`<path d="M8.5 3l3.5 6.5M15.5 3L12 9.5" stroke="#e5484d"/><circle cx="12" cy="15" r="6" fill="${c1}" stroke="${c2}"/><text x="12" y="18" text-anchor="middle" font-size="8.5" font-weight="900" fill="${t}" stroke="none" font-family="Arial,sans-serif">${n}</text>`;
const P={trend:'<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',thumb:'<path d="M7 11v9H4v-9zM7 11l4-8c1.5 0 2.5 1 2.2 2.6L12.6 9H19a2 2 0 0 1 2 2.3l-1 6A2 2 0 0 1 18 19H7"/>',repeat:'<path d="M4 11V9a3 3 0 0 1 3-3h12l-3-3M20 13v2a3 3 0 0 1-3 3H5l3 3"/>',unlock:'<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/>',dice:'<rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="9" cy="9" r="1" fill="currentColor"/><circle cx="15" cy="15" r="1" fill="currentColor"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',broom:'<path d="M18 3l-6 8M9 11l4 4-3 6H4l1-4z"/>',cap:'<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2.5 9 2.5 12 0v-5"/>',coin:'<circle cx="12" cy="12" r="9"/><path d="M12 7v10M9.5 9.5c0-1 1-1.5 2.5-1.5s2.5.7 2.5 1.7-1 1.3-2.5 1.6-2.5.7-2.5 1.7S10.5 16 12 16s2.5-.5 2.5-1.5"/>',glove:'<path d="M6 10a5 5 0 0 1 10 0v3h2v5a2 2 0 0 1-2 2H9a3 3 0 0 1-3-3z"/>',medal:'<circle cx="12" cy="15" r="5"/><path d="M8.5 3l3.5 7 3.5-7"/>',pad:'<rect x="3" y="8" width="18" height="10" rx="5"/><path d="M8 11v4M6 13h4"/><circle cx="15" cy="12" r=".8" fill="currentColor"/><circle cx="17.5" cy="14.5" r=".8" fill="currentColor"/>',star:'<path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-3-5.4 3 1.1-6L3.2 9.4l6.1-.8z"/>',crown:'<path d="M4 8l4 4 4-6 4 6 4-4-2 10H6z"/>',checkc:'<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',camera:'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',note:'<path d="M9 18V6l10-2v12"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="16" r="2"/>',bell:'<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4"/>',
chevL:'<path d="M15 5l-7 7 7 7"/>',chevR:'<path d="M9 5l7 7-7 7"/>',check:'<path d="M4.5 12.5l5 5L19.5 7"/>',x:'<path d="M6 6l12 12M18 6L6 18"/>',plus:'<path d="M12 5v14M5 12h14"/>',
play:'<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>',swords:'<path d="M4 4l11 11M12 18l6-6M15 15l5 5M20 4L9 15M6 12l6 6M9 15l-5 5"/>',
bot:'<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V4.5M9.5 4.5h5M9.5 16h5M3 12.5v2.5M21 12.5v2.5"/><circle cx="9.5" cy="12.5" r="1.1" fill="currentColor"/><circle cx="14.5" cy="12.5" r="1.1" fill="currentColor"/>',
flag:'<path d="M6 21V4M6 5h12l-2.5 4 2.5 4H6"/>',target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
trophy:'<path d="M8 4h8v6a4 4 0 0 1-8 0zM8 6H5v2a3 3 0 0 0 3 3M16 6h3v2a3 3 0 0 1-3 3M12 14v4M9 21h6M10 18h4"/>',
shield:'<path d="M12 3l8 3v6c0 4.8-3.3 8-8 9.5C7.3 20 4 16.8 4 12V6z"/><path d="M9 12l2.2 2.2L15.5 10"/>',
user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.2 3.6-6.5 8-6.5s8 2.3 8 6.5"/>',
users:'<circle cx="9" cy="8.5" r="3.5"/><path d="M2.5 20c0-3.6 3-5.5 6.5-5.5s6.5 1.9 6.5 5.5M16 5.2a3.5 3.5 0 0 1 0 6.6M18 14.8c2.2.6 3.5 2.2 3.5 5.2"/>',
hourglass:'<path d="M6 3h12M6 21h12M7 3c0 5 5 6 5 9s-5 4-5 9M17 3c0 5-5 6-5 9s5 4 5 9"/>',
clip:'<rect x="6" y="5" width="12" height="16" rx="2"/><path d="M9 5V3.5h6V5M9 11h6M9 15h6"/>',
warn:'<path d="M12 3.5l10 17.5H2z"/><path d="M12 10v5M12 18h.01"/>',mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
chat:'<path d="M4 5h16v11H10l-5 4v-4H4z"/>',bank:'<path d="M3 9.5L12 4l9 5.5M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20.5h18"/>',
bulb:'<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.8.7 1 1.4 1 2.1h5c0-.7.2-1.4 1-2.1A6 6 0 0 0 12 3z"/>',flagW:'<path d="M6 21V4M6 5h12v9H6"/>',
m1:m(1,"#f5c542","#a8780a","#3a2a00"),m2:m(2,"#d5dbe4","#7d8794","#2b2f3a"),m3:m(3,"#d98c4f","#8a4b1f","#fff"),
castle:'<path d="M4 21V8h3v2.5h2V8h6v2.5h2V8h3v13zM10 21v-5.5h4V21"/>',
gear:'<circle cx="12" cy="12" r="3.2"/><circle cx="12" cy="12" r="6.8"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M18.7 5.3l-2.1 2.1M7.4 16.6l-2.1 2.1"/>',
undo:'<path d="M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3"/>',key:'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3M14 9l2 2"/>',
pencil:'<path d="M4 20l1-4L16.5 4.5a2.1 2.1 0 0 1 3 3L8 19zM14.5 6.5l3 3"/>',
signal:'<path d="M3 9a13 13 0 0 1 18 0M6 12.5a8.5 8.5 0 0 1 12 0M9 16a4 4 0 0 1 6 0"/><circle cx="12" cy="19.5" r="1" fill="currentColor"/>',
eye:'<path d="M2 12s3.8-7 10-7 10 7 10 7-3.8 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
trash:'<path d="M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14M10 11v6M14 11v6"/>',menu:'<path d="M4 7h16M4 12h16M4 17h16"/>',
globe:'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
atom:'<circle cx="12" cy="12" r="1.5" fill="currentColor"/><ellipse cx="12" cy="12" rx="9" ry="3.8"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.8" transform="rotate(120 12 12)"/>',
ball:'<circle cx="12" cy="12" r="9"/><path d="M12 8l3.5 2.5-1.3 4h-4.4l-1.3-4zM12 8V3M15.5 10.5l5-1.5M14.2 14.5l3 4M9.8 14.5l-3 4M8.5 10.5L3.5 9"/>',
palette:'<path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 1.5-2.2-.5-1.2.3-2.3 1.7-2.3H18a3 3 0 0 0 3-3C21 7 17 3 12 3z"/><circle cx="7.5" cy="11" r="1" fill="currentColor"/><circle cx="10" cy="7.5" r="1" fill="currentColor"/><circle cx="14.5" cy="7.5" r="1" fill="currentColor"/>',
timer:'<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.5 1.5M9.5 3h5M12 3v3"/>',map:'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>',
help:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.4-1 1-1 1.7M12 17h.01"/>',
refresh:'<path d="M20 11a8 8 0 0 0-14-4.5L4 9M4 4v5h5M4 13a8 8 0 0 0 14 4.5L20 15M20 20v-5h-5"/>',
wrench:'<path d="M15 4a5 5 0 0 0-4.5 6.7L3.5 17.7a2 2 0 0 0 2.8 2.8l7-7A5 5 0 0 0 20 9l-3 3-3-1-1-3 3-3z"/>',
lock:'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',bolt:'<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z" fill="currentColor"/>',
search:'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
sparkles:'<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
flame:'<path d="M12 3c1 3.5 5 5.5 5 10.2a5 5 0 0 1-10 0c0-2 1-3.2 2-4.2 0 2 1 3 2 3 0-3-1-6 1-9z"/>',
chart:'<rect x="4" y="12" width="4" height="8" rx="1"/><rect x="10" y="4" width="4" height="16" rx="1"/><rect x="16" y="9" width="4" height="11" rx="1"/>',logout:'<path d="M9 21H5V3h4M16 17l5-5-5-5M21 12H9"/>',arrow:'<path d="M5 12h14M13 6l6 6-6 6"/>',
skip:'<path d="M4 6l7 6-7 6zM12 6l7 6-7 6z"/><path d="M20 5v14"/>',cards:'<rect x="3.5" y="6" width="11" height="15" rx="2"/><path d="M9 3.5l9.5 1.6a2 2 0 0 1 1.6 2.3L18.3 18"/>'};
const M={"📈":"trend","👍":"thumb","🔁":"repeat","🔓":"unlock","🎲":"dice","🧹":"broom","🎓":"cap","💰":"coin","🥊":"glove","🏅":"medal","🎮":"pad","🌟":"star","⭐":"star","★":"star","👑":"crown","✅":"checkc","📷":"camera","🖼":"camera","🎺":"note","🥁":"note","🔔":"bell","🎨":"palette","❔":"help","‹":"chevL","›":"chevR","✔":"check","✓":"check","✖":"x","✚":"plus","➕":"plus","▶":"play","⚔":"swords","🤖":"bot","🚩":"flag","🎯":"target","🏆":"trophy","🛡":"shield","👤":"user","⏳":"hourglass","👥":"users","📋":"clip","⚠":"warn","✉":"mail","💬":"chat","🏛":"bank","💡":"bulb","🏳":"flagW","🥇":"m1","🥈":"m2","🥉":"m3","🏰":"castle","⚙":"gear","↩":"undo","🔑":"key","✎":"pencil","📡":"signal","👁":"eye","🗑":"trash","☰":"menu","🌍":"globe","🌐":"globe","🔬":"atom","⚽":"ball","🎭":"palette","⏱":"timer","🗺":"map","❓":"help","⟳":"refresh","🛠":"wrench","🔒":"lock","⚡":"bolt","🔎":"search","🎉":"sparkles","🔥":"flame","📊":"chart","🚪":"logout","➜":"arrow","⏰":"timer","⏭":"skip","🃏":"cards","↻":"refresh"};
const RX=new RegExp("("+Object.keys(M).join("|")+")\\uFE0F?","gu"),TEST=new RegExp("("+Object.keys(M).join("|")+")","u");
window.ICO=(n,sz)=>`<span class="ico i-${n}"${sz?` style="width:${sz}px;height:${sz}px"`:""}><svg viewBox="0 0 24 24" aria-hidden="true">${P[n]}</svg></span>`;
const SKIP=/^(SCRIPT|STYLE|TEXTAREA|INPUT|OPTION|TITLE|NOSCRIPT)$/;
const okp=n=>{for(let e=n.parentNode;e&&e.nodeType==1;e=e.parentNode){if(SKIP.test(e.tagName)||e.namespaceURI==="http://www.w3.org/2000/svg")return false}return true};
function ct(n){const v=n.nodeValue;if(!v||!TEST.test(v)||!okp(n))return;const f=document.createDocumentFragment();let i=0,x;RX.lastIndex=0;
 while((x=RX.exec(v))){if(x.index>i)f.appendChild(document.createTextNode(v.slice(i,x.index)));const t=document.createElement("span");t.innerHTML=ICO(M[x[1]]);f.appendChild(t.firstChild);i=RX.lastIndex}
 if(i<v.length)f.appendChild(document.createTextNode(v.slice(i)));n.parentNode.replaceChild(f,n)}
function ce(el){if(el.nodeType==3)return ct(el);if(el.nodeType!=1||SKIP.test(el.tagName)||el.namespaceURI==="http://www.w3.org/2000/svg")return;const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),a=[];let n;while((n=w.nextNode()))if(TEST.test(n.nodeValue))a.push(n);a.forEach(ct)}
let busy=false;const ob=new MutationObserver(ms=>{if(busy)return;busy=true;try{for(const r of ms){if(r.type=="childList")r.addedNodes.forEach(ce);else if(r.type=="characterData")ct(r.target)}}catch(e){__ce(e)}ob.takeRecords();busy=false});
const go=()=>{ce(document.body);ob.observe(document.body,{childList:true,subtree:true,characterData:true})};
if(document.body)go();else document.addEventListener("DOMContentLoaded",go);
})();
