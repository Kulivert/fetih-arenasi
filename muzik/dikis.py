# gerçek tarayıcı çözücüsünde: döngü başı ile sonu birbirinin aynısı mı, oyundaki gibi çalınca dikişte sıçrama var mı
import base64,json
from playwright.sync_api import sync_playwright
b=base64.b64encode(open('game_yeni.mp3','rb').read()).decode();ML=43.42857142857143
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=br.new_page()
    for sr in(44100,48000):
        r=pg.evaluate('''async([b,ML,sr])=>{const u=Uint8Array.from(atob(b),c=>c.charCodeAt(0));const T=ML+6,c=new OfflineAudioContext(1,Math.round(T*sr),sr),a=await c.decodeAudioData(u.buffer);
        const s=c.createBufferSource(),g=c.createGain();s.buffer=a;s.loop=true;s.loopStart=.15;s.loopEnd=.15+ML;g.gain.setValueAtTime(0,0);g.gain.linearRampToValueAtTime(.28,1.2);s.connect(g);g.connect(c.destination);s.start(0,.15);
        const o=(await c.startRendering()).getChannelData(0);const d=a.getChannelData(0),i0=Math.round(.15*sr),i1=Math.round((.15+ML)*sr);let n=0,x=0,y=0,z=0;for(n=0;n<sr*.3;n++){const p=d[i0+n],q=d[i1+n];x+=p*p;y+=q*q;z+=(p-q)*(p-q)}
        const w=Math.round(.02*sr),lv=[];for(let k=-25;k<25;k++){let e=0;const m=Math.round(ML*sr)+k*w;for(let j=0;j<w;j++)e+=o[m+j]**2;lv.push(Math.round(10*Math.log10(e/w+1e-12)))}
        let mx=0;const m=Math.round(ML*sr);for(let j=-20;j<20;j++)mx=Math.max(mx,Math.abs(o[m+j]-o[m+j-1]));let tm=0;for(let j=2*sr;j<40*sr;j++)tm=Math.max(tm,Math.abs(o[j]-o[j-1]));
        const st=[];for(let k=0;k<12;k++){let e=0;const w2=Math.round(.25*sr);for(let j=0;j<w2;j++)e+=o[k*w2+j]**2;st.push(Math.round(10*Math.log10(e/w2+1e-12)))}
        return{sure:a.duration,fark_dB:10*Math.log10(z/x),dikis_adim:mx,parcadaki_en_buyuk_adim:tm,cevre:lv,acilis:st}}''',[b,ML,sr]);print(sr,json.dumps(r))
    br.close()
