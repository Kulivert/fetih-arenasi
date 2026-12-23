()=>{const OU=FA_SRV.use.bind(FA_SRV),VER=(document.title.match(/v(\d+\.\d+)/)||[])[1]||"";window.__R={};
const mk=c=>{const h={m:[],p:[]};const r={code:c,sent:[],on:(t,f)=>{h.m.push(f);return()=>{h.m=h.m.filter(x=>x!==f)}},onPeers:f=>{h.p.push(f);return()=>{}},emit:async(t,d)=>{r.sent.push(d)},leave(){r.left=1},peers:()=>[{peer:"phost",by:"host",isMe:false},{peer:"pben",by:"ben",isMe:true,sameTab:true}],push:(d,by,peer)=>h.m.slice().forEach(f=>f({data:d,by,peer:peer||("p"+by),isMe:false,sameTab:false}))};window.__R[c]=r;window.__SON=r;return r};
FA_SRV.use=async k=>k=="room"?{join:async c=>mk(c)}:k=="db"?OU(k).then(D=>new Proxy(D,{get:(t,x)=>x=="doc"?q=>{const m=/^(players|approved)\/(.+)$/.exec(q);return m&&window.__AD[m[2]]?{get:async()=>({exists:m[1]=="players",data:()=>({nick:window.__AD[m[2]]})})}:t.doc(q)}:typeof t[x]=="function"?t[x].bind(t):t[x]})):OU(k);window.__AD={};
// eşleşmede bekleyen başka oyuncular
window.__Q=(...L)=>{clearInterval(window.__qt);const f=()=>{const r=window.__R["fa-eslesme4"]&&!window.__R["fa-eslesme4"].left?window.__R["fa-eslesme4"]:window.__R["fa-eslesme"];r&&L.forEach(([id,n,ok],i)=>r.push({t:"q",nick:n,at:Date.now()-(i?1:2),v:VER,df:1,dfa:0,bj:0,bja:0,ok:ok?1:0},id))};f();window.__qt=setInterval(f,1200)};
// oda sahibine katılan oyuncu
const son=()=>{const k=Object.keys(window.__R).filter(k=>/^fa-[a-z0-9]{5}$/.test(k)&&!window.__R[k].left).pop();return window.__R[k]};window.__ODA=son;window.__H=(id,n)=>(window.__AD[id]=n,son()).push({t:"hello",v:VER,nick:n,pw:""},id);
// konuk olarak girilen oda: ev sahibinden karşılama ve oyuncu listesi
window.__G=(slot,mode,names,u,auto,tm,pc)=>{const r=son();r.push({t:"welcome",to:"pben",slot,mode,v:VER,s:1},"host","phost");r.push({t:"lobby",to:"pben",names,u,mode,auto:auto?1:0,tm,pc,s:2},"host","phost")};
return "oda "+VER}
