# Maç ödülü ve kupa kurallarının sunucu testi (supabase-v311.sql ve v315).
# Yerel Postgres'te, oyunun şemasını taşıyan bir deneme veritabanında çalışır. Canlı veritabanında çalıştırılmaz; her senaryo geri alınır.
# Kullanım: python3 -I tests/odul-sql-testi.py "host=/tmp/pg port=5498 user=postgres dbname=deneme"
import json,subprocess,sys
DB=sys.argv[1]
if 'supabase' in DB or 'host=/' not in DB:sys.exit('Yalnızca yerel veritabanı (host=/klasör)')
U=['%08d-0000-4000-8000-00000000abcd'%i for i in range(1,6)];A,B,C,D,E=U
ON="""begin;
create function pg_temp.o(u uuid,q text) returns text language plpgsql as $f$declare z text;begin
 perform set_config('request.jwt.claims',json_build_object('sub',u,'role','authenticated')::text,true),set_config('request.jwt.claim.sub',u::text,true);
 execute 'set local role authenticated';begin execute q into z;exception when others then z:='HATA '||sqlerrm;end;reset role;return z;end$f$;
grant execute on function pg_temp.o(uuid,text) to public;
delete from auth.users where id in (%s);
insert into auth.users(id,email) select x,'t'||n||'@ornek.test' from unnest(array[%s]::uuid[]) with ordinality t(x,n);
insert into public.wallet(id) select unnest(array[%s]::uuid[]) on conflict do nothing;
update public.wallet set gold=0,day=null,earned_today=0,task_today=0 where id in (%s);
"""%((','.join("'%s'"%x for x in U),)*4)
def kos(adim):
    q=ON+'\n'.join(adim)+'\nrollback;'
    r=subprocess.run(['psql',DB,'-X','-q','-A','-t','-v','ON_ERROR_STOP=1'],input=q,capture_output=True,text=True)
    if r.returncode:raise SystemExit('SQL HATASI '+r.stderr[:900]+q[-900:])
    return [x for x in r.stdout.splitlines() if x]
def cag(u,s):return "select pg_temp.o('%s',$q$%s$q$);"%(u,s)
j=lambda o:"'"+json.dumps(o)+"'::jsonb"
def bilet(u,mid,sn):   # sn saniye önce başlamış maç
    m="'%s'"%mid if mid else 'null'
    return ["select 'B'||pg_temp.o('%s',$q$select public.match_open(%s)$q$) \\gset b_"%(u,m)] if 0 else \
      ["do $d$begin perform pg_temp.o('%s',$q$select public.match_open(%s)$q$);end$d$;"%(u,m),"update public.match_tickets set at=now()-interval '%d seconds' where uid='%s' and done is null;"%(sn,u)]
def kapat(u,r):return ["select pg_temp.o('%s',format('select public.match_close(%%L,%%L)',(select id from public.match_tickets where uid='%s' and done is null order by at desc limit 1),%s));"%(u,u,j(r))]
def katil(u,mid,ids,sn=300):return ["do $d$begin perform pg_temp.o('%s',$q$select public.match_join('%s',%s)$q$);end$d$;"%(u,mid,j(ids)),"update public.match_joins set at=now()-interval '%d seconds' where uid='%s' and mid='%s';"%(sn,u,mid)]
def bildir(u,mid,ids,gone=[]):return [cag(u,"select public.report_match%s('%s',%s,%s)"%('4' if len(ids)==4 else '',mid,j(ids),j(gone)))]
def yas(mid,sn):return ["update public.match_reports set created_at=now()-interval '%d seconds' where mid='%s';"%(sn,mid)]
KUPA="select coalesce(jsonb_object_agg(left(uid::text,8),delta),'{}') from public.match_players where mid='%s';"
ACIK=[];IYI=[]
def bak(ad,ok,ek='',kapanan=False):
    (IYI if ok else ACIK).append((ad,kapanan));print(('TAMAM ' if ok else 'HATA  ')+ad,'' if ok else ek,flush=True)
def son(c):
    try:return json.loads(c[-1])
    except Exception:return {'why':' '.join(c)[:300]}
def odul(r,mid=None,sn=300,once=[]):
    o=son(kos(once+bilet(A,mid,sn)+kapat(A,r)));return o
