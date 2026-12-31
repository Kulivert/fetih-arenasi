/* ===== CANLI MENÜ ARKA PLANI (v7.12) =====  oyun.js'ten önce yüklenir
   Ana menünün gökyüzü, güneş, ay, bulut, kale ve kar yağışı tek tuvalde, ekran kartında (WebGL) çizilir. Vakit gerçek güneşe bağlıdır:
   Ankara'da güneşin yüksekliği hesaplanır, en yakın iki sahne birbirine karıştırılır (gece, seher, şafak, doğuş, kuşluk, gündüz, ikindi, batım, alaca, akşam).
   Sahneler data/gk_<vakit>.js'te ve yalnız gerekenler iner; gündüz sahnesi data/menu.js'te. Bulut haritası, ufuk çizgisi ve kale ışık haritası data/gok.js'te.
   Üretimi tasarim-yedek dalında (kis/). Ekran kartı yoksa ya da bozulursa yerine durgun sahne resmi (.anm-s) görünür.
   Menü dışında, sayfa arkadayken ve maçta hiç çizmez. "Sade" ayarında tek kare çizer, kar yağmaz. */
const KIS=1; // kış görünümü: 0 olursa kar yağmaz, düğmelerde ve kartlarda kar durmaz (karlı kale, harita ve sahne dosyaları için CLAUDE.md'ye bak)
// Ankara (39.93 K, 32.86 D) için güneşin ufuktan yüksekliği, derece. t: ms. Telefonun saat diliminden bağımsız.
const gunY=t=>{const r=Math.PI/180,d=t/864e5+2440587.5-2451545,g=(357.529+.98560028*d)*r,q=280.459+.98564736*d,L=(q+1.915*Math.sin(g)+.02*Math.sin(2*g))*r,e=(23.439-3.6e-7*d)*r,ra=Math.atan2(Math.cos(e)*Math.sin(L),Math.cos(L)),de=Math.asin(Math.sin(e)*Math.sin(L)),h=((18.697374558+24.06570982441908*d)*15+32.86)*r-ra,f=39.93*r;return Math.asin(Math.sin(f)*Math.sin(de)+Math.cos(f)*Math.cos(de)*Math.cos(h))/r};
/* Vakitlerin ışığı (pencere ışığı aynı zamanda kaleye alttan vuran meşale ışığının ve halenin gücüdür), sırayla: bulutun güneşe bakan yüzü, uzak yüzü, gökten gelen, yerden gelen ışık, ışığın yönü (sol, sağ, üst); kalede gök ışığı, güneş ışığı, güneşin yönü, pencere ışığı; gece payı */
const GKV={gece:[84,112,162,44,60,96,12,18,40,17,24,44,0,0,1,.44,.52,.8,.12,.16,.22,-1,1,1],seher:[116,78,96,58,52,88,17,25,54,26,29,55,0,.7,.3,.53,.56,.84,.19,.16,.19,1,1,1],
 safak:[232,108,96,118,62,112,34,40,88,52,42,82,0,1,0,.64,.62,.88,.3,.15,.14,1,.8,.8],dogus:[372,238,142,226,150,150,88,104,156,112,104,138,0,1,0,.7,.7,.88,.62,.42,.2,1,0,.15],
 kusluk:[318,270,200,206,196,196,104,124,166,122,130,150,0,.35,.65,.85,.85,.95,.38,.27,.13,1,0,0],gunduz:[236,232,222,196,202,212,112,132,168,122,136,158,0,0,1,1,1,1,0,0,0,0,0,0],
 ikindi:[326,258,170,212,186,172,98,114,156,124,122,136,.35,0,.65,.84,.82,.92,.36,.25,.11,-1,0,0],batim:[430,196,82,214,92,96,54,54,112,84,58,98,1,0,0,.72,.66,.84,.7,.36,.12,-1,0,.35],
 alaca:[206,78,74,92,44,88,19,23,58,32,27,58,1,0,0,.58,.56,.84,.34,.14,.12,-1,1,.8],aksam:[112,70,92,54,46,82,15,22,49,23,25,50,.7,0,.3,.51,.54,.82,.2,.15,.18,-1,1,1]},
 // güneş alçalırken ve yükselirken hangi yükseklikte hangi sahne
 GKB=[[24,"gunduz"],[12,"ikindi"],[3.5,"batim"],[-5,"alaca"],[-9.5,"aksam"],[-15,"gece"]],GKD=[[24,"gunduz"],[12,"kusluk"],[3,"dogus"],[-4,"safak"],[-10,"seher"],[-16.5,"gece"]];
// base64 resmi blob adresine çevirir. ANZ: z karlı gündüz sahnesi, t takım savaşı kartının sahnesi, s şu anki vakte en yakın sahne
const anB=b=>{try{return URL.createObjectURL(new Blob([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],{type:"image/webp"}))}catch(e){return"data:image/webp;base64,"+b}},ANZ={z:anB(FA_D.menu.z),t:anB(FA_D.menu.t),s:""};
document.documentElement.style.setProperty("--anz",`url("${ANZ.z}")`);document.documentElement.style.setProperty("--anz0",`url("${ANZ.z}")`);
let GKS=0; // denemede saati kaydırmak için, ms
const gkS=()=>Date.now()+GKS,gkY=q=>{q=q<0?0:q>1?1:q;return q*q*(3-2*q)},gkK=(q,a,b)=>q<a?a:q>b?b:q;
// Türkiye gününün doğuş ve batış saati (saat cinsinden); gün değişince yeniden bulunur
const gkGun=t=>{const g=Math.floor((t+108e5)/864e5);if(gkGun.g!==g){const b=g*864e5-108e5;let p=gunY(b),d=6,s=18;for(let m=1;m<1440;m++){const y=gunY(b+m*6e4);if(y>-.833!=p>-.833)y>p?d=m/60:s=m/60;p=y}Object.assign(gkGun,{g,b,d,s})}return gkGun};
/* o anın ışığı. al: güneşin yüksekliği, sa: Türkiye saati, a/b/w: karışan iki sahne ve payı, r: karışmış renkler, g: gece payı, yk: ekrana en yakın tek sahne */
const gkAn=(t=gkS())=>{const n=gkGun(t),sa=(t-n.b)/36e5,og=(n.d+n.s)/2,al=gunY(t),K=sa>og?GKB:GKD;let i=0;while(i<4&&al<K[i+1][0])i++;const w=gkK((K[i][0]-al)/(K[i][0]-K[i+1][0]),0,1),a=K[i][1],b=K[i+1][1],A=GKV[a],B=GKV[b],r=A.map((q,j)=>q+(B[j]-q)*w);
 return{t,sa,og,al,a,b,w,r,g:r[23],yk:w<.5?a:b,sr:(K[i+2]||K[i+1])[1],p:(sa-og)/((n.s-n.d)/2),sb:sa<og,gc:((sa-n.s+24)%24)/(24-n.s+n.d)}};
