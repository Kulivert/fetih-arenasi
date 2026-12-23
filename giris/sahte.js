(function(){
const ST=JSON.parse(localStorage.getItem("__fk")||"{}");ST.users=ST.users||{};ST.profiles=ST.profiles||{};ST.looks=ST.looks||{};
const save=()=>localStorage.setItem("__fk",JSON.stringify(ST));window.__fk=ST;
const subs=[];let ses=JSON.parse(localStorage.getItem("__fks")||"null");
const cp=o=>JSON.parse(JSON.stringify(o));
const tok=()=>{ses?localStorage.setItem("sb-sahte-auth-token",JSON.stringify(ses)):localStorage.removeItem("sb-sahte-auth-token")};tok();
const setSes=(s,ev)=>{ses=s;tok();localStorage.setItem("__fks",JSON.stringify(s));subs.forEach(f=>setTimeout(()=>{try{f(ev,s)}catch(e){console.error(e)}},0))};
const mk=u=>({access_token:"at-"+u.id,refresh_token:"rt-"+u.id,user:cp(u)});
const pl=t=>JSON.parse(atob(t.split(".")[1].replace(/-/g,"+").replace(/_/g,"/")));
const gid=p=>({provider:"google",id:p.sub,identity_data:{sub:p.sub,email:p.email,picture:p.picture}});
const of=window.fetch.bind(window);
window.fetch=async(u,o)=>{if(String(u).includes("/auth/v1/token?grant_type=id_token")){window.__linkCalls=(window.__linkCalls||0)+1;const b=JSON.parse(o.body),id=o.headers.Authorization.slice(10),p=pl(b.id_token);
 if(!b.link_identity||!b.nonce)return new Response("{}",{status:400});
 if(Object.values(ST.users).some(x=>x.id!==id&&x.identities.some(i=>i.provider=="google"&&i.identity_data.sub==p.sub)))return new Response(JSON.stringify({code:422,error_code:"identity_already_exists",msg:"Identity is already linked to another user"}),{status:422});
 const us=ST.users[id];us.identities.push(gid(p));us.app_metadata.providers.push("google");us.user_metadata.picture=p.picture;save();return new Response(JSON.stringify({access_token:"at-"+id,refresh_token:"rt",user:us}),{status:200})}
 return of(u,o)};
const chain=t=>{const q={t,f:{}};const r={select(){return r},eq(k,v){q.f[k]=v;return r},in(){return r},order(){return r},limit(){return r},insert(){return r},upsert(){return r},update(){return r},delete(){return r},
 then(ok,no){let d=[];if(t=="profiles"&&q.f.id){const p=ST.profiles[q.f.id];d=ST.users[q.f.id]?[{status:"active",nick:p?p.nick:null}]:[]}return Promise.resolve({data:d,error:null}).then(ok,no)}};return r};
const rpc=async(n,a)=>{a=a||{};const me=ses&&ses.user.id;if(n==="my_pid")return{data:me?"BJK1903":null,error:null};if(n==="claim_google_bonus"){const us=me&&ST.users[me];const g=!!(us&&((us.app_metadata&&us.app_metadata.providers||[]).includes("google")));const first=g&&!ST.gb;if(first){ST.gb=1;save()}return{data:first?{granted:true,added:100,gold:200}:{granted:false},error:null}}
 switch(n){
  case"player_info":{const p=ST.profiles[a.u];return{data:p?[{nick:p.nick,status:"active"}]:[],error:null}}
  case"nick_free":return{data:!Object.values(ST.profiles).some(p=>p.nick&&p.nick.toLocaleLowerCase("tr")==String(a.n).toLocaleLowerCase("tr")),error:null};
  case"set_my_nick":ST.profiles[me]={nick:a.n};save();return{data:null,error:null};
  case"get_looks":return{data:(a.ids||[]).filter(i=>ST.looks[i]).map(i=>Object.assign({id:i},ST.looks[i])),error:null};
  case"set_my_look":ST.looks[me]={avatar:a.a,photo:a.p,frame:a.fr||null};save();return{data:null,error:null};
  case"is_admin":return{data:false,error:null};
  case"delete_my_account":delete ST.users[me];delete ST.profiles[me];delete ST.looks[me];save();return{data:null,error:null};
  case"friend_board":case"season_board":return{data:{rows:[],season:1},error:null};
  case"touch_seen":return{data:{s:"active"},error:null};
  default:return{data:null,error:null}}};
function createClient(){return{
 auth:{
  async getSession(){return{data:{session:ses},error:null}},
  async getUser(){return{data:{user:ses?cp(ST.users[ses.user.id]):null},error:null}},
  onAuthStateChange(f){subs.push(f);setTimeout(()=>f("INITIAL_SESSION",ses),0);return{data:{subscription:{unsubscribe(){}}}}},
  async signInWithIdToken({provider,token,nonce}){window.__idt={provider,nonce};const p=pl(token);let us=Object.values(ST.users).find(x=>x.identities.some(i=>i.provider=="google"&&i.identity_data.sub==p.sub));
   if(!us){us=Object.values(ST.users).find(x=>x.email==p.email);if(us){us.identities.push(gid(p));us.app_metadata.providers.push("google")}else{us={id:"u"+Math.random().toString(36).slice(2,8),email:p.email,user_metadata:{picture:p.picture,name:p.name},app_metadata:{providers:["google"]},identities:[gid(p)]};ST.users[us.id]=us}}
   save();setSes(mk(us),"SIGNED_IN");return{data:{user:cp(us),session:ses},error:null}},
  async signInWithOAuth(o){window.__oauth=o;return{data:{},error:null}},
  async linkIdentity(o){window.__link=o;return{data:{},error:null}},
  async setSession({access_token}){const us=ST.users[access_token.slice(3)];setSes(mk(us),"SIGNED_IN");return{data:{session:ses},error:null}},
  async updateUser({data}){const us=ST.users[ses.user.id];Object.assign(us.user_metadata,data);save();setSes(mk(us),"USER_UPDATED");return{data:{user:cp(us)},error:null}},
  async signOut(){setSes(null,"SIGNED_OUT");return{error:null}},
  async signInWithPassword({email,password}){const us=Object.values(ST.users).find(x=>x.email==email&&x.pw==password);if(!us)return{data:{},error:{message:"Invalid login credentials"}};setSes(mk(us),"SIGNED_IN");return{data:{user:cp(us),session:ses},error:null}}},
 rpc,from:chain,functions:{invoke:async(n,o)=>{if(n!=="misafir-kayit")return{data:null,error:{message:"yok"}};const bd=o.body,hex=[...new TextEncoder().encode(bd.nick.toLocaleLowerCase("tr"))].map(x=>x.toString(16).padStart(2,"0")).join(""),em="m-"+hex+"@misafir.fetiharenasi.app";if(Object.values(ST.users).some(x=>x.email==em))return{data:{error:"Bu kullanıcı adı alınmış. Başka bir ad dene."},error:null};const id="g"+Object.keys(ST.users).length;ST.users[id]={id,email:em,pw:bd.password,app_metadata:{providers:["email"]},user_metadata:{nick:bd.nick,guest:true},identities:[]};ST.profiles[id]={nick:bd.nick};save();return{data:{ok:true},error:null}}},
 channel(){const c={on(){return c},subscribe(){return c},track(){},send(){return Promise.resolve("ok")}};return c},removeChannel(){}}}
window.supabase={createClient};
})();