R3=dict(m4=False,el=False,place=1,rg=9,ok=12,fe=3,dw=4);R4=dict(R3,m4=True,rg=8)
# ---- dürüst maçlar: ödül eskisiyle aynı
o=odul(R3);bak('3 kişilik, bot maçı, birinci: 48 altın, 70 TP',(o.get('added'),o.get('xadd'))==(48,70),o)
o=odul(dict(R3,place=3,rg=3,ok=4,fe=0,dw=1));bak('3 kişilik, üçüncü: 14 altın, 28 TP',(o.get('added'),o.get('xadd'))==(14,28),o)
o=odul(dict(R3,place=3,el=True,rg=0,ok=2,fe=0,dw=0));bak('3 kişilik, elenen: 8 altın',(o.get('added'),o.get('xadd'))==(8,20),o)
o=odul(R4,sn=380);bak('Takım Savaşı, kazanan: 56 altın, 70 TP',(o.get('added'),o.get('xadd'))==(56,70),o)
o=odul(dict(R4,rg=0,ok=0,fe=0,dw=0),sn=380);bak('Takım Savaşı, kalesi düşen oyuncu takımıyla kazanır: 40 altın',o.get('added')==40,o)
o=odul(dict(R3,rg=18,ok=25,fe=7,dw=17),sn=300);bak('ölçülen en yüksek dürüst sonuç kabul edilir',(o.get('added'),o.get('xadd'))==(50,70),o)
I3=[A,B,None];on=katil(A,'mac-311-aa',I3)+katil(B,'mac-311-aa',I3)
o=odul(R3,'mac-311-aa',once=on);bak('online 3 kişilik: ödül 1,5 katı (72 altın)',o.get('added')==72,o)
I4=[A,B,C,D];on4=sum([katil(u,'mac-311-ab',I4) for u in I4],[])
o=odul(dict(R4,es=C),'mac-311-ab',380,on4);bak('online Takım Savaşı: ödül 1,5 katı (84 altın)',o.get('added')==84,o)
o=odul(R3,sn=100);bak('150 saniyeden kısa maça ödül yok',o.get('why')=='erken',o)
c=kos(bilet(A,None,300)+["select pg_temp.o('%s',format('select public.match_close(%%L,%%L)',(select id from public.match_tickets where uid='%s' limit 1),%s)) from generate_series(1,2);"%(A,A,j(R3))]);bak('bilet ikinci kez ödül vermez',json.loads(c[-1]).get('dup') is True,c)
# ---- kurallarla bağdaşmayan sonuçlar
def ret(ad,r,mid=None,once=[],sn=300):
    o=odul(r,mid,sn,once);bak('ödül verilmez: '+ad,o.get('added')==0 and not o.get('xadd') and o.get('why')=='tutarsiz',o,True)
ret('3 kişilik maçta bölgesiz birinci',dict(R3,rg=0,ok=0,fe=0,dw=0))
ret('elenmiş ama bölgesi var',dict(R3,el=True,place=2))
ret('haritadakinden çok bölge',dict(R3,rg=40))
ret('bir maçta 40 fetih',dict(R3,ok=40,fe=40),sn=900)
ret('bir maçta 60 doğru',dict(R3,ok=60),sn=900)
ret('doğru cevaptan çok düello',dict(R3,ok=2,fe=1,dw=20))
ret('doğru cevap olmadan fetih',dict(R3,ok=0,fe=6,dw=0))
ret('3 kişilik maç Takım Savaşı olarak bildirildi',R4,'mac-311-aa',on)
ret('Takım Savaşı 3 kişilik olarak bildirildi',R3,'mac-311-ab',on4)
c=kos(bilet(A,None,300)+kapat(A,dict(R3,rg=0))+["select count(*) from public.match_tickets where uid='%s' and done is not null;"%A]+kapat(A,R3)[:0]+["select coalesce(sum(gold),0) from public.wallet where id='%s';"%A]);bak('uyumsuz sonuçta bilet kapanır, altın yazılmaz',c[-2:]==['1','0'],c,True)
o=odul(dict(R3,ok=30),sn=160);c=kos(bilet(A,None,160)+kapat(A,dict(R3,ok=30))+["select ok from public.match_tickets where uid='%s';"%A]);bak('doğru sayısı süreyle sınırlı (160 sn: en çok 20)',int(c[-1])<=20,c,True)
o=odul(R3,'mac-311-aa',once=katil(A,'mac-311-aa',I3)+katil(B,'mac-311-aa',[B,C,None]));bak('birbirini göstermeyen katılımda online çarpanı yok',o.get('added')==48,o,True)
o=odul(R3,'mac-311-aa',once=katil(A,'mac-311-aa',I3));bak('tek kişilik katılımda online çarpanı yok',o.get('added')==48,o)
# ---- kupa
def kupa(ad,adim,mid,f,kap=False):
    c=kos(adim+[KUPA%mid]);k=json.loads(c[-1]);bak('kupa: '+ad,f(k),c[-4:],kap)
