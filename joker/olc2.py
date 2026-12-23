# joker bekleme ölçümü: python3 -I olc.py KÖK PORT
import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
KOK,PORT=sys.argv[1:3];S=subprocess.Popen(['python3','-m','http.server',PORT],cwd=KOK,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
SAHNE="""()=>{window.PMN=[2,1,0];document.getElementById('menu').style.display='none';jkSelect=g=>g();rkGir=g=>g();start();GID++;
 [[9,0,1000,1],[8,0,200],[12,1,200],[7,1,200],[4,1,1000,1],[16,2,1000,1],[3,1,200],[11,1,200],[0,1,200],[1,1,200],[2,1,200],[15,2,200],[17,2,200],[13,2,200],[14,2,200],[5,2,200],[6,2,200],[10,2,200]].forEach(([k,o,v,c])=>{RG[k].o=o;RG[k].v=v;RG[k].cap=!!c;RG[k].hp=c?3:0;RG[k].sh=0});
 ph='war';turn=0;{const d0=duel;duel=(k,a,d,...r)=>d0(k,a,false,...r)}oi=ord.indexOf(0);wt=1;draw();glow();busy=false;JK[0]=jkArr({mc:[0,2,4],num:[15,18],map:[11]});JK[1]=jkArr({mc:[],num:[],map:[]});JK[2]=jkArr({mc:[],num:[],map:[]});
 window.OLAY=[];const T0=performance.now(),yaz=(a,b)=>OLAY.push([Math.round(performance.now()-T0),a,b||'']);const n0=note;note=(i,t,s,c,ms)=>{yaz('KART '+t,String(ms||2300));return n0(i,t,s,c,ms)};
 let son='';setInterval(()=>{const q=document.getElementById('q'),v=q.style.display!='none'&&!!document.getElementById('qa'),y=v?(q.querySelector('.qq')||{}).textContent||'?':'';if(y!==son){son=y;yaz(v?'SORU AÇILDI':'soru kapandı',y.slice(0,40))}},30);
 window.dogru=()=>{const t=document.querySelector('#q .qq').textContent,q=Q.find(x=>x[0]===t),b=[...document.querySelectorAll('#qa button')].find(b=>b.dataset.a==q[1]);yaz('CEVAP');b.click()};window.yaz=yaz}"""
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
  def sayfa():
    pg=b.new_page(viewport=dict(width=932,height=430));pg.E=[];pg.on('pageerror',lambda e:pg.E.append(str(e)[:200]))
    pg.add_init_script('localStorage.setItem("fa_set",JSON.stringify({s:0,m:0,d:1,l:0,g:0,b:0}));localStorage.setItem("fa_gqs","1");localStorage.setItem("fa_tut","1")');pg.goto(f'http://localhost:{PORT}/');pg.wait_for_timeout(1300);pg.evaluate(SAHNE);return pg
  SR="()=>document.getElementById('q').style.display!='none'&&!!document.getElementById('qa')"
  # 1) çifte saldırı: 12 ve 7 numaralı bölgeler
  pg=sayfa();pg.evaluate("()=>{hl(targets(0));mjTap(11);pick(12);yaz('JOKER KULLANILDI');pick(7)}");pg.wait_for_function(SR,timeout=15000);pg.wait_for_timeout(600);pg.evaluate("dogru()");pg.wait_for_timeout(9000)
  o=pg.evaluate("()=>({olay:OLAY,b12:RG[12].o,b7:RG[7].o})");print('ÇİFTE SALDIRI');[print('  ',*x) for x in o['olay'][:6]];print('   iki bölge benim oldu mu:',o['b12']==0,o['b7']==0,'hata:',pg.E);pg.close()
  # 2) kalkanlı bölgeye saldırı
  pg=sayfa();pg.evaluate("()=>{RG[12].sh=1;draw();hl(targets(0));yaz('SALDIRI');pick(12)}");pg.wait_for_function(SR,timeout=15000);pg.wait_for_timeout(500);pg.evaluate("dogru()")
  pg.wait_for_function("()=>OLAY.some(x=>x[1].includes('KALKAN KIR'))",timeout=15000);pg.wait_for_function("()=>{const i=OLAY.findIndex(x=>x[1].includes('KALKAN KIR'));return OLAY.slice(i).some(x=>x[1]=='SORU AÇILDI')}",timeout=15000);pg.wait_for_timeout(500);pg.evaluate("dogru()");pg.wait_for_timeout(7000)
  o=pg.evaluate("()=>({olay:OLAY,b:RG[12].o})");print('KALKANLI BÖLGE');[print('  ',*x) for x in o['olay'][:12]];print('   bölge benim oldu mu:',o['b']==0,'hata:',pg.E);b.close()
finally:S.kill()
