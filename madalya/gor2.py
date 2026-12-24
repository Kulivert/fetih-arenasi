# set, envanter ve çalma anı görüntüleri: python3 -I gor2.py W H PORT KÖK ad
exec(open('/tmp/claude-0/s/974029130000/scratchpad/madalya/gor.py').read().split("O='/tmp")[0])
O='/tmp/claude-0/s/974029130000/scratchpad/madalya/g/';os.makedirs(O,exist_ok=True)
try:
    with sync_playwright() as p:
        b,pg,errs=ac(p,W,H,gold=1800,own=['fr_altin','mu_epik','mu_anka','mu_golge','mu_deniz','av_kurt','jk7','un_bilge'],eq={'un':'un_bilge','mu':'mu_epik'},deals=[['mu_canlar',30,175]],extra="localStorage.setItem('sb-test-auth-token','0123456789');localStorage.setItem('fa_nick','Semih');")
        pg.wait_for_timeout(600);tem="()=>document.querySelectorAll('.cfm,.ovl,#gacv').forEach(e=>e.remove())";pg.evaluate(tem);pg.evaluate("()=>{shopScreen('st')}");pg.wait_for_timeout(1300);pg.screenshot(path=O+AD+'_st.png')
        pg.evaluate("()=>{const e=document.querySelector('.stw');e&&e.click()}");pg.wait_for_timeout(900);pg.screenshot(path=O+AD+'_st2.png')
        pg.evaluate("()=>{shopScreen('mu')}");pg.wait_for_timeout(1100);pg.evaluate("()=>{const c=[...document.querySelectorAll('.sit')].find(e=>/Epik/.test(e.innerText)),x=[...c.querySelectorAll('button')].find(e=>e.querySelector('svg'));window.vicPlay=()=>1;x.click()}");pg.wait_for_timeout(420);pg.screenshot(path=O+AD+'_cal.png');print('çalıyor:',pg.evaluate("()=>[...document.querySelectorAll('.plk.cal img')].map(e=>e.dataset.m)"),pg.evaluate("()=>(document.querySelector('#tst,.tst,.toast')||{}).innerText||''"))
        pg.evaluate("()=>{const b=document.querySelector('.bkb');b&&b.click();setTimeout(()=>OLH.profile(),300);setTimeout(()=>{const e=[...document.querySelectorAll('#menu button')].find(x=>/Envanter/.test(x.innerText));e&&e.click()},1100);setTimeout(()=>{const e=[...document.querySelectorAll('.stb')].find(x=>/Zafer/.test(x.innerText));e&&e.click()},2000)}");pg.wait_for_timeout(2900);pg.screenshot(path=O+AD+'_env.png');print(errs[:4]);b.close()
finally:SRV.kill()
