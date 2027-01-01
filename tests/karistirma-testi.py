# Şıklar ve jokerler eşit karışıyor mu? Karıştırıcının kendisi ve gerçek soru ekranları binlerce kez çalıştırılıp doğru cevabın her konuma düşme oranı ölçülür (~30 sn).
# Kullanım: python3 -I tests/karistirma-testi.py
#  1) kaynak: sort içinde rastgele karşılaştırma kalmadı, izleyici ekranları karistir kullanıyor, online konuğa giden sıra (qSade) alfabetik
#  2) karistir: 2, 3, 4 ve 5 öğede her öğe her konuma eşit düşer, 4 öğenin 24 dizilişi eşit çıkar, öğe kaybolmaz
#  3) askMC, watchMC ve Seri Modu: doğru cevap dört konuma eşit düşer
#  4) 50/50: her zaman 2 yanlış şık elenir, doğru cevap hiç elenmez, üç yanlış eşit sıklıkta elenir
import functools,glob,http.server,os,re,sys,threading
from playwright.sync_api import sync_playwright
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));hata=0
def ol(ad,ok,ek=''):
    global hata;hata+=not ok;print('TAMAM' if ok else 'HATA ',ad,ek)
yuz=lambda L:' '.join('%%%.2f'%(100*x) for x in L)
esit=lambda L,sap:all(abs(x-1/len(L))<=sap for x in L)
K={os.path.basename(p):open(p,encoding='utf-8').read() for p in glob.glob(KOK+'/js/*.js')}
kot=[(n,s.count('\n',0,m.start())+1) for n,s in K.items() for m in re.finditer(r'\.sort\(\s*(?:\(\s*\w*\s*(?:,\s*\w+\s*)?\)|\w+)\s*=>\s*(?:\.5|0\.5)?\s*-?\s*Math\.random\(\)',s)]
ol('sort içinde rastgele karşılaştırma yok',not kot,kot or '')
for n,f in(('oyun.js','watchMC'),('oyun.js','askMC'),('cevrimici.js','specQ')):
    i=K[n].index('function %s('%f);ol('%s şıkları karistir ile dizer'%f,'o=karistir(q.slice(1))' in K[n][i:i+900])
