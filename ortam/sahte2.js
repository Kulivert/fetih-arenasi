// gerçek oyun kodu için sahte supabase-js: istekler yerel Postgres'e, odalar BroadcastChannel'a gider
(function(){
const NET=window.__net={t0:performance.now(),L:[]},say=(k,n)=>NET.L.push([Math.round(performance.now()-NET.t0),k,n]);
const UID=()=>window.__UID||null;
const ist=async b=>{let r;try{r=await fetch("/__rpc",{method:"POST",body:JSON.stringify(Object.assign({u:UID()},b))});if(r.status!==200)throw 0}catch(e){return{data:null,error:{message:"TypeError: Failed to fetch"}}}return r.json()};
let US=null;const usr=async()=>{if(!UID())return null;const r=await ist({k:"user"});US=r.data;return US};
const ses=async()=>{if(!UID())return null;if(!US)await usr();return US?{access_token:"x",refresh_token:"y",user:US}:null};
const subs=[];
const chain=t=>{const q={k:"from",t,op:"select",f:[],o:[]};const r={
 select(c){if(q.op==="select")q.c=c||"*";return r},eq(k,v){q.f.push([k,"eq",v]);return r},neq(k,v){q.f.push([k,"neq",v]);return r},in(k,v){q.f.push([k,"in",v]);return r},gt(k,v){q.f.push([k,"gt",v]);return r},
 order(k,o){q.o.push([k,!(o&&o.ascending===false)]);return r},limit(n){q.n=n;return r},insert(b){q.op="insert";q.b=b;return r},upsert(b){q.op="upsert";q.b=b;return r},update(b){q.op="update";q.b=b;return r},delete(){q.op="delete";return r},
 then(a,b){say("from",t+"."+q.op);return ist(q).then(a,b)}};return r};
const CH=new Set();
function channel(name){const id=Math.random().toString(36).slice(2),bc=new BroadcastChannel("sb:"+name),H=[],pr={};let me=null,on=0;
 const pj=(k,a)=>H.filter(h=>h[0]==="presence"&&h[1].event===k).forEach(h=>h[2](k==="join"?{newPresences:[a]}:{leftPresences:[a]}));
 const c={topic:name,on(ty,f,cb){H.push([ty,f,cb]);return c},
  subscribe(cb){say("ws","subscribe "+name.slice(0,5));on=1;CH.add(c);setTimeout(()=>{if(on)cb&&cb("SUBSCRIBED")},60);return c},
  async track(s){me=s;say("ws","track");bc.postMessage({t:"tr",id,s});return"ok"},
  async send(m){say("ws","send");const p=JSON.parse(JSON.stringify(m.payload));bc.postMessage({t:"m",ev:m.event,p});setTimeout(()=>H.filter(h=>h[0]==="broadcast"&&h[1].event===m.event).forEach(h=>h[2]({payload:p})),0);return"ok"},
  __bye(){if(!on)return;on=0;CH.delete(c);if(me)bc.postMessage({t:"lv",id,s:me});bc.onmessage=null;bc.close();c.__ph&&c.__ph()}};
 bc.onmessage=e=>{const d=e.data;if(!on||window.__cut)return;if(d.t==="m")H.filter(h=>h[0]==="broadcast"&&h[1].event===d.ev).forEach(h=>h[2]({payload:d.p}));else if(d.t==="tr"){if(!pr[d.id]){pr[d.id]=d.s;pj("join",d.s);if(me)bc.postMessage({t:"tr",id,s:me})}}else if(d.t==="lv"){delete pr[d.id];pj("leave",d.s)}};
 const ph=()=>c.__bye();addEventListener("pagehide",ph);c.__ph=()=>removeEventListener("pagehide",ph);return c}
window.__CH=CH;
window.supabase={createClient(){return{
 auth:{async getSession(){return{data:{session:await ses()},error:null}},async getUser(){say("auth","getUser");return{data:{user:await usr()},error:null}},
  onAuthStateChange(f){subs.push(f);ses().then(s=>f("INITIAL_SESSION",s));return{data:{subscription:{unsubscribe(){}}}}},
  async updateUser({data}){say("auth","updateUser");await ist({k:"meta",d:data});return{data:{user:await usr()},error:null}},
  async signOut(){US=null;window.__UID=null;subs.forEach(f=>f("SIGNED_OUT",null));return{error:null}},async signInWithPassword(){return{data:{},error:{message:"Invalid login credentials"}}},
  async signInWithIdToken(){return{error:{message:"yok"}}},async linkIdentity(){return{error:{message:"yok"}}}},
 rpc(n,a){say("rpc",n);return ist({k:"rpc",f:n,a:a||{}})},from:chain,functions:{async invoke(n){say("fn",n);return{data:null,error:{message:"yok"}}}},channel,removeChannel(c){c.__bye&&c.__bye()}}}};
})();
