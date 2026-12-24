# üst satır görüntüleri: python3 -I gor.py PORT KÖK WxH ad ölçek sahne…   sahneler: uc (3 kişi) savas out hk tak (2v2)
import sys,json,threading,functools,re
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
PORT,KOK,BOY,AD,SS=sys.argv[1:6];ST=sys.argv[6:];D='/tmp/claude-0/s/974029130000/scratchpad/'
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def handle_one_request(self):
        try:super().handle_one_request()
        except (ConnectionResetError,BrokenPipeError):pass
srv=ThreadingHTTPServer(('127.0.0.1',int(PORT)),functools.partial(H,directory=KOK));threading.Thread(target=srv.serve_forever,daemon=True).start()
W,Hh=map(int,BOY.split('x'));A=lambda p:open(D+'egit/'+p,encoding='utf-8').read().strip()
SA={
'uc':[A('secim.js')],
'savas':["()=>{ph='war';turn=1;oi=ord.indexOf(1);RG[11].v=400;RG[5].v=400;RG[17].v=400;RG[13].v=400;round=3;draw();glow()}"],
'out':["()=>{elim[2]=1;RG.forEach(r=>{if(r.o==2){r.o=1;r.cap=false;r.v=400}});turn=0;oi=ord.indexOf(0);draw();glow()}"],
'hk':["()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});turn=0;ph='war';round=4;oi=ord.indexOf(0);glow();const c=[...document.querySelectorAll('#bar .sc')];[['anka on a-ate up','Küllerinden Doğan',4],['kutup on a-sim dr','Kuzey Bekçisi',3],['altin on a-nef pr','Sancaktar',1]].forEach(([k,u,r],i)=>{const e=c[i];if(!e)return;e.classList.add('hk');e.insertAdjacentHTML('afterbegin','<span class=\"kt kt-'+k+'\"></span>');e.dataset.un='x';window.LVL=window.LVL||{};LVL.zz=[14,37,8][i];if(window.lvT){e.querySelector('i').classList.add('avi');e.querySelectorAll('.lvt').forEach(x=>x.remove());e.querySelector('i').insertAdjacentHTML('beforeend',lvT('zz'))}e.querySelector('small').insertAdjacentHTML('afterend','<em class=\"scu\"><span class=\"unv r'+r+'\" data-t=\"'+u+'\">'+u+'</span></em>')})}"],
'st':["()=>{turn=0;ph='war';oi=ord.indexOf(0);glow();busy=false;hl(targets(0));selTimer(15000)}"],
'soz':["()=>{BOT.forEach((b,k)=>{if(b){const c=document.querySelector('#bar .sc[data-k=\"'+k+'\"]');if(c){const q=document.createElement('q');q.className='rks';q.textContent='Bu toprak benim olacak!';c.appendChild(q)}}})}"],
'tak':[A('secim22.js')]}
VER=re.search(r'v(\d+\.\d+)',open(KOK+'/index.html',encoding='utf-8').read())[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    cx=b.new_context(viewport={'width':W,'height':Hh},has_touch=True,is_mobile=True,device_scale_factor=float(SS),service_workers='block');cx.set_default_timeout(8000);pg=cx.new_page()
    pg.on('pageerror',lambda e:print('SAYFA HATASI',str(e)[:300],flush=True))
    pg.route('https://**/*',lambda q:q.abort())
    pg.add_init_script("Math.random=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(4711);localStorage.setItem('fa_rn','9999');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_shopnews2','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('fa_nick','Semih');localStorage.setItem('fa_gfx','high');localStorage.setItem('sb-test-auth-token',JSON.stringify({access_token:'x.y.z'}))")
    pg.route('**/version.json*',lambda q:q.fulfill(body=json.dumps({'v':VER,'apk':6,'google':1}),content_type='application/json'))
    pg.goto('http://127.0.0.1:%s/index.html'%PORT);pg.wait_for_function("()=>typeof start=='function'&&typeof RG!='undefined'&&window.FA_D&&FA_D.img");pg.wait_for_timeout(700)
    pg.evaluate("()=>{const o=window.setInterval;}")
    for s in ST:
        try:
            for j in SA[s]:
                r=pg.evaluate(j);r is not None and print(json.dumps(r,ensure_ascii=False)[:600],flush=True)
            pg.wait_for_timeout(700 if s=='hk' else 500 if s=='soz' else 2900)
            m=pg.evaluate("()=>{const r=e=>{const b=e.getBoundingClientRect();return[b.left,b.top,b.width,b.height].map(x=>Math.round(x*10)/10)};return{top:r(document.getElementById('top')),sc:[...document.querySelectorAll('#bar .sc')].map(c=>[...r(c),c.className,c.querySelector('small').scrollWidth>c.querySelector('small').clientWidth?'AD KESİK':'']),go:r(document.getElementById('go')),ord:r(document.getElementById('ord'))}}")
            print(s,W,Hh,'top',m['top'],'go',m['go'],'ord',m['ord'],[x for x in m['sc'] if x[5]] or '',flush=True)
            pg.screenshot(path=f'{D}hud/g/{AD}_{s}_{W}.png')
        except Exception as e:print('HATA',s,str(e)[:300],flush=True)
    b.close()
srv.shutdown()