const GOK={cv:null,gl:null,hz:0,yok:0,bz:0,S:{},T:{},son:0,sn:Date.now()/1e3%800,kd:0,ol:[],dk:0};
// ---- menü düğmelerinin üstündeki kar (data/kis.js), maçın vakti ----
{const K=FA_D.kis,r=document.documentElement.style;if(KIS&&K)for(const k in K)r.setProperty("--kr-"+k,`url("${anB(K[k])}")`);FA_D.kis={}}
const krs=k=>KIS?`<s class="krs" style="--kr:var(--kr-${k})"></s>`:"";
/* Maçın vakti maç başlarken bir kez belirlenir, maç boyunca değişmez: haritanın üstüne akşam/gece rengi ve şehir ışıkları biner, kaleler o ışıkta çizilir.
   g gece payı, b gün doğumu ya da batımı payı. Katmanlar durgundur, kare başına iş yapmaz. */
let VKL=null;const macAn=()=>{const al=gkAn().al,g=gkY((-1-al)/8);return{g,b:gkY((9-al)/8)*(1-g)}},
 macGr=()=>{const{g,b}=macAn();return[...(g>.2?["mac_isik"]:[]),...(g>.5?["mac_gece"]:g+b>.35?["mac_aksam"]:[])]},
 macInd=()=>Promise.all(macGr().map(n=>new Promise(r=>window.FA_get(n,()=>r(),()=>r()))));
function macVakit(){window.setTimeout(()=>{if(document.body.classList.contains("ing"))gkBirak();pusG()},2500);const{g,b}=macAn(),L=macGr(),K=FA_D[L[1]]||null,o=.2*b+.5*g,re=[[122,42,58],[8,19,56]],c=o?re[0].map((v,i)=>Math.round((v*.2*b+re[1][i]*.5*g)/o)):[0,0,0],N="http://www.w3.org/2000/svg",R=(t,p,q)=>{const e=document.createElementNS(N,t);for(const[k,v]of Object.entries({x:-240,y:-360,width:1480,height:920,preserveAspectRatio:"none",style:"pointer-events:none",...q}))e.setAttribute(k,v);p.appendChild(e);return e};
 const t=document.getElementById("ter"),e=t.querySelector(".mvk"),s=svg.querySelector(".mvk");if(e)e.remove();if(s)s.remove();
 if(o>.004){R("rect",t,{class:"mvk",fill:`rgb(${c})`,opacity:(o*.42).toFixed(3)});const G=document.createElementNS(N,"g");G.setAttribute("class","mvk");KAB.after(G);R("rect",G,{fill:`rgb(${c})`,opacity:(o*.74).toFixed(3)});if(FA_D.mac_isik&&g>.2)R("image",G,{href:"data:image/webp;base64,"+FA_D.mac_isik,opacity:((g-.2)/.8).toFixed(3)})}
 const y=VKL!==K;VKL=K;if(y&&svg.querySelector(".cas"))drawCas();
 if(L.some(n=>!FA_D[n]))macInd().then(()=>{if(L.every(n=>FA_D[n])&&document.body.classList.contains("ing"))macVakit()})}