a8,b8,c8,d8=[x[:8] for x in I4];M='mac-311-aa';H=[A,B,C];o3=sum([katil(u,M,H) for u in H],[]);M4='mac-311-ab'
kupa('iki gerçek oyuncu aynı sonucu bildirdi, hemen yazılır',on+bildir(A,M,I3)+bildir(B,M,I3),M,lambda k:k.get(a8,0)>0 and k.get(b8)==0)
kupa('üç gerçek oyuncu aynı sonucu bildirdi, hemen yazılır',o3+bildir(A,M,H)+bildir(B,M,H)+bildir(C,M,H),M,lambda k:k.get(a8,0)>0 and k.get(c8)==-20)
kupa('üçüncü oyuncu sessiz kaldı, 4 saniye sonra yazılır',o3+bildir(A,M,H)+bildir(B,M,H)+yas(M,5)+bildir(A,M,H),M,lambda k:k.get(c8)==-20)
kupa('Takım Savaşı, dört oyuncu aynı sonucu bildirdi',on4+sum([bildir(u,M4,I4) for u in I4],[]),M4,lambda k:k.get(a8,0)>0 and k.get(d8)==-15)
kupa('oyundan çıkan oyuncu kaybeder (sessiz)',o3+bildir(A,M,H,[C])+bildir(B,M,H,[C])+yas(M,5)+bildir(B,M,H,[C]),M,lambda k:k.get(c8)==-20)
kupa('tek taraflı bildirim yazılmaz',on+bildir(A,M,I3)+yas(M,9)+bildir(A,M,I3),M,lambda k:not k)
kupa('katılım kaydı tek kişiyse yazılmaz',katil(A,M,I3)+bildir(A,M,I3)+bildir(B,M,I3),M,lambda k:not k)
kupa('üçüncü oyuncu farklı sonuç bildirdi, yazılmaz',o3+bildir(C,M,[C,A,B])+bildir(A,M,H)+bildir(B,M,H)+yas(M,9)+bildir(A,M,H),M,lambda k:not k,True)
kupa('üçüncü oyuncunun farkı 4 saniye içinde gelirse de yazılmaz',o3+bildir(A,M,H)+bildir(B,M,H)+bildir(C,M,[C,A,B])+yas(M,9)+bildir(A,M,H),M,lambda k:not k,True)
kupa('kaybetti denen oyuncunun maç kaydı kazandı diyor, yazılmaz',o3+bilet(C,M,300)+kapat(C,dict(R3))+bildir(A,M,H)+bildir(B,M,H)+yas(M,9)+bildir(A,M,H),M,lambda k:not k,True)
kupa('çıktı denen oyuncu maçı bitirmiş, yazılmaz',o3+bilet(C,M,300)+kapat(C,dict(R3,place=3))+bildir(A,M,H,[C])+bildir(B,M,H,[C])+yas(M,9)+bildir(A,M,H,[C]),M,lambda k:not k,True)
kupa('Takım Savaşı, bir oyuncu farklı bildirdi, yazılmaz',on4+bildir(D,M4,[B,D,A,C])+bildir(A,M4,I4)+bildir(C,M4,I4)+yas(M4,9)+bildir(A,M4,I4),M4,lambda k:not k,True)
kupa('ödül kayıtları uyumluysa yazılır',on+bilet(A,M,300)+kapat(A,R3)+bilet(B,M,300)+kapat(B,dict(R3,place=2))+bildir(A,M,I3)+bildir(B,M,I3),M,lambda k:k.get(a8,0)>0)
kupa('Takım Savaşı katılımıyla 3 kişilik bildirim yazılmaz',on4+bildir(A,M4,H)+bildir(B,M4,H)+bildir(C,M4,H),M4,lambda k:not k,True)
kupa('150 saniyeden kısa maça yazılmaz',katil(A,M,I3,60)+katil(B,M,I3,60)+bildir(A,M,I3)+bildir(B,M,I3),M,lambda k:not k)
o=odul(R3,M,once=on+bildir(A,M,[B,A,None])+bildir(B,M,[B,A,None]));bak('onaylı sonuçta ikinci olan, birinci ödülü alamaz (33 + 1,5 kat)',o.get('added')==50,o,True)
# kalesi düşüp çıkan oyuncu (match_late) eskisi gibi çalışır
L=on4+bilet(C,M4,380)+["select pg_temp.o('%s',format('select public.match_late(%%L,%%L)',(select id from public.match_tickets where uid='%s'),%s));"%(C,C,j(dict(m4=True,ok=3,fe=0,dw=1,rg=0)))]+bilet(A,M4,380)+kapat(A,dict(R4,es=C))+["select pg_temp.o('%s',format('select public.match_late(%%L)',(select id from public.match_tickets where uid='%s')));"%(C,C)]
c=kos(L);o=json.loads(c[-1]);bak('Takım Savaşı, çıkan oyuncu takımıyla kazanır: 60 altın',o.get('added')==60 and o.get('place')==1 and json.loads(c[0]).get('wait') is True,c)
# ---- teslim olma ve rakipsiz kalma (v315). Oda kaydı gerçek işlevlerle değişir; y: kaç saniyedir ses yok
OD3='00000000-0000-4000-8000-0000000000d3';OD4='00000000-0000-4000-8000-0000000000d4'
def oda(o,us):return ["insert into public.profiles(id,nick) select u.id,'Deneme'||row_number() over() from auth.users u where u.id in (%s) on conflict do nothing;"%','.join("'%s'"%u for u in us),
    "insert into public.odalar(id,kod,mod,surum,durum,sahip) values('%s','kod%s',%d,'1.0','oyun',1);"%(o,o[-2:],len(us))]+["insert into public.oda_uyeleri(oda,n,uid) values('%s',%d,'%s');"%(o,i+1,u) for i,u in enumerate(us)]
