# eğitimi gerçek dokunuşlarla baştan sona oynar: python3 -I oyna.py PORT KÖK WxH AD zor|menu dogru|yanlis [tahmin] [ölçek]
import sys,subprocess,time,json,os,glob
from playwright.sync_api import sync_playwright
PO,K,WH,AD,MOD,CEV=sys.argv[1:7];TAH=sys.argv[7] if len(sys.argv)>7 else '4500';OL=float(sys.argv[8]) if len(sys.argv)>8 else 1
W,H=map(int,WH.split('x'));HZ=float(os.environ.get('HIZ','1'));D='/tmp/claude-0/s/974029130000/scratchpad/egitim/g/'
for f in glob.glob(D+AD+'_*.png'):os.remove(f)
s=subprocess.Popen(['python3','-m','http.server',PO,'--directory',K],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.6)
VER=open(K+'/version.json').read().split('"v":"')[1].split('"')[0]
DUR="""()=>{const g=q=>document.querySelector(q),v=e=>e&&getComputedStyle(e).display!='none';
 if(g('.eg-b'))return{k:'son',t:g('.eg-c').innerText};
 if(!g('#eg'))return{k:'yok',m:g('#menu').classList.contains('mm')&&v(g('#menu')),blt:!!g('#blt')};
 const q=g('#q');if(v(q)){if(g('#q .sq-k'))return{k:'sayi',t:g('#q .qq')?g('#q .qq').innerText:g('#q .sq-t').innerText};if(!g('#qa'))return{k:'bek',s:1};
  const o=[...document.querySelectorAll('#qa button,#qa .opt,#qa>*')];return{k:'soru',kl:g('#qa').classList.contains('eg-kl'),t:g('#q .qq')?g('#q .qq').innerText:q.innerText.slice(0,80),n:o.length,s:o.map(e=>e.className+'|'+e.innerText.replace(/\\n/g,' ')).slice(0,6)}}
 const p=g('.eg-p');if(p.classList.contains('on')&&!p.classList.contains('yok'))return{k:'panel',w:!!EG.w,kon:p.classList.contains('kon'),t:g('.eg-y>p').innerText.replace(/\\s+/g,' '),b:g('.eg-d span').innerText};
 if(TUT.sec)return{k:'sec',t:g('.eg-s').innerText,l:RG.map((r,k)=>k).filter(k=>!busy&&(ph=='setup'?RG[k].o<0:RG[k].o>0)).map(k=>[k,...scr(k,RG[k].cap?KY:0)])};
 return{k:'bek',s:TK.length}}"""
def tik(g,q,ic=None):
    r=g.evaluate("([q,ic])=>{const e=[...document.querySelectorAll(q)].find(b=>ic==null||b.innerText.trim()==ic);if(!e)return null;const r=e.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}",[q,ic])
    if r:g.mouse.click(*r)
    return bool(r)