// ---- sahne resimleri ----
const gkImg=u=>{const i=new Image;i.src=u;return i.decode().then(()=>i)};
const gkSah=v=>GOK.S[v]||(GOK.S[v]=new Promise((r,x)=>v=="gunduz"?r(ANZ.z):window.FA_get("gk_"+v,D=>{delete FA_D["gk_"+v];r(anB(D))},x)).catch(e=>{delete GOK.S[v];throw e}));
// alt sayfaların arka planı ve ekran kartı olmayan cihazda menü sahnesi: şu anki vakte en yakın resim
let GKZ="";const gkZem=()=>{const v=gkAn().yk;if(v===GKZ)return Promise.resolve(ANZ.s);return gkSah(v).then(u=>{GKZ=v;ANZ.s=u;document.documentElement.style.setProperty("--anz",`url("${u}")`);return u})};
// ---- çizim ----
const GKP={
 // ortak köşe: q birim kare, R ekrandaki yer (x,y,en,boy; ekran kesri), S sahnenin ekrandaki yeri. e ekran, s sahne, k kendi karesindeki yer
 v:"attribute vec2 q;uniform vec4 R,S;varying vec2 e,s,k;void main(){k=q;e=R.xy+q*R.zw;s=(e-S.xy)/S.zw;gl_Position=vec4(e.x*2.-1.,1.-e.y*2.,0.,1.);}",
 bas:"precision highp float;varying vec2 e,s,k;uniform float gc;",
 // üstte ve altta yazıların okunması için hafif karartma
 ust:"float us(float y){return mix(y<.13?mix(.18,.08,y/.13):y<.26?mix(.08,0.,y/.13-1.):0.,max(0.,.27*(1.-y/.2)),gc);}vec3 uc(){return mix(vec3(.0392,.1451,.2902),vec3(.0196,.051,.1412),gc);}",
 alt:"vec3 ak(vec3 c,float y){float d=y<.6?0.:y<.88?(y-.6)*2.6786:.75+(y-.88)*2.0833,n=y<.64?0.:y<.84?(y-.64)*2.5:.5+(y-.84)*2.1875;return mix(c,mix(vec3(.0235,.0941,.1804),vec3(.0157,.0627,.1216),gc),mix(d,n,gc));}",
 yer:"uniform sampler2D A,B;uniform float w;void main(){vec3 c=mix(texture2D(A,s).rgb,texture2D(B,s).rgb,w);c=mix(c,uc(),us(e.y));c=ak(c,e.y);gl_FragColor=vec4(mix(c,mix(vec3(.0235,.0941,.1804),vec3(.0157,.0627,.1216),gc),smoothstep(.9,.995,s.y)),1.);}", // sahnenin altı zemine erir: yüksek ekranda resim biter
 // gök: sahne, gök cismi, bulut (her satır kendi uzaklığının hızıyla kayar), ışıma. C: yer,yarıçap,görünürlük; L: ışıma güçleri; N ışıma, Z cisim rengi
 gok:`uniform sampler2D A,B,H,I,U;uniform float w,t,yp;uniform vec2 ub,gy;uniform vec3 g1,g2,ag,az,kk;uniform vec4 C[2],L[2];uniform vec3 N[2],Z[2];
float hg(float c,float q){return(1.-q*q)/pow(1.+q*q-2.*q*c,1.5);}
void main(){vec2 h=texture2D(U,vec2(s.x,.5)).ra*ub.y+ub.x,p=s*vec2(1280.,640.);vec3 c=mix(texture2D(A,s).rgb,texture2D(B,s).rgb,w);float o=clamp((h.x-s.y)*yp+.5,0.,1.),T=1.,hl=0.,y=h.y-s.y;
if(o>.004){for(int i=0;i<2;i++)if(C[i].w>0.)c=mix(c,Z[i],clamp((C[i].z-distance(p,C[i].xy))/1.6+.5,0.,1.)*o*C[i].w);
if(y>.012){float ax=(s.x-.5)/.8,ey=tan(min(y,.36)*1.4375),d=1.12/ey;vec2 u=vec2(fract((ax*d-t+3.1)*.1),1.-min(y,.358)/.36);vec3 m=texture2D(I,u).rgb;float b=clamp(m.b*1.04-.02,0.,1.);
if(b>.003){vec3 l=texture2D(H,u).rgb,r=normalize(vec3(ax,ey,1.));float yk=exp(-pow((ax-gy.x)/.34,2.)-pow(ey/.55,2.)),ca=dot(r,vec3(normalize(vec2(gy.x,1.))*cos(gy.y),sin(gy.y)).xzy),f=.3025*hg(ca,.62)+.45*hg(ca,-.12);
vec3 v=(mix(g2,g1,yk)*dot(l,kk)*f*.95+ag*m.r+az*m.g)/max(m.b,.004);v=min((1.-exp(-v*1.15))/.72415,1.);T=1.-b*o;c=mix(c,v,b*o*(1.-clamp((d-4.5)/9.,0.,.62)));}}
for(int i=0;i<2;i++)if(C[i].w>0.){float q=distance(p,C[i].xy)/C[i].z;c+=(1.-c)*(exp(-pow(q/3.2,1.2))*L[i].x+exp(-pow(q/9.,1.25))*L[i].y+exp(-q*q/3.61)*L[i].z)*o*N[i];
c=mix(c,Z[i],exp(-pow(q/1.12,3.2))*(1.-T)*o*.42*C[i].w*clamp(T*2.+.35,0.,1.));hl=max(hl,exp(-q*q/5.76)*L[i].w);}}
c=mix(c,uc(),us(e.y)*(1.-.92*hl));c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;gl_FragColor=vec4(ak(c,e.y),1.);}`,
 // kale: K resim, X ışık haritası (solda yan yüz, kabartma, pencere; sağda pencere parıltısı)
 kale:`uniform sampler2D K,X;uniform vec3 io,ig;uniform vec2 ip;void main(){vec4 q=texture2D(K,k);if(q.a<.004){gl_FragColor=vec4(0.);return;}vec3 c=q.rgb/q.a,x=texture2D(X,vec2(k.x*.5,k.y)).rgb;float r=texture2D(X,vec2(.5+k.x*.5,k.y)).r,yn=(.5-x.r)*4.*ip.x,n=clamp(x.b*ip.y,0.,1.);
vec3 o=c*(io*(1.-.14*clamp(-yn,0.,1.))+ig*1.25*clamp(.42+.55*yn+1.8*(.5-x.g)*ip.x+.22*(k.x*2.-1.)*ip.x,0.,1.25));o+=c*mix(vec3(.24,.23,.23),vec3(.66,.50,.22),smoothstep(.25,.95,k.y))*ip.y*ip.y*(1.+1.6*(.5-x.g));o=mix(o,vec3(1.,.84,.45),n)+r*ip.y*vec3(1.,.56,.2)*(.35+c)*.9;gl_FragColor=vec4(ak(clamp(o,0.,1.),e.y)*q.a,q.a);}`,
 hale:"uniform float n;void main(){float d=length(k*2.-1.),a=max(0.,1.-d);gl_FragColor=vec4(ak(vec3(1.,.6,.27)*a*a*n,e.y),0.);}", // gece kalenin arkasındaki ve dibindeki sıcak ışık
 golge:"void main(){float d=length(k*2.-1.),a=d<.58?mix(.7216,.3333,d/.58):max(0.,.3333*(1.-(d-.58)/.42));gl_FragColor=vec4(vec3(.0235,.0627,.0941)*a,a);}",
 // kar: her tane kendi hızıyla düşer, hafifçe salınır; yerini ekran kartı hesaplar. a: x,y,yarıçap,açıklık; b: hız x,y, salınım, evre
 kv:"attribute vec4 a,b;uniform vec3 E;uniform float t;varying float o,r;void main(){vec2 g=E.xy+24.;vec2 p=mod(a.xy+b.xy*t+vec2(sin(t*b.z+b.w)*a.z*1.6,0.),g)-12.;o=a.w;r=a.z*E.z;gl_PointSize=r*2.+2.;gl_Position=vec4(p.x/E.x*2.-1.,1.-p.y/E.y*2.,0.,1.);}",
 kf:"precision mediump float;varying float o,r;void main(){float d=length(gl_PointCoord-.5)*(r*2.+2.)/r,a=(d<.5?1.-.3*d:max(0.,1.7*(1.-d)))*o;gl_FragColor=vec4(vec3(.985)*a,a);}"};
