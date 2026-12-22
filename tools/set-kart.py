#!/usr/bin/env python3
"""Set Kartı sahnelerini üretir ve css/oyun.css içindeki kart bloğunu yeniler.

Kullanım: python3 -I tools/set-kart.py          (yalnızca denetler, fark varsa söyler)
          python3 -I tools/set-kart.py --yaz    (css/oyun.css içindeki bloğu yeniler)
Yerleşim ve giriş gösterisi kuralları bloğun altındadır, bu araç onlara dokunmaz.
"""
import os,sys
# Set Kartı sahneleri: 600x80, solda ad için koyu alan. b: sabit sahne, x/y: hareketli katmanlar (x,y: [svg, genişlik, animasyon])
import random,math,json,re
R=random.Random(7)
def f(v): return ('%.1f'%v).rstrip('0').rstrip('.')
def P(d,c,o=None,e=''): return f'<path d="{d}" fill="{c}"'+(f' opacity="{o}"' if o else '')+f'{e}/>'
def lg(i,st,v=1): return f'<linearGradient id="{i}" x2="{0 if v else 1}" y2="{1 if v else 0}">'+''.join(f'<stop offset="{a}" stop-color="{c[:7]}"'+(f' stop-opacity="{c[7:]}"' if len(c)>7 else '')+'/>' for a,c in st)+'</linearGradient>'
def rg(i,st): return f'<radialGradient id="{i}">'+''.join(f'<stop offset="{a}" stop-color="{c[:7]}"'+(f' stop-opacity="{c[7:]}"' if len(c)>7 else '')+'/>' for a,c in st)+'</radialGradient>'
def svg(d,b,w=600): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 80"><defs>{d}</defs>{b}</svg>'
def hills(y,a,n,w=600,seed=1,base=80,jag=False):
    r=random.Random(seed);p=[(i*w/n,y+r.uniform(-a,a)) for i in range(n+1)];p[-1]=(w,p[0][1])
    if jag: d='M0 %d'%base+''.join(f'L{f(x)} {f(z)}' for x,z in p)
    else:
        d=f'M0 {base}L0 {f(p[0][1])}'
        for i in range(n):
            x0,y0=p[i];x1,y1=p[i+1];m=(x0+x1)/2;d+=f'C{f(m)} {f(y0)} {f(m)} {f(y1)} {f(x1)} {f(y1)}'
    return d+f'L{w} {base}Z'
def wave(y,a,w,W=600,base=80):
    d=f'M0 {y}';x=0
    while x<W: d+=f'q{f(w/4)} {-a} {f(w/2)} 0t{f(w/2)} 0';x+=w
    return d+f'V{base}H0Z'
star=lambda x,y,s,c='#fff',o=1:f'<path d="M{f(x)} {f(y-s)}q{f(s*.12)} {f(s*.88)} {f(s)} {f(s)}q{f(-s*.88)} {f(s*.12)} {f(-s)} {f(s)}q{f(-s*.12)} {f(-s*.88)} {f(-s)} {f(-s)}q{f(s*.88)} {f(-s*.12)} {f(s)} {f(-s)}Z" fill="{c}" opacity="{f(o)}"/>'
K={}
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def kart(k,c1,c2,b,x,y):
    b=b.replace('</defs>',lg('sc',[(.02,c1+'1'),(.34,c1+'.74'),(.62,c1+'0')],0)+'</defs>').replace('</svg>','<rect width="600" height="80" fill="url(#sc)"/></svg>')
    K[k]=dict(c=[c1,c2],b=b,x=x,y=y)
H=lambda i,c,o:rg(i,[(0,f'{c}{o}'),(.55,f'{c}{o*.45:.2f}'),(1,c+'0')])
dots=lambda n,W,c,rs,seed,op=(.4,.95),y0=2,y1=78:''.join(f'<circle cx="{f(q.uniform(4,W-4))}" cy="{f(q.uniform(y0,y1))}" r="{q.choice(rs)}" fill="{q.choice(c)}" opacity="{f(q.uniform(*op))}"/>' for q in [random.Random(seed)] for _ in range(n))

# --- Altın Çağ: ışıklı saray ve hazine
def dome(x,w,h,y=62):
    return P(f'M{x-w} {y}V{y-h}H{x-w*.92:.1f}C{x-w*1.15:.1f} {y-h-w*.75:.1f} {x-w*.35:.1f} {y-h-w*1.05:.1f} {x} {y-h-w*1.55:.1f}C{x+w*.35:.1f} {y-h-w*1.05:.1f} {x+w*1.15:.1f} {y-h-w*.75:.1f} {x+w*.92:.1f} {y-h}H{x+w}V{y}Z','url(#d)')
def coin(x,y,r): return f'<ellipse cx="{f(x)}" cy="{f(y+r*.35)}" rx="{r}" ry="{f(r*.45)}" fill="#8f5600"/><ellipse cx="{f(x)}" cy="{f(y)}" rx="{r}" ry="{f(r*.45)}" fill="#ffce3a" stroke="#fff0a6" stroke-width=".7"/><ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*.58)}" ry="{f(r*.24)}" fill="#e09a12"/>'
rays=''.join(P(f'M430 60L{f(430+520*math.cos(a-.035))} {f(60-520*math.sin(a-.035))}L{f(430+520*math.cos(a+.035))} {f(60-520*math.sin(a+.035))}Z','url(#r)') for a in [i*math.pi/14 for i in range(0,15)])
q=random.Random(3);heap=''
L=[(q.gauss(470,62),q.random()) for _ in range(74)]
L=[(x,79-(1-min(1,abs(x-470)/150)**1.5)*18*u) for x,u in L if 320<x<620]
for x,y in sorted(L,key=lambda t:t[1]): heap+=f'<use href="#c" x="{f(x)}" y="{f(y)}"/>'
gem=lambda x,y,s,c,d:P(f'M{x-s} {y}L{x-s*.5} {y-s*.7}H{x+s*.5}L{x+s} {y}L{x} {y+s*1.1}Z',c)+P(f'M{x-s*.4} {y}H{x+s*.4}L{x} {y+s*1.1}Z',d)+P(f'M{x-s} {y}L{x-s*.5} {y-s*.7}L{x-s*.4} {y}Z','#ffffff','.55')
kart('altin','#3a1f00','#e8a51a',svg(lg('a',[(0,'#5a3000'),(.55,'#c27a10'),(1,'#ffd35a')],1)+'<g id="c">'+coin(0,0,6)+'</g>'+lg('d',[(0,'#b06a0c'),(.75,'#6f3c02'),(1,'#4a2600')])+H('g','#fff0b0',.95),
 '<rect width="600" height="80" fill="url(#a)"/><circle cx="430" cy="52" r="150" fill="url(#g)"/>'
 +''.join(dome(x,w,h) for x,w,h in((330,11,18),(530,11,18),(372,15,24),(488,15,24),(430,23,30)))+''.join(P(f'M{x} 62V18l2.500-10l2.500 10V62Z','url(#d)') for x in(302,350,508,556))
 +''.join(P(f'M{x-3} 62V50q3-6 6 0V62Z','#ffe58a','.85') for x in(330,372,418,430,442,488,530))+P('M0 66C120 60 240 63 300 62H600V80H0Z','#5a3000')+heap+gem(438,60,7,'#e5394d','#ff8a94')+gem(506,65,6,'#2fb6ff','#a8e6ff')+gem(402,69,5.5,'#33c26b','#a0f0c0')),
 [svg(rg('r',[(0,'#fff6c8.75'),(1,'#fff6c80')]).replace('<radialGradient id="r"','<radialGradient id="r" gradientUnits="userSpaceOnUse" cx="430" cy="60" r="300"'),rays),0,'nef 2.6s'],
 [svg('',''.join(star(q.uniform(270,590),q.uniform(6,74),q.choice([3,4.5,6.5]),'#fffbe0',q.uniform(.7,1)) for _ in range(20))),0,'par 1.7s'])