def teslim(u,o):return ["do $d$begin if pg_temp.o('%s',$q$select public.oda_teslim('%s')$q$)<>'true' then raise exception 'teslim';end if;end$d$;"%(u,o)]
def erken(u,o):return [x.replace("')$q$)","',true)$q$)") for x in teslim(u,o)]
def cikti(u,o,y=40):return ["do $d$begin perform pg_temp.o('%s',$q$select public.oda_cik('%s')$q$);end$d$;"%(u,o)]+sessiz(u,o,y)
def sessiz(u,o,y):return ["update public.oda_uyeleri set nabiz=now()-interval '%d seconds' where oda='%s' and uid='%s';"%(y,o,u)]
o4=oda(OD4,I4)+on4;O3=oda(OD3,H)+o3;O2=oda(OD3,[A,B])+on
tek=lambda u,m,ids,g=[]:bildir(u,m,ids,g)+yas(m,5)+bildir(u,m,ids,g)
kupa('2v2, iki rakip teslim oldu: tek takımın bildirimi yeter, normal yenilgi',o4+teslim(C,OD4)+teslim(D,OD4)+tek(A,M4,I4),M4,lambda k:k.get(a8,0)>=20 and k.get(b8,0)>=20 and k.get(c8)==-15 and k.get(d8)==-15)
kupa('2v2, iki rakip çıktı ve 30 saniyedir yok: kupa yazılır',o4+cikti(C,OD4)+cikti(D,OD4)+tek(A,M4,I4,[C,D]),M4,lambda k:k.get(a8,0)>=20 and k.get(c8)==-15)
kupa('2v2, rakipler yeni çıktı (10 saniye): yazılmaz',o4+cikti(C,OD4,10)+cikti(D,OD4,10)+tek(A,M4,I4,[C,D]),M4,lambda k:not k)
kupa('2v2, rakiplerden biri hâlâ odada: yazılmaz',o4+teslim(C,OD4)+tek(A,M4,I4),M4,lambda k:not k)
kupa('2v2, rakipler odada, tek taraflı bildirim: yazılmaz',o4+tek(A,M4,I4),M4,lambda k:not k)
kupa('2v2, teslim olanın takımı sonra kazandı: o yine yenilmiş sayılır',o4+teslim(A,OD4)+bilet(A,M4,380)+kapat(A,dict(R4,place=2))+bildir(B,M4,I4)+bildir(C,M4,I4)+yas(M4,5)+bildir(B,M4,I4),M4,lambda k:k.get(a8)==-15 and k.get(b8,0)>=20 and k.get(c8)==-15)
kupa('3 kişilik, son rakip teslim oldu: ikinci sayılır, kupa kaybetmez',O3+cikti(C,OD3)+teslim(B,OD3)+tek(A,M,H,[C]),M,lambda k:k.get(a8,0)>=25 and k.get(b8)==0 and k.get(c8)==-20)
kupa('iki kişi + bot, rakip teslim oldu',O2+teslim(B,OD3)+tek(A,M,I3),M,lambda k:k.get(a8,0)>=15 and k.get(b8)==0)
kupa('teslim olan, çıkanlar listesinde gönderilse de ayrılmış sayılmaz',O2+teslim(B,OD3)+tek(A,M,I3,[B]),M,lambda k:k.get(b8)==0)
kupa('teslim olan başka sonuç bildirdi: yazılmaz',O2+teslim(B,OD3)+bildir(B,M,[B,A,None])+tek(A,M,I3),M,lambda k:not k,True)
kupa('2v2, iki rakip erken bıraktı: kazanan alır, bırakanlar ayrılmış sayılır',o4+erken(C,OD4)+erken(D,OD4)+tek(A,M4,I4,[C,D]),M4,lambda k:k.get(a8,0)>=20 and k.get(c8)==-15 and k.get(d8)==-15)
kupa('3 kişilik, erken bırakan ayrılmış sayılır',O3+erken(B,OD3)+erken(C,OD3)+tek(A,M,H,[B,C]),M,lambda k:k.get(a8,0)>=25 and k.get(b8)==-20 and k.get(c8)==-20)
c=kos(O3+erken(B,OD3)+[cag(B,"select public.oda_gir('kodd3','1.0')"),cag(A,"select public.oda_nabiz('%s')"%OD3)]);bak('erken bırakan da dönemez, üyeler 2 olarak görür',json.loads(c[0]).get('hata')=='teslim' and [x['t'] for x in json.loads(c[1])['uye']]==[0,2,0],c)
c=kos(O3+teslim(B,OD3)+[cag(B,"select public.oda_gir('kodd3','1.0')"),cag(B,"select public.oda_nabiz('%s')"%OD3),"select sahip from public.odalar where id='%s';"%OD3]);bak('teslim olan aynı odaya dönemez',json.loads(c[0]).get('hata')=='teslim' and json.loads(c[1]).get('hata')=='cikti' and c[2]=='1',c)
c=kos(O3+teslim(A,OD3)+["select sahip||' '||ep||' '||durum from public.odalar where id='%s';"%OD3,cag(C,"select public.oda_nabiz('%s')"%OD3)]);u=json.loads(c[1])['uye'];bak('oda sahibi teslim oldu: sahiplik geçer, üyeler görür',c[0]=='2 2 oyun' and [x['t'] for x in u]==[1,0,0],c)
c=kos(O3+cikti(B,OD3,1)+[cag(B,"select public.oda_gir('kodd3','1.0')")]);bak('teslim olmadan çıkan dönebilir',json.loads(c[0]).get('ben')==2,c)
c=kos(O3+["update public.odalar set durum='lobi' where id='%s';"%OD3,cag(B,"select public.oda_teslim('%s')"%OD3),cag(E,"select public.oda_teslim('%s')"%OD3)]);bak('oyun başlamadan ya da üye olmadan teslim olunmaz',c[0]=='false' and c[1].startswith('HATA') or c==['false','false'],c)
o=odul(dict(R4,place=2,es=C),M4,380,o4+teslim(A,OD4));bak('teslim olan yenilen ödülünü alır',o.get('added',0)>0 and o.get('place',2)==2,o)
k=[x for x in ACIK if x[1]];d=[x for x in ACIK if not x[1]]
print('SONUÇ:','TAMAM' if not ACIK else '%d kural eksik, %d dürüst senaryo hatalı'%(len(k),len(d)),'| %d senaryo'%(len(ACIK)+len(IYI)));sys.exit(1 if ACIK else 0)