function gkPro(gl,v,f){const p=gl.createProgram();for(const[y,c]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(y);gl.shaderSource(h,c);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS)&&!gl.isContextLost())throw Error("gök: "+gl.getShaderInfoLog(h));gl.attachShader(p,h)}
 gl.bindAttribLocation(p,0,"q");gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS)&&!gl.isContextLost())throw Error("gök: "+gl.getProgramInfoLog(p));
 const U={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS)||0;i<n;i++){const a=gl.getActiveUniform(p,i),k=a.name.replace("[0]","");U[k]=gl.getUniformLocation(p,a.name)}return{p,U}}
function gkTex(gl,im,o={}){const t=gl.createTexture();gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!o.a);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);
 if(o.d)gl.texImage2D(gl.TEXTURE_2D,0,gl.LUMINANCE_ALPHA,o.w,o.h,0,gl.LUMINANCE_ALPHA,gl.UNSIGNED_BYTE,o.d);else{const f=o.a?gl.RGBA:gl.RGB;gl.texImage2D(gl.TEXTURE_2D,0,f,f,gl.UNSIGNED_BYTE,im)}
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);return t}
// resmi ekrandaki gerçek boyuna yarılaya yarılaya küçültür: kaleler birebir oturur, tırtık olmaz
function gkKuc(im,w,h){let c=im,cw=im.width,ch=im.height;do{const nw=Math.max(w,cw>>1),nh=Math.max(h,ch>>1),d=document.createElement("canvas");d.width=nw;d.height=nh;const x=d.getContext("2d");x.imageSmoothingQuality="high";x.drawImage(c,0,0,cw,ch,0,0,nw,nh);c=d;cw=nw;ch=nh}while(cw>w||ch>h);return c}
// ağ ve resim işi: menü açılmadan başlar. Ekran kartı kurulamazsa GOK.yok olur, durgun resim kalır.
function gkHaz(){return GOK.b||(GOK.b=(async()=>{const A=gkAn(),D=new Promise((r,x)=>window.FA_get("gok",r,x)),W=q=>gkImg(anB(q)),k=["b","r","g"];
  const[a,b,d]=await Promise.all([gkSah(A.a).then(gkImg),gkSah(A.b).then(gkImg),D]),[h,ii,...m]=await Promise.all([...d.h.map(W),...k.map(q=>W(IM3[q][0])),...k.map(q=>W(d.k[q]))]);
  const u=d.u,n=u.length,mn=Math.min(...u),ar=Math.max(...u)-mn,G=[];for(let i=-24;i<=24;i++)G.push(Math.exp(-i*i/112.5));const gt=G.reduce((x,y)=>x+y),yu=u.map((_,i)=>G.reduce((x,g,j)=>x+g*u[gkK(i+j-24,0,n-1)],0)/gt),ud=new Uint8Array(n*2);for(let i=0;i<n;i++){ud[i*2]=Math.round((u[i]-mn)/ar*255);ud[i*2+1]=Math.round(gkK((yu[i]-mn)/ar,0,1)*255)}
  Object.assign(GOK,{R:{[A.a]:a,[A.b]:b},hr:[h,ii],ka:m.slice(0,3),kx:m.slice(3),ort:Uint8Array.from(atob(d.o),c=>c.charCodeAt(0)),yu,uh:u,mn,ar,ud});gkKur()})().catch(e=>{GOK.b=null;GOK.hata=String(e&&e.message||e).slice(0,120);__ce(e)}))}
function gkKur(){const c=document.createElement("canvas");c.className="anm-c";c.setAttribute("aria-hidden","true");const qe=document.createElement("div");qe.className="anm-q";qe.setAttribute("aria-hidden","true");for(let i=0;i<ANK.length;i++)qe.appendChild(document.createElement("canvas"));const gl=c.getContext("webgl",{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:"low-power",failIfMajorPerformanceCaveat:!window.__gkZor});
 if(!gl||!(gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER,gl.HIGH_FLOAT)||{}).precision||gl.getParameter(gl.MAX_TEXTURE_SIZE)<4096){GOK.yok=1;return}
 const P={};for(const k of["yer","gok","kale","golge","hale"])P[k]=gkPro(gl,GKP.v,GKP.bas+GKP.ust+GKP.alt+GKP[k]);P.kar=gkPro(gl,GKP.kv,GKP.kf);
 const q=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,q);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);
 const T={};for(const v in GOK.R)T[v]=gkTex(gl,GOK.R[v]);GOK.R=null;
 Object.assign(GOK,{cv:c,qe,gl,P,q,T,kb:gl.createBuffer(),H:gkTex(gl,GOK.hr[0]),I:gkTex(gl,GOK.hr[1]),U:gkTex(gl,0,{d:GOK.ud,w:GOK.ud.length/2,h:1}),en:0,boy:0,hz:1,yk:""});
 // telefon ekran kartını geri alırsa (arka planda uzun kalınca olur) durgun resme dönülür, sonra yeniden kurulur
 c.addEventListener("webglcontextlost",e=>{e.preventDefault();if(GOK.cv!==c)return;gkSus();const v=c.isConnected;Object.assign(GOK,{hz:0,cv:null,gl:null,b:null,T:{}});if(v){c.insertAdjacentHTML("beforebegin",gkHTML());gkZem().then(gkYaz,()=>0)}c.remove();qe.remove();if(++GOK.bz<4)window.setTimeout(()=>gkHaz().then(gkKoy),1500);else GOK.yok=1})}