# --- Kutup Fırtınası: kuzey ışıkları ve karlı dağlar
def peak(x,y,w,c,s):
    return P(f'M{x-w} 80L{x} {y}L{x+w} 80Z',c)+P(f'M{x} {y}L{x+w} 80H{x+w*.25:.1f}L{x+w*.12:.1f} {y+(80-y)*.55:.1f}Z','#0b2a4a','.35')+P(f'M{x} {y}L{x-w*.34:.1f} {y+(80-y)*.34:.1f}l{w*.13:.1f} -3l{w*.1:.1f} 7l{w*.12:.1f} -6l{w*.13:.1f} 6l{w*.1:.1f} -7l{w*.1:.1f} 3.500Z',s)
pine=lambda x,y,s:P(f'M{x} {y-s*3}l{s} {s*1.1:.1f}h{-s*.4:.1f}l{s*.8:.1f} {s:.1f}h{-s*.5:.1f}l{s*.9:.1f} {s*.95:.1f}h{-s*3.6:.1f}l{s*.9:.1f} {-s*.95:.1f}h{-s*.5:.1f}l{s*.8:.1f} {-s:.1f}h{-s*.4:.1f}Z','#0a2238')
aur=lambda y,a,h,c,s:f'<path d="M200 {y}C270 {y-a} 320 {y+a} 390 {y-a*.4}S510 {y-a} 640 {y+a*.5}V{y-h}C520 {y-a-h} 450 {y-h+a} 380 {y-h-a*.3}S270 {y-a-h} 200 {y-h}Z" fill="url(#{c})" opacity="{s}"/>'
kart('kutup','#071a38','#1f6f9c',svg(lg('a',[(0,'#061633'),(.6,'#124a78'),(1,'#5fc3dc')]),'<rect width="600" height="80" fill="url(#a)"/>'+dots(46,600,['#ffffff'],[.5,.7,1],5,(.4,1),1,34)
 +peak(300,34,70,'#4d86b0','#e6f6ff')+peak(560,30,80,'#4d86b0','#e6f6ff')+peak(380,22,86,'#6ba4cb','#ffffff')+peak(478,14,96,'#7fb6da','#ffffff')+P(hills(68,4,6,600,4),'#cfe9f7')+P(hills(74,3,7,600,9),'#ffffff')
 +''.join(pine(x,y,s) for x,y,s in((268,76,6),(284,79,8),(302,77,5.5),(536,76,6),(552,79,8.5),(572,77,7),(588,79,6),(420,77,4.5),(432,78,5.5)))),
 [svg('<mask id="q"><rect width="600" height="80" fill="url(#qq)"/></mask>'+lg('qq',[(.36,'#0000001'),(.66,'#ffffff1')],0)+lg('m',[(0,'#7dffcf0'),(.55,'#6dffc4.85'),(1,'#4ad6ff0')])+lg('n',[(0,'#b28cff0'),(.6,'#9c8cff.7'),(1,'#5fe0ff0')]),'<g mask="url(#q)">'+aur(30,9,30,'m',.95)+aur(20,-8,26,'n',.8)+'</g>'),0,'nef 3.4s'],
 [svg('',dots(56,600,['#ffffff'],[.8,1.1,1.6,2.2],8,(.55,1))),600,'kar 9s'])

# --- Fırtına: bulut kütleleri, şimşek, yağmur
def cloud(x,y,s,c,o,sd):
    r=random.Random(sd);return '<g opacity="%s" fill="%s">'%(o,c)+''.join(f'<ellipse cx="{f(x+r.uniform(-s*2.2,s*2.2))}" cy="{f(y+r.uniform(-s*.25,s*.25))}" rx="{f(s*r.uniform(.7,1.25))}" ry="{f(s*r.uniform(.4,.62))}"/>' for _ in range(9))+'</g>'
