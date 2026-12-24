(o)=>{ // maç sonu denemesi: o={w:kazanan, x:1 (altın, TP, kupa), on:online düğme hâli}
 document.querySelectorAll('.ovl,.jsel,.rkg').forEach(e=>e.remove());bulAc();MAC.q=18;MAC.ok=13;MAC.m=5;MAC.f=4;MAC.s=3;MAC.y=1;
 RG.forEach((r,j)=>{r.o=j%(M4?2:3);r.v=200+j*20});draw();GID++;showEnd(o.w,o.w?3100:3400,o.el);const en=document.querySelector('.ovl.end .enb'),eb=en.querySelector('.eb'),ek=h=>eb.insertAdjacentHTML('beforebegin',h);
 if(o.x){ek('<div class="xpn"><span class="plb">7</span><div class="plr"><small><b>+46 TP</b><em>120 / 400</em></small><div class="plt"><i style="width:30%"></i></div></div></div>');ek('<div class="gnp"><span class="gni">'+GC(18)+'</span><b>+24</b><small>altın kazandın</small></div>')}
 if(o.on){const b=eb.querySelector('.b1'),y=eb.querySelector('.b3');y&&y.remove();b.textContent=o.on;o.c&&b.classList.add(o.c);b.disabled=!!o.d;[...document.querySelectorAll('.end .mskv')].forEach((v,i)=>{if(i==1)v.insertAdjacentHTML('beforeend','<i class="rvp">Rövanş</i>');if(i==2)v.insertAdjacentHTML('beforeend','<i class="rvp rvg">Ayrıldı</i>')})}
}