// Ekran boyu değişince: tuval çözünürlüğü, güneşin yolu, kale resimleri ve kar taneleri
const GKD2=[[1,60],[.72,60],[.52,60],[1,30],[.72,30],[.52,30],[0,0]]; // yavaş cihazda sırayla inilen basamaklar: [çözünürlük, saniyede kare]; sonuncusu durgun. Basamak bir gün saklanır: bir kez ısınan telefon günlerce düşük çözünürlükte kalmasın
function gkBoy(){const e=GOK.cv.parentNode;if(!e)return 0;const w=e.clientWidth,h=e.clientHeight;if(!w||!h)return 0;const kt=GKD2[GOK.kd][0]||.72,dp=Math.min(window.devicePixelRatio||1,Math.sqrt(26e5/(w*h)))*kt;if(w===GOK.en&&h===GOK.boy&&dp===GOK.dp&&GOK.cv.width>1)return 1;
 const c=GOK.cv,gl=GOK.gl;c.width=Math.round(w*dp);c.height=Math.round(h*dp);Object.assign(GOK,{en:w,boy:h,dp});
 const sw=Math.max(w,1.96*h),sh=sw/2,ox=(w-sw)/2,oy=-.115*h;GOK.sah=[ox/w,oy/h,sw/w,sh/h];GOK.sh=sh;GOK.oy=-oy/sh;GOK.ys=Math.min(1,Math.max(((GOK.mn+GOK.ar)*sh+oy+4)/h,.27));
 // güneşin yolu: doğudan batıya tek yay, yol boyunca eşit hız; tepe noktası ekranın üst kenarından 8 birim aşağıda (birim: sahne eni/1280)
 const uf=gkU(.5)*640-GOK.oy*640,L=[[0,.298*1280,-9]];for(let i=1;i<=1200;i++){const a=i/1200*Math.PI/2,x=.298*1280*Math.cos(a)**(2/2.3),y=-9+(uf-8+9)*Math.sin(a)**(2/2.3),o=L[i-1];L.push([o[0]+Math.hypot(x-o[1],y-o[2]),x,y])}GOK.yol=L;GOK.uf=uf;
 const DP=Math.min(window.devicePixelRatio||1,3);GOK.kl&&GOK.kl.forEach(k=>{gl.deleteTexture(k.t);gl.deleteTexture(k.x)});GOK.ks="";GOK.kW=[w*DP,h*DP];
 GOK.kl=ANK.map(([k,x,y,g],i)=>{const im=GOK.ka[i],kw=g/100*sw,kh=kw*im.naturalHeight/im.naturalWidth,kx=ox+x*sw-kw/2,ky=oy+y*sh-.91*kh,pw=Math.max(8,Math.round(kw*DP)),ph=Math.max(8,Math.round(kh*DP)),X=Math.round(kx*DP),Y=Math.round(ky*DP),q=GOK.qe.children[i];q.width=pw;q.height=ph;q.style.cssText=`left:${X/DP}px;top:${Y/DP}px;width:${pw/DP}px;height:${ph/DP}px`;return{t:gkTex(gl,gkKuc(im,pw,ph),{a:1}),x:gkTex(gl,gkKuc(GOK.kx[i],pw*2,ph)),q,X,Y,pw,ph,g:[(kx-.14*kw)/w,(ky+.77*kh)/h,1.28*kw/w,.3*kh/h],h:[(kx-.5*kw)/w,(ky+.28*kh)/h,2*kw/w,1.2*kh/h]}});
 if(KIS){const f=gkK(Math.min(h/430,w/750),.85,2.2),al=w*h/(f*f),D=[];let z=11;const r=()=>(z=z*16807%2147483647)/2147483647;[[115200,1.1,2.4,8,16],[259200,2.2,4.6,15,30]].forEach(([m,a,b,vx,vy],j)=>{for(let i=0,n=Math.min(500,Math.round(al/m*[24,15][j]));i<n;i++){const q=r()*r(),R=(a+(b-a)*q)*f,hz=(.85+.4*q)*f;D.push(r()*(w+24),r()*(h+24),R,.85*(.55+.45*r()),vx*hz*(.7+.6*r()),vy*hz*(.92+.16*r()),.35+.5*r(),r()*6.28)}});GOK.kn=D.length/8;gl.bindBuffer(gl.ARRAY_BUFFER,GOK.kb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(D),gl.STATIC_DRAW)}
 return 1}
/* Kaleler (v7.21): arka planın çözünürlüğü yavaş cihazda düşse de kaleler hep ekranın gerçek çözünürlüğünde durur. Işıkları ekran kartında hesaplanır, sonucu
   tuvalin üstündeki üç küçük durgun resme (.anm-q) yazılır; yalnızca ışık gözle görülür kadar değişince yenilenir, kare başına iş yapmaz. */
