# gerçek duruma yakın: oturum anahtarı var, giriş ekranı hiç açılmaz. python3 -I dene2.py KÖK etiket [en boy]...
import sys,re,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
K,ET=sys.argv[1:3];EB=[tuple(map(int,x.split('x'))) for x in sys.argv[3:]] or [(932,430),(1920,950)]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if 'version.json' in s.path:
            b=json.dumps({'v':'9.99','apk':6,'google':1}).encode();s.send_response(200);s.send_header('content-type','application/json');s.send_header('content-length',str(len(b)));s.end_headers();s.wfile.write(b);return
        return super().do_GET()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=K));threading.Thread(target=sv.serve_forever,daemon=True).start()
INI="try{localStorage.setItem('fa_nick','Deneme');localStorage.setItem('fa_tut','1');localStorage.setItem('fa_egt','1');localStorage.setItem('fa_gqs','1');localStorage.setItem('sb-x-auth-token','{\"x\":\"0123456789\"}')}catch(e){}"
OLC="""()=>{const b=document.getElementById('updb');if(!b)return{yok:1};const r=b.getBoundingClientRect(),zin=[];const P=[[.5,.5],[.1,.5],[.9,.5],[.5,.15],[.5,.85]].map(([x,y])=>{const X=r.left+r.width*x,Y=r.top+r.height*y,e=document.elementFromPoint(X,Y);return e?(b.contains(e)?'DÜĞME':e.tagName+'.'+(e.className.baseVal??e.className)+'#'+e.id):'dışarıda'});for(let e=b;e&&e!==document;e=e.parentElement)zin.push(e.tagName+'.'+e.className+':'+getComputedStyle(e).pointerEvents);return{govde:document.body.className,r:[r.left,r.top,r.width,r.height].map(Math.round),P,zin,al:document.elementsFromPoint(r.left+r.width/2,r.top+r.height/2).slice(0,5).map(e=>e.tagName+'.'+(e.className.baseVal??e.className)),diger:[...document.querySelectorAll('#menu .anm-o button')].map(x=>{const q=x.getBoundingClientRect(),e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return x.textContent.slice(0,14)+':'+(e&&x.contains(e))})}}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in EB:
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block');c.route(re.compile('^https://'),lambda r:r.abort());c.add_init_script(INI);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:160]))
        g.goto('http://127.0.0.1:%d/index.html'%sv.server_address[1]);g.wait_for_timeout(4500)
        print('açık pencereler',g.evaluate("()=>[...document.querySelectorAll('.ovl,.shq,.cfm,#gir')].map(e=>e.className+'#'+e.id)"));g.evaluate("()=>{document.querySelectorAll('.ovl').forEach(e=>e.remove())}");g.wait_for_timeout(800)
        z=g.evaluate(OLC);print(ET,w,h,json.dumps(z,ensure_ascii=False),er)
        if len(sys.argv)>3 and '--kural' in sys.argv:pass
        print('   öğe:',json.dumps(g.evaluate("()=>{const b=document.getElementById('updb');const f=e=>({html:e.outerHTML.slice(0,160),inert:e.inert,inertAttr:e.hasAttribute('inert'),dis:e.disabled,an:e.getAnimations().map(a=>[a.animationName||a.transitionProperty,a.playState,JSON.stringify(a.effect.getKeyframes()).slice(0,300)]),cs:['pointerEvents','visibility','opacity','animationName','interactivity'].map(k=>k+'='+getComputedStyle(e)[k])});return[f(b),f(b.parentElement)]}"),ensure_ascii=False))
        cd=c.new_cdp_session(g);cd.send('DOM.enable');cd.send('CSS.enable');d=cd.send('DOM.getDocument');n=cd.send('DOM.querySelector',{'nodeId':d['root']['nodeId'],'selector':'#updb'})['nodeId']
        if n:
            M=cd.send('CSS.getMatchedStylesForNode',{'nodeId':n})
            for R in M['matchedCSSRules']:print('   tüm:',R['rule']['selectorList']['text'][:160],'|',R['rule'].get('origin'),'|',R['rule']['style'].get('cssText','')[:260].replace('\n',' '))
            for i,h2 in enumerate(M.get('inherited',[])[:2]):
                for R in h2['matchedCSSRules']:
                    if 'pointer' in R['rule']['style'].get('cssText',''):print('   miras',i,R['rule']['selectorList']['text'][:120],'|',R['rule']['style']['cssText'][:200])
            for R in cd.send('CSS.getMatchedStylesForNode',{'nodeId':n})['matchedCSSRules']:
                for q in R['rule']['style']['cssProperties']:
                    if q['name']=='pointer-events':print('   kural:',R['rule']['selectorList']['text'][:200],'->',q['value'])
        if not z.get('yok'):
            g.evaluate("()=>{window.__t=0;window.updRun=()=>{window.__t++}}")
            g.mouse.click(z['r'][0]+z['r'][2]/2,z['r'][1]+z['r'][3]/2);g.wait_for_timeout(700);print('  tıklama sonrası',g.evaluate("()=>({t:window.__t,updo:!!document.querySelector('.updo')})"))
        g.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/gnc/%s_g_%d.png'%(ET,w));c.close()
    b.close()
