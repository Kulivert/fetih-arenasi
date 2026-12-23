# mağazada varsayılan ve Epik Fanfar dinletme düğmesi: doğru ses çalıyor mu, ikincisi birinciyi susturuyor mu, sessizde uyarı
import os,sys,json
os.environ['PN']='9891'
exec(open('/tmp/claude-0/s/974029130000/scratchpad/mag/h.py').read())
try:
 with sync_playwright() as p:
    b,pg,errs=ac(p,932,430,own=['mu_epik'],eq={},look={'a':15,'p':None,'f':'fr_anka'})
    pg.evaluate("()=>document.querySelectorAll('.updo,.cfm,.gwc,.nwb,.lkp,.cfb,.shq,.tst,.dlgw,.drg,#updb').forEach(e=>e.remove())")
    [print(x) for x in pg.evaluate("""async()=>{const L=[];mute=false;for(let i=0;i<60&&!(SB.zafer&&SB.mu_epik);i++)await new Promise(r=>setTimeout(r,200));L.push('yüklü '+[!!SB.zafer,!!SB.mu_epik,SB.zafer&&SB.zafer.duration.toFixed(2),SB.mu_epik&&SB.mu_epik.duration.toFixed(2)]);
      const p0=play;window.play=n=>{const o=p0(n);if(o){const s0=o.stop.bind(o);o.stop=t=>{L.push('durdu '+n);s0(t)}}L.push('çal '+n+' '+!!o);return o};
      const bek=t=>new Promise(r=>setTimeout(r,t)),bs=i=>{const e=document.querySelector('[data-p="'+i+'"]');e?e.click():L.push('düğme yok '+i)};
      await shopScreen('mu');await bek(1200);L.push('pv '+[...document.querySelectorAll('[data-p^=mu_]')].map(e=>e.dataset.p).join(' '));
      L.push('-- klasik');bs('mu_klasik');await bek(700);L.push('-- epik');bs('mu_epik');await bek(700);L.push('-- mehter');bs('mu_mehter');await bek(500);L.push('-- klasik');bs('mu_klasik');await bek(300);
      mute=true;L.push('-- sessiz');bs('mu_klasik');await bek(300);L.push('uyarı: '+[...document.querySelectorAll('.tst,.toast,[class*=tst]')].map(e=>e.textContent).join('|'));mute=false;
      return L}""")]
    pg.screenshot(path='/tmp/claude-0/s/974029130000/scratchpad/bask/ses.png')
    if errs:print('HATA',errs[:3])
    b.close()
finally:SRV.kill()