function gkKal(r,g){const s=[...r.slice(15,23),g].map(v=>Math.round(v*100)).join();if(s===GOK.ks)return;const gl=GOK.gl,k=GOK.P.kale,[W,H]=GOK.kW,f=gl.createFramebuffer();gl.useProgram(k.p);gl.disable(gl.BLEND);gl.clearColor(0,0,0,0);
 gl.uniform4fv(k.U.S,GOK.sah);gl.uniform1f(k.U.gc,g);gl.uniform3f(k.U.io,r[15],r[16],r[17]);gl.uniform3f(k.U.ig,r[18],r[19],r[20]);gl.uniform2f(k.U.ip,r[21],r[22]);gl.uniform1i(k.U.K,0);gl.uniform1i(k.U.X,1);
 for(const q of GOK.kl){const{pw,ph}=q,t=gl.createTexture(),b=new Uint8Array(pw*ph*4),d=new ImageData(pw,ph),D=d.data;gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,pw,ph,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.viewport(0,0,pw,ph);gl.clear(gl.COLOR_BUFFER_BIT);gl.viewport(-q.X,Math.round(q.Y+ph-H),Math.round(W),Math.round(H));
  gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,q.t);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,q.x);gl.uniform4f(k.U.R,q.X/Math.round(W),q.Y/Math.round(H),pw/Math.round(W),ph/Math.round(H));gl.drawArrays(gl.TRIANGLE_STRIP,0,4);gl.readPixels(0,0,pw,ph,gl.RGBA,gl.UNSIGNED_BYTE,b);gl.deleteTexture(t);
  for(let y=0;y<ph;y++)for(let i=(ph-1-y)*pw*4,j=y*pw*4,n=j+pw*4;j<n;i+=4,j+=4){const a=b[i+3];if(a){const m=255/a;D[j]=b[i]*m;D[j+1]=b[i+1]*m;D[j+2]=b[i+2]*m;D[j+3]=a}}
  if(!gl.isContextLost())q.q.getContext("2d").putImageData(d,0,0)}
 gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(f);if(!gl.isContextLost())GOK.ks=s}
const gkU=x=>{const u=GOK.yu,q=gkK(x*u.length-.5,0,u.length-1.001),i=q|0;return u[i]+(u[i+1]-u[i])*(q-i)};
// güneşin yeri (birim: sahne eni/1280, sahnenin sol üstünden)
function gkGunes(p,sb){const L=GOK.yol,n=L.length-1,ap=Math.abs(p),top=L[n][0],l=(1-Math.min(ap,1))*top;let a=0,b=n;while(b-a>1){const m=(a+b)>>1;L[m][0]<=l?a=m:b=m}const q=(l-L[a][0])/(L[b][0]-L[a][0]),x=640+(L[a][1]+(L[b][1]-L[a][1])*q)*(sb?1:-1),h=L[a][2]+(L[b][2]-L[a][2])*q-Math.max(0,ap-1)*top,k=gkY(l/top);return[x,gkU(x/1280)*640*(1-k)+(GOK.uf+GOK.oy*640)*k+2.56-h]}
// cismin önündeki bulut: [görünen pay, ufkun üstünde kalan pay]
function gkOrt(x,y,R,t){const O=GOK.ort;let T=0,g=0,n=0;y=Math.max(y,GOK.oy*640+R);for(let j=-2;j<=2;j++)for(let i=-2;i<=2;i++){if(i*i+j*j>5)continue;const sx=(x+i*R*.42)/1280,sy=(y+j*R*.42)/640,e=gkU(sx)-sy,a=gkK(e*GOK.sh+.5,0,1);let b=0;if(e>.012){const ax=(sx-.5)/.8,u=((((ax*1.12/Math.tan(Math.min(e,.36)*1.4375)-t+3.1)/10)%1+1)%1)*256-.5,v=gkK((1-e/.36)*45-.5,0,43.999),u0=Math.floor(u),v0=v|0,fu=u-u0,fv=v-v0,Q=(r,c)=>O[r*256+((c+256)&255)];b=gkK(((Q(v0,u0)*(1-fu)+Q(v0,u0+1)*fu)*(1-fv)+(Q(v0+1,u0)*(1-fu)+Q(v0+1,u0+1)*fu)*fv)/255*1.04-.02,0,1)}T+=1-b*a;g+=a;n++}return[T/n,g/n]}
// sahne dokuları: gerekenler (bu ikisi ve sıradaki) tutulur, inmemişse eldekiyle çizilir
function gkDok(A){for(const v of[A.a,A.b,A.w>.5?A.sr:A.b])if(!GOK.T[v]&&!(GOK.iv||{})[v]){(GOK.iv||(GOK.iv={}))[v]=1;gkSah(v).then(gkImg).then(i=>{if(GOK.gl)GOK.T[v]=gkTex(GOK.gl,i)},()=>window.setTimeout(()=>delete GOK.iv[v],2e4)).then(()=>{if(GOK.T[v])delete GOK.iv[v]})}
 for(const v in GOK.T)if(![A.a,A.b,A.sr].includes(v)&&GOK.T[A.a]&&GOK.T[A.b]){GOK.gl.deleteTexture(GOK.T[v]);delete GOK.T[v]}
 const a=GOK.T[A.a]||GOK.T[A.b]||Object.values(GOK.T)[0],b=GOK.T[A.b]||a;return[a,b,GOK.T[A.a]?GOK.T[A.b]?A.w:0:0]}
