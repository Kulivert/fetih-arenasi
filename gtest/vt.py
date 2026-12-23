# Kupa Vitrini görsel denemesi: python3 -I vt.py <klasör>
import re,sys,os,json
G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
src=open(G+'/gw.py',encoding='utf-8').read()
src=src.replace("os.path.dirname(os.path.abspath(__file__))","'%s'"%G).replace("PORT=8771","PORT=8779")
i=src.index("with sync_playwright()")
exec(compile(src[:i],'gw','exec'))
ST={'cups':1315,'tier':'gumus','rank':1,'games':42,'wins':23,'streak':2,'best_streak':4,'best_cups':1342,'season':1,'season_end':'2026-12-31T21:00:00Z','now':'2026-12-21T19:00:00Z','nick':'Dr.Joehn','badges':[{'code':c,'season':0} for c in ['ilk_oyun','ilk_zafer','g10','o25','seri3','bronz','gumus']]}
LEG=dict(ST,cups=1910,tier='efsane',best_cups=1950,wins=130,games=210,best_streak=9,streak=6,season=4,badges=[{'code':c,'season':0} for c in ['ilk_oyun','ilk_zafer','g10','g50','g100','o25','o100','seri3','seri5','bronz','gumus','altin','elmas','efsane']]+[{'code':'sezon_katilim','season':1},{'code':'sezon_top10','season':1},{'code':'sezon_top10','season':2},{'code':'sezon_sampiyon','season':3}])
NEW=dict(ST,cups=1000,tier='acemi',rank=None,games=0,wins=0,streak=0,best_streak=0,best_cups=1000,nick='Yeni Oyuncu',badges=[])
def open_(p,data,w,h,extra='',dsf=2):
    global FAKE
    F=FAKE.replace("const rpc=async(n,a)=>{","const rpc=async(n,a)=>{if(n==='my_stats'||n==='player_card')return{data:window.__stats,error:null};if(n==='badge_rewards')return window.__nosql?{data:null,error:{message:'yok'}}:{data:{prizes:{ilk_oyun:[20,25],ilk_zafer:[30,50],g10:[75,100],g50:[200,300],g100:[400,600],o25:[75,100],o100:[250,400],seri3:[50,75],seri5:[125,150],bronz:[50,50],gumus:[75,150],altin:[125,250],elmas:[200,400],efsane:[300,600],sezon_katilim:[50,100],sezon_top10:[150,250],sezon_top3:[250,400],sezon_sampiyon:[500,750]},claimed:window.__cl||[]},error:null};if(n==='claim_badges'){(window.__cb=window.__cb||[]).push(a||{});return{data:window.__fz?{frozen:true,n:0,added:0,xp_added:0}:{n:1,added:75,xp_added:100,xp:350,level:3,up:false,reward:0,gold:185},error:null}}if(n==='season_board')return{data:{season:1,season_end:'2026-12-31T21:00:00Z',now:'2026-12-21T19:00:00Z',top:[]},error:null};if(n==='friend_board')return{data:{season:1,season_end:'2026-12-31T21:00:00Z',now:'2026-12-21T19:00:00Z',rows:[]},error:null};",1)
    assert F!=FAKE;o=FAKE;globals()['FAKE']=F
    st={'users':{'u1':{'id':'u1','email':'a@gmail.com','app_metadata':{'provider':'google','providers':['google']},'user_metadata':{},'identities':[{'id':'g','identity_id':'g','user_id':'u1','provider':'google','identity_data':{'sub':'s','email':'a@gmail.com'}}]}},'profiles':{'u1':{'nick':data['nick']}},'looks':{'u1':{'avatar':'','photo':None}},'gb':1}
    b,pg,errs=run(p,'vt',seed={'st':st,'ses':ses(st['users']['u1'])},w=w,h=h,extra="window.__stats=%s;"%json.dumps(data)+extra)
    globals()['FAKE']=o
    return b,pg,errs
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    try:
        with sync_playwright() as p:
            b,pg,errs=open_(p,ST,844,390)
            pg.evaluate("OLH.vitrin()");pg.wait_for_timeout(1500);pg.screenshot(path=out+'/eski.png');print(errs)
            b.close()
    finally: SRV.kill()
