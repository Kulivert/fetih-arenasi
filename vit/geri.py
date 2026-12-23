# Geri tuşu yolları: her adımdan sonra hangi ekranda olduğumuzu yazar
G='/tmp/claude-0/s/974029130000/scratchpad/gtest'
exec(compile(open(G+'/vt2.py',encoding='utf-8').read().split("if __name__")[0].replace('PORT=8781','PORT=8787'),'vt','exec'))
EKR="""()=>{const q=s=>document.querySelector('#menu '+s);if(q('.vxt'))return'Kariyer';if(q('.pcard .pfe'))return'Profil';if(q('#rkl'))return'Sıralama';const t=q('.wt b');return t?t.textContent:'Ana menü'}"""
CL="document.querySelectorAll('.ovl,.coach,#tut,.updo,#gask').forEach(e=>e.remove());"
def yol(pg,ad,basla,adimlar):
    pg.evaluate(CL+basla);pg.wait_for_timeout(1300);iz=[pg.evaluate(EKR)]
    for a in adimlar:
        sel={'K':'.pgd .mi >> nth=0','S':'.pgd .mi >> nth=1','I':'.pgd .mi >> nth=2','U':'.pgd .mi >> nth=3','g':'.bkb','kk':'.wr .mi >> nth=0','vrk':'.vrk >> nth=0','roz':'.vxt [data-t=roz]','sez':'.vxt [data-t=sez]','lig':'.vxt [data-t=lig]','vgo':'.vgo','gen':'.tabs [data-t=g]','oy':'.rk1[data-u]:not(.me) >> nth=0'}[a]
        l=pg.locator('#menu '+sel)
        if not l.count():iz.append(a+': YOK');break
        l.first.click();pg.wait_for_timeout(1100);iz.append(a+'→'+pg.evaluate(EKR))
    print(ad,' | ',' '.join(iz))
try:
  with sync_playwright() as p:
    b,pg,errs=open_(p,ST,844,390)
    P='OLH.profile()'
    yol(pg,'kariyer',P,['K','g'])
    yol(pg,'kariyer sekmeler',P,['K','roz','sez','g'])
    yol(pg,'kariyer>sıralama>geri>geri',P,['K','vrk','g','g'])
    yol(pg,'sezon>sıralama>geri>geri',P,['K','sez','vrk','g','g'])
    yol(pg,'sıralama>geri',P,['S','g'])
    yol(pg,'sıralama>kariyerim>geri>geri',P,['S','kk','g','g'])
    yol(pg,'sıralama>oyuncu',P,['S','oy','g','g'])
    yol(pg,'sıralama>genel>oyuncu>geri>geri',P,['S','gen','oy','g','g'])
    yol(pg,'istatistik>geri',P,['I','g'])
    yol(pg,'ustalık>geri',P,['U','g'])
    print('hata',errs);b.close()
finally: SRV.kill()