const gkRk=(r,i)=>[r[i]/255,r[i+1]/255,r[i+2]/255];
function gkCiz(kar){const gl=GOK.gl,P=GOK.P,t=GOK.sn*.0125%10;if(!gl||gl.isContextLost()||!gkBoy())return;
 if(!GOK.an||performance.now()-GOK.at>1e3||GOK.gs!==GKS){GOK.an=gkAn();GOK.at=performance.now();GOK.gs=GKS;gkGec(GOK.an);if(GOK.an.yk!==GKZ)gkZem().catch(()=>0)}
 const A=GOK.an,r=A.r,[ta,tb,w]=gkDok(A),tx=(b,x,u)=>{gl.activeTexture(gl.TEXTURE0+b);gl.bindTexture(gl.TEXTURE_2D,x);gl.uniform1i(u,b)},kare=(R,p)=>{gl.uniform4fv(p.U.R,R);gl.uniform4fv(p.U.S,GOK.sah);p.U.gc&&gl.uniform1f(p.U.gc,A.g);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
 gl.bindBuffer(gl.ARRAY_BUFFER,GOK.q);gl.enableVertexAttribArray(0);gl.disableVertexAttribArray(1);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gkKal(r,A.g);gl.viewport(0,0,GOK.cv.width,GOK.cv.height);gl.disable(gl.BLEND);
 const y=P.yer,ys=Math.round(GOK.ys*GOK.cv.height)/GOK.cv.height;gl.useProgram(y.p);tx(0,ta,y.U.A);tx(1,tb,y.U.B);gl.uniform1f(y.U.w,w);kare([0,ys,1,1-ys],y);
 // gök cisimleri: güneş ufkun biraz altına inene kadar, ay güneş battıktan sonra
 const C=new Float32Array(8),L=new Float32Array(8),N=new Float32Array(6),Z=new Float32Array(6),ay=A.al<-1?Math.min(1,(-1-A.al)/9):0,cis=(i,x,q,R,n,z,g,h1,h0,h2,gu)=>{const[T,s]=gkOrt(x,q,R,t);C.set([x,q,R,g],i*4);L.set([(h0+h1*T)*s**.45*g,(h2+.14*T*gu)*Math.max(s,.35)*g,.3*(1-T)*gu*s*g,Math.max(T,.8*gu)*s*g],i*4);N.set(n.map(c=>c/255),i*3);Z.set(z.map(c=>c/255),i*3)},kr=(a,b,k)=>a.map((c,i)=>c+(b[i]-c)*k);
 const G=gkGunes(gkK(A.p,-1.2,1.2),A.sb);if(A.al>-5){const k=gkK(A.al/11,0,1);cis(0,G[0],G[1],12.5+3*Math.max(0,1-A.al/8),kr([255,214,140],[255,246,222],k),kr([255,249,222],[255,253,244],k),gkY((A.al+5)/3.5),.38+.22*(1-k),.3,.24,1)}
 if(ay){const m=A.gc,x=.258-.045*m;cis(1,x*1280,gkU(x)*640-116+113*m,13.5,[178,206,255],kr([250,246,232],[255,226,180],gkK((m-.8)/.2,0,1)),ay,.2,.1,.1,0)}
 const o=P.gok,aw=gkY(ay),gx=((gkGunes(gkK(A.p,-1,1),A.sb)[0]/1280)*(1-aw)+.243*aw-.5)/.8;gl.useProgram(o.p);tx(0,ta,o.U.A);tx(1,tb,o.U.B);tx(2,GOK.H,o.U.H);tx(3,GOK.I,o.U.I);tx(4,GOK.U,o.U.U);
 gl.uniform1f(o.U.w,w);gl.uniform1f(o.U.t,t);gl.uniform1f(o.U.yp,GOK.sh*GOK.dp);gl.uniform2f(o.U.ub,GOK.mn,GOK.ar);gl.uniform2f(o.U.gy,gx,(gkK(A.al*1.6,-3,34)*(1-aw)+22*aw)*Math.PI/180);
 gl.uniform3fv(o.U.g1,gkRk(r,0));gl.uniform3fv(o.U.g2,gkRk(r,3));gl.uniform3fv(o.U.ag,gkRk(r,6));gl.uniform3fv(o.U.az,gkRk(r,9));gl.uniform3f(o.U.kk,r[12],r[13],r[14]);gl.uniform4fv(o.U.C,C);gl.uniform4fv(o.U.L,L);gl.uniform3fv(o.U.N,N);gl.uniform3fv(o.U.Z,Z);kare([0,0,1,ys],o);
 gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);const g=P.golge,hl=P.hale;for(const q of GOK.kl){if(r[22]>.05){gl.useProgram(hl.p);gl.uniform1f(hl.U.n,.62*r[22]*r[22]);kare(q.h,hl)}gl.useProgram(g.p);kare(q.g,g)}
 if(KIS&&kar){const s=P.kar,a=gl.getAttribLocation(s.p,"a"),b=gl.getAttribLocation(s.p,"b");gl.useProgram(s.p);gl.bindBuffer(gl.ARRAY_BUFFER,GOK.kb);gl.disableVertexAttribArray(0);gl.enableVertexAttribArray(a);gl.enableVertexAttribArray(b);gl.vertexAttribPointer(a,4,gl.FLOAT,false,32,0);gl.vertexAttribPointer(b,4,gl.FLOAT,false,32,16);gl.uniform3f(s.U.E,GOK.en,GOK.boy,GOK.dp);gl.uniform1f(s.U.t,GOK.sn);gl.drawArrays(gl.POINTS,0,GOK.kn);gl.disableVertexAttribArray(a);gl.disableVertexAttribArray(b)}
 GOK.say=(GOK.say||0)+1}
