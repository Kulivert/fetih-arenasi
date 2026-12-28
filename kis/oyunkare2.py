# kış görünümü için site görüntüleri: oyunkare2.py KÖK sahne|mac|online SAAT
import sys
s=open('/tmp/claude-0/s/974029130000/scratchpad/site3/oyunkare.py',encoding='utf-8').read()
sa=float(sys.argv[3])
s=s.replace("args=['--no-sandbox']","args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']")
s=s.replace("g and c.add_init_script(GIR)","c.add_init_script(SAAT);g and c.add_init_script(GIR)")
s=s.replace('GIR="','SAAT="window.__gkZor=1;localStorage.setItem(\'fa_shopnews2\',\'1\');localStorage.setItem(\'fa_rn\',\'9999\');localStorage.setItem(\'fa_gqs\',\'1\');{const d=Date.now.bind(Date),n=d(),g=Math.floor((n+108e5)/864e5)*864e5-108e5+%f*36e5-n;Date.now=()=>d()+g}"\nGIR="'%sa,1)
s=s.replace(".gr-l,.gr-a,.mver,#vsp,.gr-k>u{display:none!important}",".gr-l,.gr-a,.mver,#vsp,.gr-d{display:none!important}").replace("q.wait_for_timeout(4500);q.add_style","q.wait_for_function(\"()=>GOK.hz&&document.querySelector('#gir .anm-c')\",timeout=20000);q.wait_for_timeout(5000);q.add_style")
s=s.replace("    if 'mac' in NE:","    if 'online' in NE:\n        q=ac(932,430,2,True);q.wait_for_selector('#menu.mm',timeout=15000);q.wait_for_timeout(2500);q.evaluate(SIL);q.evaluate(\"()=>{const b=[...document.querySelectorAll('#menu button')].find(e=>/Online/.test(e.textContent)&&e.textContent.trim().length<14);b.click()}\");q.wait_for_timeout(2500);q.evaluate(SIL);q.wait_for_timeout(300);q.screenshot(path=O+'online.png');q.context.close()\n    if 'mac' in NE:")
if len(sys.argv)>4: # tanıtım sahnesi: ufuk biraz aşağıda, üstte logo için gökyüzü kalır
    s=s.replace("q=c.new_page()","c.route('**/js/gok.js*',lambda r:r.fulfill(body=open(KOK+'/js/gok.js',encoding='utf-8').read().replace('oy=-.115*h','oy=%s*h'),content_type='application/javascript'));q=c.new_page()"%sys.argv[4])
exec(compile(s,'oyunkare','exec'))