m=re.search(r'qSade=[^;]*;|function qSade\([^\n]*',K['cevrimici.js']);ol('qSade alfabetik sıralamayı koruyor',bool(m) and 'sort(' in m[0] and 'random' not in m[0] and 'karistir' not in m[0])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=KOK));threading.Thread(target=S.serve_forever,daemon=True).start();U='http://127.0.0.1:%d/index.html'%S.server_address[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None,args=['--no-sandbox','--mute-audio']);g=b.new_page(viewport={'width':844,'height':390});SH=[]
    g.on('pageerror',lambda e:'accounts.google.com' in (e.stack or '') or SH.append(str(e)));g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g.add_init_script("localStorage.setItem('fa_egt','1');localStorage.setItem('fa_tut','1')");g.goto(U);g.wait_for_function("()=>typeof askMC=='function'&&typeof Q!='undefined'&&document.readyState=='complete'",timeout=30000);g.wait_for_timeout(1500)
    if g.evaluate("()=>typeof karistir")=='function':
        for n in(2,3,4,5):
            r=g.evaluate("""n=>{const N=400000,c=Array.from({length:n},()=>Array(n).fill(0)),d={};let boz=0;for(let t=0;t<N;t++){const a=[...Array(n).keys()],b=karistir(a);if(b!==a||b.length!=n)boz++;let h=0;for(let i=0;i<n;i++){c[b[i]][i]++;h|=1<<b[i]}if(h!=(1<<n)-1)boz++;if(n==4){const k=b.join('');d[k]=(d[k]||0)+1}}return{c:c.map(r=>r.map(x=>x/N)),d:Object.values(d).map(x=>x/N),boz}}""",n)
            ol('karistir, %d öğe: her öğe her konuma eşit düşer'%n,all(esit(x,.005) for x in r['c']) and not r['boz'],'ilk öğe: '+yuz(r['c'][0]))
            if n==4:ol('4 öğenin 24 dizilişi eşit çıkar',len(r['d'])==24 and esit(r['d'],.003),'en az %%%.2f, en çok %%%.2f (eşiti %%4.17)'%(100*min(r['d']),100*max(r['d'])))
        ol('boş ve tek öğeli dizi bozulmaz',g.evaluate("()=>karistir([]).length==0&&karistir(['a'])[0]=='a'"))
    else:ol('karistir tanımlı',False)
    # gerçek ekran kodu: şıklar çizilmek üzereyken sıra okunur, çizim yapılmaz
    OLC="""([f,N])=>{const sq=sqMC,si=Storage.prototype.setItem,y=[0,0,0,0],q=['Deneme sorusu','Doğru','Yanlış bir','Yanlış iki','Yanlış üç'];Storage.prototype.setItem=()=>{};sqMC=(d,v,z,q,b,o)=>{y[o.indexOf(q[1])]++;throw 'dur'};const cb=()=>{};cb.mac=1;
     try{for(let i=0;i<N;i++)try{f=='askMC'?askMC('<span class="qq">x</span>',q,cb,null,null,false,null,{r:'a',a:0,d:1}):watchMC(1,1,2,true,false,q,cb)}catch(e){if(e!=='dur')throw e}}finally{sqMC=sq;Storage.prototype.setItem=si}return y.map(x=>x/N)}"""
    for f,ad in(('askMC','maç sorusu (askMC)'),('watchMC','izlenen soru (watchMC)')):
        r=g.evaluate(OLC,[f,40000]);ol(ad+': doğru cevap dört konuma eşit düşer',esit(r,.012),yuz(r))
    r=g.evaluate("""()=>{const y=[0,0,0,0],N=2000,k=document.createElement('i'),ic=x=>{k.innerHTML=x;return k.innerHTML},c=new Map(Q.map(q=>[ic(q[0]),q]));let yok=0;
     for(let i=0;i<N;i++){serieOpen();const e=document.querySelector('.srl'),q=c.get(e.querySelector('.sq-t').innerHTML),n=q?[...e.querySelectorAll('.sra button')].findIndex(b=>b.innerHTML.includes(ic(q[1]))):-1;n<0?yok++:y[n]++;e.querySelector('.srx').click()}return y.map(x=>x/(N-yok)).concat(yok)}""");yok=r.pop()
    ol('Seri Modu: doğru cevap dört konuma eşit düşer',yok<20 and esit(r,.045),yuz(r))
    r=g.evaluate("""()=>{const jb=jkBar,si=Storage.prototype.setItem,N=3000,q=['Deneme sorusu','Doğru','Yanlış bir','Yanlış iki','Yanlış üç'],y={},R={iki:0,dogru:0,send:0};let use=null,gon=null;jkBar=(d,o)=>{use=o.use};Storage.prototype.setItem=()=>{};const cb=()=>{};cb.mac=1;
     try{for(let i=0;i<N;i++){gon=null;askMC('<span class="qq">x</span>',q,cb,null,null,false,{av:{},send:(k,x)=>{gon=x}},{r:'a',a:0,d:1});use(0);const e=[...document.querySelectorAll('#qa button')].filter(b=>b.disabled&&b.classList.contains('el')).map(b=>b.dataset.a);if(e.length==2)R.iki++;if(e.includes(q[1]))R.dogru++;if(gon&&gon.length==2&&gon.every(a=>e.includes(a)))R.send++;e.forEach(a=>y[a]=(y[a]||0)+1);clearInterval(window.QI);stopTick()}}finally{jkBar=jb;Storage.prototype.setItem=si;document.getElementById('q').style.display='none'}R.y=Object.values(y).map(x=>x/N/2);R.N=N;return R}""")
    ol('50/50: her zaman 2 şık elenir, doğru cevap hiç elenmez, rakibe aynı iki şık gider',r['iki']==r['send']==r['N'] and r['dogru']==0,'%d deneme'%r['N'])
    ol('50/50: üç yanlış eşit sıklıkta elenir',len(r['y'])==3 and esit(r['y'],.03),yuz(r['y']));ol('sayfa hatası yok',not SH,SH[:3] or '');b.close()
print('SONUÇ:','TAMAM' if not hata else 'HATA');sys.exit(1 if hata else 0)