// ---- akış ----
// tuvalin yeri: giriş ekranı açıksa orası, değilse menü. Giriş bitince (.son) aynı tuval menüye taşınır, arka plan değişmez
const gkEv=()=>document.querySelector("#gir:not(.son,.gizli)>.gr-n")||$("menu");
const gkDrg=()=>document.body.matches(".low,.eco,.lite2")||GOK.kd>=6||matchMedia("(prefers-reduced-motion:reduce)").matches,gkGor=()=>{const m=gkEv();return!!(GOK.hz&&GOK.cv.parentNode===m&&!document.hidden&&(m.id!="menu"||m.classList.contains("mm")&&m.style.display=="flex"&&!document.querySelector("body>.srl")))};
function gkSus(){cancelAnimationFrame(GOK.raf);clearTimeout(GOK.zm);GOK.raf=GOK.zm=0;GOK.son=0}
// menünün sürekli dönen küçük süslerini durdurur, sürdürür
const gkSuz=v=>{if(v!==GOK.bk)document.documentElement.classList.toggle("gkd",GOK.bk=v)};
// menünün (ya da giriş ekranının) önünü bir pencere ya da eğitim örtüyor mu: örtülüyken arka plan boşuna çizilmez, son karesi durur
const gkOrtu=()=>{if(document.body.classList.contains("egm"))return true;const e=document.elementFromPoint(innerWidth/2,innerHeight/2),m=gkEv();return!!e&&e!==document.body&&e!==document.documentElement&&!(m.id=="menu"?m:m.parentNode).contains(e)};
// Saniyede en çok 60 kare; 20 saniye dokunulmayan menüde 30 ve sürekli dönen küçük süsler bekler (html.gkd), yoksa onların kareleri de eklenir. Kareler yetişmiyorsa basamak basamak hafifler (GKD2).
function gkKos(z){GOK.raf=0;if(!gkGor())return gkSus();if(gkDrg())return gkBas();
 if(z-GOK.oz>400){GOK.oz=z;if(gkOrtu()){gkSus();gkSuz(true);const m=GOK.cv.parentNode;if(m.clientWidth!==GOK.en||m.clientHeight!==GOK.boy)gkCiz(1);GOK.zm=setTimeout(gkBas,300);return}}
 GOK.raf=requestAnimationFrame(gkKos);if(gqOto.p)return; // ilk açılıştaki hız ölçümü sürerken çizilmez
 const bos=Date.now()-GOK.dk>2e4,fps=Math.min(GKD2[GOK.kd][1],bos?30:60),d=GOK.son?z-GOK.son:1e3/fps;gkSuz(bos);if(fps==30){const q=Math.floor((document.timeline.currentTime+1)*.03);if(q===GOK.iz)return;GOK.iz=q;}else if(d<1e3/fps-3)return;GOK.son=z;GOK.sn+=Math.min(d,100)/1e3;gkCiz(1);
 if(z-GOK.bs>2500&&d<250){GOK.ol.push(d);if(GOK.ol.length>=80){const m=GOK.ol.sort((a,b)=>a-b)[40];GOK.ol=[];const k=GOK.kd;if(fps==60&&k<3&&m>22){GOK.kd=k&&m>.85*GOK.om?3:k+1;GOK.om=m}else if(k>2&&m>44)GOK.kd++;if(k!==GOK.kd){GOK.bs=z;try{localStorage.setItem("fa_gk",JSON.stringify([GOK.kd,Date.now()]))}catch(e){__ce(e)}}}}}
function gkBas(){gkSus();if(!gkGor())return;if(gkDrg()){gkCiz(0);GOK.zm=setTimeout(gkBas,6e4);return}GOK.bs=performance.now()+(GOK.bs?0:1500);GOK.ol=[];GOK.oz=-1e3;GOK.raf=requestAnimationFrame(gkKos)}
// durgun sahne (ekran kartı hazır olana dek ya da hiç yoksa): resim, kaleler ve karartma
const gkHTML=()=>GOK.hz&&GOK.cv?"":`<div class="anm-s${ANZ.s?" hz":""}" aria-hidden="true"><img alt="" ${ANZ.s?`src="${ANZ.s}"`:""}>${ANK.map(([k,x,y,w])=>`<i style="--x:${x*100}%;--y:${y*100}%;--w:${w}%"><img alt="" src="data:image/webp;base64,${IM3[k][0]}"></i>`).join("")}</div><div class="anm-k"></div>`;
const gkGec=A=>document.documentElement.classList.toggle("gkg",A.g>.5);
function gkYaz(){const s=gkEv().querySelector(".anm-s");if(!s)return;const A=gkAn(),r=A.r;s.firstChild.src=ANZ.s;gkGec(A);s.style.setProperty("--ks",`brightness(${(.35*(r[15]+r[18])+.65*(r[16]+r[19])+.2*r[22]*r[22]).toFixed(2)}) saturate(${(1-.15*A.g).toFixed(2)})`);s.classList.add("hz");const k=s.nextElementSibling;k&&k.classList.contains("anm-k")&&k.classList.toggle("gc",A.g>.5)}
// showMenu() her çizişte, girAc() açılışta çağırır: hazırsa tuval aynı karede yerine konur, değilse durgun sahnenin üstünde yumuşakça belirir
function gkKoy(){const m=gkEv(),s=m.querySelector(".anm-s");if(m.id=="menu"&&!m.classList.contains("mm"))return;
 if(GOK.hz&&GOK.cv){const c=GOK.cv,yum=s&&s.classList.contains("hz");c.classList.toggle("yum",!!yum);if(c.parentNode!==m){c.classList.toggle("dur",m.id=="menu"&&!!c.closest("#gir"));m.insertBefore(c,m.querySelector(".mh,.gr-d"))}{const q=GOK.qe;q.className=c.className.replace("anm-c","anm-q");if(q.previousSibling!==c)c.after(q)}gkCiz(!gkDrg());gkBas();if(s){const k=s.nextElementSibling;const sil=()=>{s.remove();k&&k.classList.contains("anm-k")&&k.remove()};yum?setTimeout(sil,700):sil()}return}
 gkZem().then(gkYaz,()=>{ANZ.s=ANZ.s||ANZ.z;gkYaz()});if(!GOK.yok)gkHaz().then(()=>{if(GOK.hz)gkKoy()})}
try{const j=JSON.parse(localStorage.getItem("fa_gk")||"null");if(j&&Date.now()-j[1]<864e5)GOK.kd=gkK(j[0]|0,0,6)}catch(e){__ce(e)}
["pointerdown","keydown","pointermove"].forEach(e=>addEventListener(e,()=>{GOK.dk=Date.now()},{passive:true,capture:true}));GOK.dk=Date.now();
document.getElementById("menu").addEventListener("animationstart",e=>{if(/^(frO|anmPar)$/.test(e.animationName))izgO(e.target)});
document.addEventListener("visibilitychange",()=>{document.hidden?gkSus():GOK.hz&&gkBas()});
{let z=0;addEventListener("resize",()=>{clearTimeout(z);z=setTimeout(()=>{if(GOK.hz&&gkGor())gkBas()},150)})}
// maçta tuvalin belleği bırakılır (çözünürlüğü menüye dönünce geri gelir)
const gkBirak=()=>{if(GOK.cv&&GOK.cv.width>1&&!gkGor())GOK.cv.width=GOK.cv.height=1};
// ağdan gelecekler oyun açılırken istenir, menü beklemesin
{const A=gkAn();for(const v of[A.a,A.b])gkSah(v).catch(()=>0);window.FA_get("gok",()=>0,()=>0)}