def cek(g,ad):
    g.screenshot(path=f'{D}{AD}_{ad}.png')
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':W,'height':H},has_touch=True,service_workers='block',device_scale_factor=OL);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        g.route('https://**/*',lambda r:r.abort());g.route('**/version.json*',lambda r:r.fulfill(json={'v':VER,'apk':6}))
        ls={'fa_nick':'Semih','fa_gqs':'1','fa_rn':'9.99','fa_shopnews2':'1','sb-test-auth-token':json.dumps({'access_token':'x.y.z'})}
        ls['fa_egt' if MOD=='zor' else 'fa_tut']='0' if MOD=='zor' else '1'
        g.add_init_script("window.__K=1;{const s=window.setTimeout;window.setTimeout=(f,m,...a)=>s(f,(m||0)*window.__K,...a)}if(!sessionStorage.__k){sessionStorage.__k=1;for(const[k,v]of Object.entries(%s))try{localStorage.setItem(k,v)}catch(e){}}"%json.dumps(ls))
        g.goto(f'http://127.0.0.1:{PO}/index.html');g.wait_for_timeout(1500 if MOD=='zor' else 2600)
        if MOD!='zor':
            g.evaluate("()=>document.querySelectorAll('.cfm,.ovl,#gacv').forEach(e=>e.remove())");g.evaluate("()=>startTut()")
        if HZ!=1:
            cd=c.new_cdp_session(g);cd.send('Animation.enable');cd.send('Animation.setPlaybackRate',{'playbackRate':HZ});g.evaluate('k=>{window.__K=k}',1/HZ)
        t0=time.time();n=0;son='';bek=t0;U=1 if CEV=='yanlis' else 0;YS={}
        while time.time()-t0<330:
            d=g.evaluate(DUR);k=d['k'];an=f'{time.time()-t0:5.1f}'
            im=json.dumps([k,d.get('t'),d.get('kl')],ensure_ascii=False)
            if im!=son:
                son=im;bek=time.time()
                if k!='bek':print(an,k,(d.get('t') or '').replace('\n',' ')[:170],'| kilit' if d.get('kl') else '',flush=True)
            if k=='son':
                g.wait_for_timeout(2300);cek(g,'zz_son');tik(g,'.eg-b .eg-d');g.wait_for_timeout(2600);cek(g,'zz_menu')
                m=g.evaluate("()=>({menu:document.getElementById('menu').classList.contains('mm')&&getComputedStyle(document.getElementById('menu')).display!='none',eg:!!document.getElementById('eg'),blt:!!document.getElementById('blt'),cls:document.body.className,egt:localStorage.getItem('fa_egt'),tut:localStorage.getItem('fa_tut'),on:TUT.on,mb:getComputedStyle(document.querySelector('#menu .mb')).opacity,st:localStorage.getItem('fa_stats'),kk:Object.keys(localStorage)})")
                print(an,'MENÜ',json.dumps(m,ensure_ascii=False));break
            if k=='yok':
                if time.time()-bek>9:print('EĞİTİM KAYBOLDU',d);cek(g,'zz_yok');break
            elif k=='panel':
                if d['w'] and not d['kon']:n+=1;cek(g,f'{n:02d}');tik(g,'.eg-p .eg-d')
            elif k=='sec' and d['l']:
                g.wait_for_timeout(1300 if n<40 else 200);n+=1;cek(g,f'{n:02d}')
                L=g.evaluate("()=>RG.map((r,k)=>k).filter(k=>{const e=document.querySelectorAll('.can,.hl')[0];return ph=='setup'?(exp(0).includes(k)):(targets(0).includes(k)&&RG[k].o>0)}).map(k=>[k,...scr(k,RG[k].cap?KY:0)])")
                T=g.evaluate("()=>document.querySelector('.eg-s').innerText")
                cap='aşkent' in T
                L=[x for x in L if g.evaluate("k=>RG[k].cap",x[0])==cap] or L
                x=L[0] if not L else (next((q for q in L if q[0]==5),L[-1]))
                g.mouse.click(x[1],x[2]);g.wait_for_timeout(250)
                if g.evaluate("()=>!!TUT.sec"):print(an,'  DOKUNUŞ ALGILANMADI',x,L,g.evaluate("([x,y])=>document.elementsFromPoint(x,y).slice(0,5).map(e=>e.tagName+'#'+e.id+'.'+(e.getAttribute('class')||'')+(e.onclick?'*':''))",[x[1],x[2]]),g.evaluate("()=>[busy,turn,JSON.stringify(HLL)]"),flush=True)
            elif k=='sayi' or k=='soru':
                if not YS.get(son):YS[son]=1;g.wait_for_timeout(1500);n+=1;cek(g,f'{n:02d}');print('   ',d.get('s'));d=g.evaluate(DUR)
                if d['k']!=k:continue
                if d.get('kl'):
                    tik(g,'#q .sq-j');g.wait_for_timeout(900);n+=1;cek(g,f'{n:02d}')
                elif k=='soru':
                    t=d['t'];dg=g.evaluate("t=>{for(const l of Object.values(EGQ))for(const q of l)if(q[0]==t)return q[1];return null}",t)
                    tikla=g.evaluate("([dg,y])=>{const o=[...document.querySelectorAll('#qa button')].filter(e=>!e.disabled&&getComputedStyle(e).visibility!='hidden');if(!o.length)return null;const x=y?o.find(e=>!e.innerText.includes(dg)):o.find(e=>e.innerText.includes(dg));if(!x)return null;const r=x.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}",[dg,CEV=='yanlis' and not YS.get('y:'+t[:12])])
                    if tikla:
                        YS['y:'+t[:12]]=1;g.mouse.click(*tikla);g.wait_for_timeout(1100);n+=1;cek(g,f'{n:02d}');
                        for _ in range(40):
                            if g.evaluate("t=>getComputedStyle(document.querySelector('#q')).display=='none'||!document.querySelector('#q .qq')||document.querySelector('#q .qq').innerText!=t",t):break
                            g.wait_for_timeout(100)
                else:
                    for ch in TAH:
                        tik(g,'#q .sq-k',ch);g.wait_for_timeout(120)
                    g.wait_for_timeout(300);n+=1;cek(g,f'{n:02d}')
                    tik(g,'#q .sq-k.gon');g.wait_for_timeout(900);n+=1;cek(g,f'{n:02d}');g.wait_for_timeout(2200);n+=1;cek(g,f'{n:02d}')
            if time.time()-bek>26:print('TAKILDI',d);cek(g,'zz_takildi');break
            g.wait_for_timeout(120)
        print('hatalar',E,'| kare',n,'| süre',round(time.time()-t0),'| __ce',g.evaluate("()=>window.__ce&&__ce.a"));b.close()
finally:s.kill()