def bolt(x,h,w,sd,fork=True):
    r=random.Random(sd);p=[(x,0)];y=0
    while y<h: y+=r.uniform(8,14);p.append((p[-1][0]+r.choice([-1,1])*r.uniform(4,13),y))
    n=len(p)-1;L=[(a-w*(1-i/n)/2,b) for i,(a,b) in enumerate(p)];Q=[(a+w*(1-i/n)/2,b) for i,(a,b) in enumerate(p)][::-1]
    d='M'+'L'.join(f'{f(a)} {f(b)}' for a,b in L+Q)+'Z';o=f'<path d="{d}" fill="none" stroke="#6fb4ff" stroke-width="{w*2.2}" stroke-linejoin="round" opacity=".35"/><path d="{d}" fill="#f4faff" stroke="#bfe0ff" stroke-width=".8"/>'
    if fork:
        a,b=p[n//2];e=f'M{f(a)} {f(b)}l{f(r.choice([-1,1])*14)} 9l{f(r.choice([-1,1])*5)} 9l{f(r.choice([-1,1])*10)} 8';o+=f'<path d="{e}" fill="none" stroke="#6fb4ff" stroke-width="4" opacity=".35"/><path d="{e}" fill="none" stroke="#eaf5ff" stroke-width="1.300"/>'
    return o
kart('firtina','#0a1530','#33589e',svg(lg('a',[(0,'#070f24'),(.5,'#1a3468'),(1,'#4c7cc0')])+H('h','#8fc0ff',.6),'<rect width="600" height="80" fill="url(#a)"/><ellipse cx="440" cy="64" rx="240" ry="46" fill="url(#h)"/>'
 +cloud(300,16,30,'#223d70',1,2)+cloud(430,12,34,'#2b4a84',1,3)+cloud(560,16,32,'#223d70',1,4)+cloud(360,3,34,'#122447',1,5)+cloud(500,2,36,'#0f1f40',1,6)+cloud(240,2,30,'#0d1a36',1,7)
 +P(hills(66,7,12,600,11,jag=True),'#0c1b3a')+P(hills(74,4,16,600,12,jag=True),'#060f24')),
 [svg(H('h','#cfe6ff',.8),'<ellipse cx="452" cy="12" rx="230" ry="62" fill="url(#h)"/>'+bolt(345,66,3.4,21)+bolt(452,74,4.6,35)+bolt(548,62,3.2,14)),0,'sim 3.6s'],
 [svg('',''.join(f'<path d="M{f(x)} {f(y)}l-1 14" stroke="#cfe5ff" stroke-width=".9" opacity="{f(o)}"/>' for q in [random.Random(9)] for x,y,o in [(q.uniform(0,600),q.uniform(-6,74),q.uniform(.3,.75)) for _ in range(90)])),600,'yag .7s'])

# --- Derin Sular: dalga tepeleri, yüzgeçler, güneş huzmesi
def crest(x,y,s,c1,c2):
    return P(f'M{x-s*3.4:.1f} {y+s*1.6:.1f}C{x-s*1.7:.1f} {y+s*1.2:.1f} {x-s*1.35:.1f} {y-s*.9:.1f} {x} {y-s:.1f}C{x+s*1.05:.1f} {y-s*1.05:.1f} {x+s*1.35:.1f} {y-s*.1:.1f} {x+s*.95:.1f} {y+s*.28:.1f}C{x+s*.92:.1f} {y-s*.3:.1f} {x+s*.4:.1f} {y-s*.5:.1f} {x+s*.02:.1f} {y-s*.2:.1f}C{x-s*.5:.1f} {y+s*.25:.1f} {x-s*.2:.1f} {y+s*1.2:.1f} {x+s*1.5:.1f} {y+s*1.6:.1f}Z',c1)+f'<path d="M{x-s*2.1:.1f} {y+s*1.1:.1f}C{x-s*1.2:.1f} {y+s*.4:.1f} {x-s*1.1:.1f} {y-s*.65:.1f} {x} {y-s*.8:.1f}C{x+s*.8:.1f} {y-s*.85:.1f} {x+s*1.1:.1f} {y-s*.25:.1f} {x+s*.95:.1f} {y+s*.2:.1f}" fill="none" stroke="{c2}" stroke-width="{s*.17:.1f}" stroke-linecap="round"/>'+''.join(f'<circle cx="{f(x+s*a)}" cy="{f(y+s*b)}" r="{f(s*c)}" fill="{c2}"/>' for a,b,c in((1.05,-.05,.13),(1.25,-.35,.09),(1.1,-.62,.1),(1.42,-.05,.07),(.7,.12,.09),(1.38,-.68,.06)))
fin=lambda x,y,s:P(f'M{x} {y}C{x+s*.3:.1f} {y-s*.8:.1f} {x+s*.9:.1f} {y-s*1.25:.1f} {x+s*1.5:.1f} {y-s*1.35:.1f}C{x+s*1.2:.1f} {y-s*.8:.1f} {x+s*1.3:.1f} {y-s*.3:.1f} {x+s*1.6:.1f} {y}Z','#0b2a42')+P(f'M{x+s*.25:.1f} {y}C{x+s*.5:.1f} {y-s*.6:.1f} {x+s*.95:.1f} {y-s*1.05:.1f} {x+s*1.4:.1f} {y-s*1.25:.1f}C{x+s*.95:.1f} {y-s*.85:.1f} {x+s*.7:.1f} {y-s*.4:.1f} {x+s*.65:.1f} {y}Z','#3f6d8e')
kart('deniz','#03202f','#1596bd',svg(lg('a',[(0,'#0a5d86'),(.5,'#24a7c9'),(1,'#a8ecea')])+H('h','#fffbe0',.85)+lg('w',[(0,'#1fa3cb'),(1,'#075079')])+lg('v',[(0,'#0f7daa'),(1,'#053a5c')]),'<rect width="600" height="80" fill="url(#a)"/><circle cx="500" cy="34" r="74" fill="url(#h)"/><circle cx="500" cy="34" r="17" fill="#fffbe0" opacity=".95"/>'
 +P(wave(46,5,86),'#1b8fb8','.8')+crest(380,36,19,'url(#w)','#eafcff')+crest(566,44,15,'url(#w)','#eafcff')+P(wave(54,5,120),'url(#v)')+fin(438,57,13)+fin(478,59,8)),
 [svg(lg('w',[(0,'#1487b4'),(1,'#04395a')]),P(wave(60,5,150),'url(#w)','.96')+f'<path d="{wave(60,5,150).split("V")[0]}" fill="none" stroke="#c4f4ff" stroke-width="1.600" opacity=".8"/>'),600,'dal 7s'],
 [svg(lg('w',[(0,'#0a5f8c'),(1,'#022336')]),P(wave(69,4,100),'url(#w)')+f'<path d="{wave(69,4,100).split("V")[0]}" fill="none" stroke="#e6fbff" stroke-width="1.300" opacity=".75"/>'+dots(16,600,['#dffaff'],[.8,1.2,1.7],4,(.5,.9),60,70)),600,'dal 4.4s'])

# --- Gece Avcısı: dolunay, orman, panter
def leaf(x,y,l,a,c): return f'<path d="M0 0C{f(l*.3)} {f(-l*.2)} {f(l*.75)} {f(-l*.16)} {l} 0C{f(l*.75)} {f(l*.16)} {f(l*.3)} {f(l*.2)} 0 0Z" fill="{c}" transform="translate({x} {y}) rotate({a})"/>'
def fern(x,y,l,sp,c,n=7): return ''.join(leaf(x,y,l*(1-.35*abs(i/(n-1)*2-1)),-90-sp+2*sp*i/(n-1),c) for i in range(n))
pan='M0 40C-2 30 6 22 18 20C30 15 48 17 60 20C64 14 70 10 76 11L77 4L83 9C87 8 90 9 93 11L99 7L98 15C102 19 103 24 101 27C97 31 91 31 86 30C82 34 80 38 80 43L82 58H74L71 45C62 46 50 46 41 43L34 50L38 59H29L23 47L18 58H9L14 44C8 44 2 46 -6 54C-14 62 -26 62 -32 54C-34 50 -30 48 -28 51C-24 56 -16 55 -11 49C-7 44 -3 42 0 40Z'
kart('gece','#0b0a1f','#4a3a8c',svg(lg('a',[(0,'#0a0b26'),(.6,'#2a2566'),(1,'#6a4fb0')])+rg('g',[(0,'#d9ccff.75'),(1,'#d9ccff0')]),'<rect width="600" height="80" fill="url(#a)"/>'+dots(40,600,['#ffffff','#cfc4ff'],[.5,.8,1.1],15,(.4,1),1,50)
 +'<circle cx="446" cy="36" r="78" fill="url(#g)"/><circle cx="446" cy="36" r="31" fill="#f3edff"/><g fill="#cfc2ee"><circle cx="435" cy="27" r="6"/><circle cx="458" cy="24" r="4"/><circle cx="460" cy="44" r="7"/><circle cx="440" cy="48" r="3.500"/><circle cx="428" cy="41" r="2.500"/></g>'
 +P(hills(62,6,9,600,21),'#1a1746')+fern(330,80,40,62,'#141138')+fern(560,82,46,60,'#141138')+f'<g transform="translate(395 12) scale(1.04)">{P(pan,"#07061a")}</g>'+P(hills(74,2.5,8,600,23),'#07061a')+fern(300,84,32,55,'#07061a')+fern(350,86,24,55,'#07061a')+fern(536,86,30,55,'#07061a')+fern(590,84,38,55,'#07061a')),
 [svg('','<g transform="translate(395 12) scale(1.04)"><path d="M88 18l6 1.500l-5 2.200Z" fill="#7dffb0"/><circle cx="91" cy="20" r="7" fill="#5dffa0" opacity=".3"/></g>'+''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.600" fill="#b8ff7a" opacity=".22"/><circle cx="{f(x)}" cy="{f(y)}" r="1.500" fill="#eaffb0"/>' for q in [random.Random(6)] for x,y in [(q.uniform(300,595),q.uniform(34,70)) for _ in range(14)])),0,'par 2.8s'],
 [svg(H('f','#b7aaf0',.62),''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="15" fill="url(#f)"/>' for x,y,r in((90,66,90),(280,70,110),(430,64,80),(540,71,60)))),600,'dal 16s'])

# --- Çöl: güneş, piramitler, kervan
def pyr(x,y,w,a,b,c):
    s=P(f'M{x-w} 80L{x} {y}L{x+w} 80Z',a)+P(f'M{x} {y}L{x+w} 80H{x+w*.22:.1f}Z',b);h=80-y
    return s+''.join(f'<path d="M{f(x-w*t)} {f(y+h*t)}H{f(x+w*.22*t)}" stroke="{c}" stroke-width=".7" opacity=".5"/>' for t in(.2,.34,.48,.62,.76))
cam='M0 20C1 15 3 12 6 11C7 6 10 6 12 10C14 5 18 5 19 10C22 11 24 10 25 7C26 3 27 1 30 1C33 1 34 2.500 36 3V5.500L31 6C31 11 29 15 24 17L24.500 27H22.800L21.500 18.500L20 27H18.200L17.500 18.500H9L8 27H6.200L5.800 18.500L3.500 27H1.700L2.800 18Z'
def camel(x,y,s): return f'<g transform="translate({x} {y}) scale({s})">{P(cam,"#3a1604")}<path d="M10 8l5.500-1l1.500 5l-7 1Z" fill="#c43b2a"/><path d="M11 7.500C11 3 13 .5 14.500 .5S17 3 16 8Z" fill="#3a1604"/><circle cx="14.300" cy="0" r="1.700" fill="#e9d2a6"/></g>'
kart('col','#3a1204','#e98f2c',svg(lg('a',[(0,'#7a2410'),(.45,'#e2701f'),(1,'#ffcf6e')])+rg('g',[(0,'#fff3c0.8'),(1,'#fff3c00')]),'<rect width="600" height="80" fill="url(#a)"/><circle cx="498" cy="36" r="80" fill="url(#g)"/><circle cx="498" cy="36" r="21" fill="#fff6d0"/>'
 +''.join(f'<path d="M{x} {y}h{w}" stroke="#ffe2a0" stroke-width="{h}" stroke-linecap="round" opacity=".35"/>' for x,y,w,h in((280,16,70,3),(330,22,50,2.2),(540,20,46,2.6),(420,12,40,2)))
 +pyr(318,40,46,'#d98a35','#9a4d16','#7a3a0e')+pyr(390,18,74,'#eba046','#a85618','#7a3a0e')+pyr(452,46,40,'#d98a35','#9a4d16','#7a3a0e')+P(hills(62,4,5,600,31),'#c86f22')+P(hills(66,4,4,600,33),'#a8531a')+camel(470,39,.95)+camel(512,41,.95)+camel(554,40,.95)+P('M440 67C500 63 560 66 600 64V80H440Z','#a8531a')+P(hills(74,3,4,600,35),'#6e2f0d')),
 [svg(rg('g',[(0,'#fff8d8.8'),(.5,'#ffe9a0.3'),(1,'#ffe9a00')]),'<circle cx="498" cy="36" r="62" fill="url(#g)"/>'),0,'nef 2.8s'],
 [svg(lg('s',[(0,'#ffe3a80'),(.6,'#ffe3a8.6'),(1,'#ffe3a80')],0),''.join(f'<path d="M{f(x)} {f(y)}q{f(l/2)} -5 {f(l)} 0" fill="none" stroke="#ffe7b4" stroke-width="{h}" stroke-linecap="round" opacity="{f(o)}"/>' for q in [random.Random(12)] for x,y,l,h,o in [(q.uniform(0,520),q.uniform(44,78),q.uniform(26,76),q.choice([.8,1.2,1.7]),q.uniform(.25,.6)) for _ in range(26)])+dots(40,600,['#fff0c8'],[.6,.9,1.2],2,(.5,.9),40,78)),600,'dal 5s'])

# --- Demir Arena: kolezyum, meşaleler, kıvılcım
def arch(x,y,w,h,c): return P(f'M{f(x)} {f(y+h)}V{f(y+w/2)}a{f(w/2)} {f(w/2)} 0 0 1 {f(w)} 0V{f(y+h)}Z',c)
def tier(y,h,n,x0,x1,c,o,w):
    s=P(f'M{x0} {y}H{x1}V{y+h}H{x0}Z',c)+P(f'M{x0-3} {y-2}H{x1+3}V{y+1}H{x0-3}Z','#7d8794');d=(x1-x0)/n
    return s+''.join(arch(x0+d*i+(d-w)/2,y+4,w,h-4,o) for i in range(n))
torch=lambda x,y:P(f'M{x-2} {y}h4l-1 16h-2Z','#2a1c12')+P(f'M{x-4} {y-2}h8l-1.500 4h-5Z','#8a929c')
flame=lambda x,y,s:P(f'M{x} {y}C{x-s} {y} {x-s*1.1:.1f} {y-s:.1f} {x-s*.4:.1f} {y-s*1.7:.1f}C{x-s*.3:.1f} {y-s*1.2:.1f} {x} {y-s*1.2:.1f} {x} {y-s*2.6:.1f}C{x+s*.9:.1f} {y-s*1.8:.1f} {x+s*1.2:.1f} {y} {x} {y}Z','#ff8a1f')+P(f'M{x} {y}C{x-s*.5:.1f} {y} {x-s*.5:.1f} {y-s*.7:.1f} {x} {y-s*1.5:.1f}C{x+s*.5:.1f} {y-s*.8:.1f} {x+s*.6:.1f} {y} {x} {y}Z','#ffe27a')
sw=lambda x,y,a,s:f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M-3-46L0-54L3-46V0H-3Z" fill="#dfe7ef"/><path d="M0-54L3-46V0H0Z" fill="#93a1b0"/><path d="M-11 0H11V4H-11Z" fill="#c79a3a"/><path d="M-2.200 4h4.400v11h-4.400Z" fill="#4a2f1c"/><circle cy="17.500" r="3.300" fill="#c79a3a"/></g>'
kart('demir','#14181f','#7b4a2a',svg(lg('a',[(0,'#1a1f2a'),(.55,'#4b3a3c'),(1,'#c06a2c')])+H('h','#ffa24a',.75)+lg('m',[(0,'#e8eef4'),(.5,'#93a0ae'),(1,'#4a5561')]),'<rect width="600" height="80" fill="url(#a)"/><ellipse cx="440" cy="66" rx="250" ry="74" fill="url(#h)"/>'
 +tier(18,18,13,330,552,'#4a4a55','#17161d',10)+tier(35,20,12,318,564,'#5b5963','#1c1a22',12)+tier(54,26,10,306,576,'#6c6a74','#221e26',16)
 +P(hills(75,1.5,6,600,41),'#2a1c14')+f'<g>{sw(441,55,40,.94)}{sw(441,55,-40,.94)}</g><circle cx="441" cy="43" r="17" fill="url(#m)" stroke="#39424d" stroke-width="1.400"/><circle cx="441" cy="43" r="12" fill="#8c1f1f" stroke="#e8eef4" stroke-width="1"/><circle cx="441" cy="43" r="4.500" fill="url(#m)"/>'+''.join(f'<circle cx="{f(441+14.5*math.cos(i*math.pi/4))}" cy="{f(43+14.5*math.sin(i*math.pi/4))}" r="1.200" fill="#39424d"/>' for i in range(8))
 +torch(322,46)+torch(372,46)+torch(510,46)+torch(560,46)),
 [svg(rg('g',[(0,'#ffb04a.7'),(1,'#ffb04a0')]),''.join(f'<circle cx="{x}" cy="38" r="26" fill="url(#g)"/>'+flame(x,45,5.5) for x in(322,372,510,560))),0,'ate .9s'],
 [svg('',''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c}" opacity="{f(o)}"/>' for q in [random.Random(17)] for x,y,r,c,o in [(q.uniform(260,598),q.uniform(0,80),q.choice([.8,1.1,1.6]),q.choice(['#ffd27a','#ff9a3c','#fff0c0']),q.uniform(.5,1)) for _ in range(44)])),-80,'kor 3.2s'])

# --- Ejder Ateşi: yanardağ, lav, ejderha
drg='M0 0C6-4 12-5 17-3C20-13 28-25 42-31C41-26 42-22 45-19C48-23 53-26 58-26C56-21 56-17 58-13C62-16 67-17 71-16C66-12 61-6 55-3C62-1 70 2 78 9C83 13 90 14 96 11C93 17 85 20 77 17C70 14 63 10 53 9C46 14 36 14 28 9C22 9 15 9 10 6L5 8L6 4L-2 5L2 2Z'
kart('ejder','#1c0508','#d2451a',svg(lg('a',[(0,'#22060f'),(.5,'#8a1c18'),(1,'#ff7a26')])+lg('l',[(0,'#fff0a0'),(.4,'#ff9a1f'),(1,'#d8300f')])+lg('k',[(0,'#4a1518'),(1,'#16060a')])+H('h','#ffc45a',.9),'<rect width="600" height="80" fill="url(#a)"/><ellipse cx="468" cy="20" rx="170" ry="66" fill="url(#h)"/>'
 +P('M250 80L292 50L312 58L340 36L372 62L400 80Z','#3a0f15')+P('M352 80L440 24L452 28L468 25L484 29L496 24L596 80Z','url(#k)')+P('M440 24L452 28L468 25L484 29L496 24L488 21C476 18 460 18 448 21Z','url(#l)')
 +P('M462 26C466 36 456 42 460 52C464 62 446 68 440 80H470C468 70 482 62 478 52C475 44 482 36 476 27Z','url(#l)')+P('M490 27C498 38 506 44 512 56C516 64 526 70 536 80H524C516 72 508 66 504 58C500 46 492 40 486 28Z','url(#l)','.9')
 +f'<g transform="translate(330 38) scale(.98)">{P(drg,"#10040a")}</g>'+f'<g transform="translate(556 30) scale(.42)">{P(drg,"#2a0a10")}</g>'+P(hills(72,5,14,600,51,jag=True),'#0d0306')),
 [svg(rg('g',[(0,'#ffe08a.85'),(.5,'#ff8a2a.4'),(1,'#ff5a1a0')]),'<ellipse cx="468" cy="20" rx="92" ry="40" fill="url(#g)"/><ellipse cx="322" cy="40" rx="30" ry="11" fill="url(#g)"/>'+P('M330 40C318 34 306 38 296 33C300 39 292 41 286 41C294 44 300 44 304 48C312 44 322 46 330 41Z','#ffb02e')+P('M330 40.500C322 38 314 40 306 38.500C311 42 316 43 330 41Z','#fff3b0')),0,'ate 1.3s'],
 [svg('',''.join(f'<path d="M{f(x)} {f(y)}l{f(r)} {f(r*1.5)}l{f(-r)} {f(r*1.5)}l{f(-r)} {f(-r*1.5)}Z" fill="{c}" opacity="{f(o)}"/>' for q in [random.Random(27)] for x,y,r,c,o in [(q.uniform(250,596),q.uniform(0,78),q.choice([.8,1.1,1.6]),q.choice(['#ffd27a','#ff7a2c','#fff0c0']),q.uniform(.5,1)) for _ in range(50)])),-80,'kor 3.6s'])

# --- Büyük Fetih: surlar, sancaklar, gün batımı
def wall(x,y,w,c,m=7,g=4.4):
    d=f'M{x} 80V{y}';i=0
    while i<w: d+=f'h{m}v3.500h{g}v-3.500';i+=m+g
    return P(d+f'h{m}V80Z',c)
def tower(x,y,w,c,c2):
    d=f'M{x} 80V{y+4}L{x-2.5} {y+2}V{y-4}'
    n=4;u=(w+5)/(2*n-1)
    for i in range(n): d+=f'h{f(u)}'+(f'v3.200h{f(u)}v-3.200' if i<n-1 else '')
    return P(d+f'V{y+2}L{x+w} {y+4}V80Z',c)+P(f'M{x+w*.62:.1f} {y+4}H{x+w}V80H{x+w*.62:.1f}Z',c2,'.55')+P(f'M{x+w*.36:.1f} {y+18}v-6q{w*.12:.1f}-4 {w*.24:.1f} 0v6Z','#ffce6a','.9')
def flag(x,y,h,w,c,k=0):
    t=k/8*2*math.pi;o=lambda u,b:f'{x+w*u:.1f} {y-h+b+math.sin(t-u*5)*w*.11*u*1.6:.1f}';b=w*.56
    return f'<path d="M{x} {y}v{-h-2}" stroke="#2a0d12" stroke-width="1.6"/><circle cx="{x}" cy="{y-h-2.5}" r="1.500" fill="#ffd35a"/>'+P(f'M{o(0,0)}C{o(.33,-w*.02)} {o(.66,w*.02)} {o(1,0)}L{o(.86,b/2)}L{o(1,b)}C{o(.66,b+w*.02)} {o(.33,b-w*.02)} {o(0,b)}Z',c)+f'<path d="M{o(.3,1)}Q{o(.42,b/2)} {o(.32,b-1)}" fill="none" stroke="#000" stroke-width="1.500" opacity=".16"/>'
kart('fetih','#2a0a14','#c73a34',svg(lg('a',[(0,'#3a0f26'),(.5,'#a82a2e'),(1,'#ffad4a')])+rg('g',[(0,'#ffe9a0.9'),(1,'#ffb84a0')]),'<rect width="600" height="80" fill="url(#a)"/><circle cx="432" cy="50" r="86" fill="url(#g)"/><circle cx="432" cy="48" r="22" fill="#ffe9a8"/>'
 +P('M284 80V58Q300 42 316 58V80Z','#7a2230')+P('M536 80V58Q552 40 568 58V64H600V80Z','#7a2230')+wall(0,62,600,'#8a2c34')+tower(262,46,18,'#8a2c34','#4a121e')+tower(318,42,22,'#8a2c34','#4a121e')+tower(530,42,22,'#8a2c34','#4a121e')+wall(0,70,600,'#4e1420')+tower(362,34,28,'#5c1a26','#2e0a14')+tower(476,34,28,'#5c1a26','#2e0a14')+P('M404 80V54H462V80Z','#5c1a26')+wall(402,50,52,'#5c1a26',6,4.5)+P('M420 80V68a13 13 0 0 1 26 0V80Z','#220710')+''.join(f'<path d="M{x} 57V80" stroke="#7a3a2a" stroke-width="1.300"/>' for x in(425,429,433,437,441))
 +P(hills(77,1.6,7,600,61),'#1e060d')),
 [svg('',''.join(f'<g transform="translate(0 {k*80})">'+flag(376,30,20,26,'#e8232f',k)+flag(490,30,20,26,'#e8232f',k+3)+flag(329,38,15,17,'#ffc93a',k+5)+flag(541,38,15,17,'#ffc93a',k+1)+'</g>' for k in range(8))).replace('0 0 600 80"','0 0 600 640"'),8,'bay 1.1s'],
 [svg('',''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{c}" opacity="{f(o)}"/>' for q in [random.Random(37)] for x,y,r,c,o in [(q.uniform(250,598),q.uniform(0,80),q.choice([.7,1,1.5]),q.choice(['#ffe9a8','#ffb84a','#ffffff']),q.uniform(.4,.95)) for _ in range(40)])),-80,'kor 4.6s'])

# --- Sezon 1: güneşin önünden süzülen Anka (yandan, uzun kuyruklu)
def tuy(x,y,a,l,w,k,c,e=''):
    # kıvrık tüy: kökten uca incelir, k kıvrım
    a=math.radians(a);ux,uy=math.cos(a),math.sin(a);nx,ny=-uy,ux
    p=lambda t,n:(x+ux*l*t+nx*n,y+uy*l*t+ny*n);b=lambda t:k*l*t*t
    q=[p(0,-w*.25),p(.35,b(.35)-w*.62),p(.75,b(.75)-w*.55),p(1,b(1)),p(.72,b(.72)+w*.5),p(.3,b(.3)+w*.5),p(0,w*.25)]
    F=lambda t:f'{f(t[0])} {f(t[1])}'
    return f'<path d="M{F(q[0])}C{F(q[1])} {F(q[2])} {F(q[3])}C{F(q[4])} {F(q[5])} {F(q[6])}Z" fill="{c}"{e}/>'
def bez(p,t):
    a,b,c,d=p;u=1-t;return tuple(u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in(0,1))
def kanat(p,a0,a1,l0,l1,k,kat,n=15):
    # p: kanat kolu eğrisi; tüyler omuzdan uca açılan yelpaze. kat: [(boy çarpanı, en, renkler)]
    s=''
    for m,w,cs,st in kat:
        for i in range(n):
            t=i/(n-1);x,y=bez(p,.08+t*.92);a=a0+(a1-a0)*t**1.15;l=(l0+(l1-l0)*math.sin(t*math.pi*.62))*m
            s+=tuy(x,y,a,l,w,k,cs[min(len(cs)-1,int(t*len(cs)))],st)
    return s
def kol(p,w,c,c2):
    # kanat kolu: omuzda kalın, uca doğru incelen düzgün şerit + ışık alan üst kenar
    n=16;U=[bez(p,i/n) for i in range(n+1)];A=[];B=[];M=[]
    for i,(x,y) in enumerate(U):
        x2,y2=U[min(n,i+1)];x1,y1=U[max(0,i-1)];h=math.hypot(x2-x1,y2-y1);nx,ny=(y2-y1)/h,-(x2-x1)/h
        if ny>0: nx,ny=-nx,-ny
        r=w*(1-i/n)**.7;A.append((x+nx*r*.55,y+ny*r*.55));B.append((x-nx*r*.75,y-ny*r*.75));M.append((x+nx*r*.05,y+ny*r*.05))
    Q=lambda L:'M'+'L'.join(f'{f(a)} {f(b)}' for a,b in L)+'Z'
    return f'<path d="{Q(A+B[::-1])}" fill="{c}"/><path d="{Q(A+M[::-1])}" fill="{c2}"/>'
kn=' stroke="#2e0612" stroke-width=".3"'
uz=[(5,-4),(14,-14),(25,-22),(40,-28)];yk=[(0,-4),(-10,-17),(-25,-25),(-47,-29)]
arka=kanat(uz,104,-24,13,30,-.13,[(1,4.4,['#4f0c20','#5e1022','#701625'],kn),(.6,3.8,['#7d1a28','#93222a'],kn),(.32,3,['#c25a2a'],kn)],13)+kol(uz,4,'#a8381f','#e08a3a')
on_=kanat(yk,78,205,16,38,.15,[(1,4.8,['#7a1022','#8f1626','#a61d28','#bd2a28'],kn),(.66,4.2,['#b8302a','#d1482a','#e2622a'],kn),(.38,3.4,['#e98a32','#f6b04a'],kn)],17)+kol(yk,6.5,'#ffc04a','#ffeab0')
def kuyruk(d,w,c,u=0,v=1):
    # kuyruk teli: kökte ince, uca doğru açılıp sivrilen alev tüyü
    n=26;U=[bez(d,u+(v-u)*i/n) for i in range(n+1)];A=[];B=[]
    for i,(x,y) in enumerate(U):
        x2,y2=U[min(n,i+1)];x1,y1=U[max(0,i-1)];h=math.hypot(x2-x1,y2-y1) or 1;t=i/n;r=w*(.3+.9*t**1.6)*min(1,(1-t)*3.2)**.8
        A.append((x-(y2-y1)/h*r,y+(x2-x1)/h*r));B.append((x+(y2-y1)/h*r,y-(x2-x1)/h*r))
    return '<path d="M'+'L'.join(f'{f(a)} {f(b)}' for a,b in A+B[::-1])+f'Z" fill="{c}"/>'
kyr=[([(-4,5),(-36,2),(-62,-13),(-116,1)],2.6,'#7a1022'),([(-4,6),(-34,13),(-66,0),(-110,14)],3,'#a61d28'),([(-4,7),(-30,22),(-60,12),(-97,25)],2.9,'#c9372a'),([(-3,8),(-22,28),(-46,24),(-76,33)],2.5,'#e2622a')]
telek=lambda d,w,c:kuyruk(d,w,c)+kuyruk(d,w*.42,'#ffb545',.06,.95)+kuyruk(d,w*.17,'#fff0b0',.5,.92)
# baş: Anka avatarındaki armanın aynısı (cevrimici.js AVS[15]), zeminsiz
AV=open(os.path.join(KOK,'js','cevrimici.js'),encoding='utf-8').read().split("const AVS=[")[1].split('\n')[16].strip().rstrip(',').strip("'")
bas='<g transform="translate(4.500 -33) scale(.37)">'+AV[AV.index('<path'):]+'</g>'
govde='<path d="M-9 9C-10 2-4-3 3-5C8-7 10-9 11.500-12L23.500-11C22-4 19 2 12.500 6C5 10.500-3 12-9 9Z" fill="url(#t)" stroke="#2e0612" stroke-width=".3"/><path d="M22.500-9C21-3 18 2 12 5.200C6 8.200 0 9.300-5 9C3 7 9 4 12.500-1C15-4.500 16-8 17-10Z" fill="#ffb545" opacity=".75"/>'
govde_=''.join(telek(*t) for t in kyr)+govde+bas+''.join(tuy(x,y,a,l,2.7,.08,c,kn) for x,y,a,l,c in((21.5,-11.500,112,8.500,'#d8401c'),(18.600,-12,118,9.500,'#e98a32'),(15.500,-12.500,124,9.500,'#d1482a')))+''.join(tuy(x,y,a,l,2.6,.1,c,kn) for x,y,a,l,c in((13,-9,132,8,'#d8401c'),(15,-5,140,8,'#e2622a'),(9,-6,146,9,'#c9372a'),(11,-1,152,9,'#e2622a'),(4,-2,160,10,'#d1482a'),(5,3,168,9,'#c9372a')))
isik=''.join(P(f'M452 40L{f(452+420*math.cos(a-.018))} {f(40+420*math.sin(a-.018))}L{f(452+420*math.cos(a+.018))} {f(40+420*math.sin(a+.018))}Z','#ffdf9a','.10') for a in [i*math.pi/13+.1 for i in range(26)])
bulut=lambda y,a,n,sd,c,o:P(hills(y,a,n,600,sd),c,o)
# katmanlar ayrı durur (arkadan öne): giriş gösterisinde gövde yükselir, kanatlar omuzdan (468,42) çırpar
yer=lambda x,d='':svg(d,f'<g transform="translate(468 46) scale(.92)">{x}</g>')
kart('anka','#1f0a1c','#e0561f',svg(lg('a',[(0,'#260b2e'),(.5,'#7d1a34'),(1,'#d9562a')])+rg('g',[(0,'#ffe9a8.9'),(.42,'#ffab48.45'),(1,'#ff7a1a0')])+lg('s',[(0,'#fff6d2'),(1,'#ffc15a')]),
 '<rect width="600" height="80" fill="url(#a)"/>'+isik+'<circle cx="462" cy="36" r="104" fill="url(#g)"/><circle cx="462" cy="36" r="31" fill="url(#s)"/>'
 +bulut(66,5,8,71,'#8f2436','.7')),
 [svg(rg('g',[(0,'#ffe9a80'),(.36,'#ffe9a8.1'),(.5,'#ffd060.3'),(1,'#ff9a2a0')]),'<circle cx="462" cy="36" r="84" fill="url(#g)"/>'),0,'nef 2.2s'],
 [svg('',''.join(f'<path d="M{f(x)} {f(y)}q{f(r*2)} {f(r)} 0 {f(r*4)}q{f(-r*2)} {f(-r*1.5)} 0 {f(-r*4)}Z" fill="{c}" opacity="{f(o)}"/>' for q in [random.Random(47)] for x,y,r,c,o in [(q.uniform(250,596),q.uniform(0,74),q.choice([.6,.8,1.2]),q.choice(['#ffe9a8','#ff9a3a','#fff6d0']),q.uniform(.5,1)) for _ in range(36)])),-80,'kor 3.4s'])
K['anka']['kat']=[K['anka']['b'].replace('<rect width="600" height="80" fill="url(#sc)"/></svg>','</svg>'),yer(arka),yer(govde_,lg('t',[(0,'#f09038'),(.4,'#c9372a'),(1,'#6b0f22')])),yer(on_),
 svg(lg('sc',[(.02,'#1f0a1c1'),(.34,'#1f0a1c.74'),(.62,'#1f0a1c0')],0),bulut(73,3,7,75,'#4a1024','.92')+bulut(77,1.600,9,73,'#1f0812','1')+'<rect width="600" height="80" fill="url(#sc)"/>')]


def uri(s):
    s=re.sub(r'\s*/>','/>',s).replace('"',"'").replace('%','%25').replace('#','%23').replace('<','%3C').replace('>','%3E')
    assert '"' not in s;return 'url("data:image/svg+xml,'+s+'")'
C='''/* set kartları (v5.81): sabit manzara + iki hareketli katman, üretici: tools/set-kart.py */
.kt{position:absolute;inset:0;z-index:0;border-radius:inherit;overflow:hidden;pointer-events:none;background:no-repeat var(--px,100%) 0/auto 100%}.hk{position:relative}.hk>*{position:relative}.hk>.kt{position:absolute}
.kt::before,.kt::after{content:"";position:absolute;inset:0;background:no-repeat var(--px,100%) 0/auto 100%}
.kt.dr::after,.kt.d2::before{right:auto;width:auto;aspect-ratio:30/1;background-repeat:repeat-x;background-position:0 0}.kt.up::after{bottom:-100%;background-repeat:repeat-y;background-size:auto 50%}.kt.dn::after{top:-100%;background-repeat:repeat;background-size:auto 50%}.kt.fl::before{bottom:auto;height:800%}
.kt.on.a-nef::before{animation:ktN var(--t1) ease-in-out infinite alternate}.kt.on.a-ate::before{animation:ktA var(--t1) linear infinite}.kt.on.a-sim::before{animation:ktS var(--t1) linear infinite}.kt.on.a-par::before,.kt.on.pr::after{animation:ktN var(--t1) ease-in-out infinite alternate}.kt.on.pr::after{animation-duration:var(--t2)}.kt.on.d2::before{animation:ktX var(--t1) linear infinite}.kt.on.fl::before{animation:ktB var(--t1) steps(8) infinite}
.kt.on.dr::after{animation:ktX var(--t2) linear infinite}.kt.on.up::after{animation:ktU var(--t2) linear infinite}.kt.on.dn::after{animation:ktD var(--t2) linear infinite}
.kt.a-sim:not(.on)::before{opacity:.75}
@keyframes ktN{from{opacity:.4}to{opacity:1}}@keyframes ktA{0%,100%{opacity:.78}18%{opacity:1}31%{opacity:.7}52%{opacity:.96}70%{opacity:.74}86%{opacity:1}}@keyframes ktS{0%,7%,13%,46%,52%,100%{opacity:0}8%,10%{opacity:1}11%{opacity:.35}12%{opacity:.95}18%{opacity:.2}47%{opacity:.9}49%{opacity:.4}50%{opacity:.8}}@keyframes ktX{to{transform:translateX(-25%)}}@keyframes ktU{to{transform:translateY(-50%)}}@keyframes ktD{to{transform:translateY(50%)}}@keyframes ktB{to{transform:translateY(-100%)}}
body.low .kt::before,body.low .kt::after,body.lite2 .kt::before,body.lite2 .kt::after{animation:none!important}body.low .kt.a-sim::before,body.lite2 .kt.a-sim::before{opacity:.75}@media (prefers-reduced-motion:reduce){.kt::before,.kt::after{animation:none!important}}
'''
CLS={}
def zemin(v):
    if 'kat' not in v: return f'background-image:{uri(v["b"])}'
    L=v['kat'];return ''.join(f'--a{i+1}:{uri(x)};' for i,x in enumerate(L))+'background-image:'+','.join(f'var(--a{i})' for i in range(len(L),0,-1))
for k,v in K.items():
    x,y=v['x'],v['y'];a,t1=x[2].split();b,t2=y[2].split()
    cl={'dal':'d2','bay':'fl'}.get(a,'a-'+a)+' '+{'kar':'dn','yag':'dn','dal':'dr','kor':'up','par':'pr'}[b];CLS[k]=cl
    C+=f'.kt-{k}{{--t1:{t1};--t2:{t2};background-color:{v["c"][0]};{zemin(v)}}}.kt-{k}::before{{background-image:{uri(x[0])}}}.kt-{k}::after{{background-image:{uri(y[0])}}}\n'

P=os.path.join(KOK,'css','oyun.css')
s=open(P,encoding='utf-8').read();i=s.index('/* set kartları (v5.81)');j=s.index('.kt-anka::after{',i);j=s.index('\n',j)+1
if s[i:j]==C: print('aynı')
elif '--yaz' in sys.argv: open(P,'w',encoding='utf-8').write(s[:i]+C+s[j:]);print('yenilendi')
else: print('fark var');sys.exit(1)
