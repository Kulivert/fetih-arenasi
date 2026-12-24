# rövanş başladıktan sonra konukların evresi ne zaman güncelleniyor: python3 -I evre.py KÖK 3|4
import sys,os,re
K,TUR=sys.argv[1],sys.argv[2];p=K+'/tests/rovans-testi.py';s=open(p,encoding='utf-8').read()
i=s.index('    bas(\'Ali\');bekle(500);print(\'başlıyor:\'');j=s.index("    ok(all(not v['end'] for v in x.values())")
s=s[:i]+'''    bas('Ali')
    Z=[]
    import time
    t0=time.time()
    while time.time()-t0<14:
        z=[(d(n)['ph'],d(n)['end'],P[n].evaluate("()=>[round,document.querySelectorAll('.gkk,.gcs,.mgc,#gcs').length,(document.querySelector('#msg')||{}).innerText||'']")) for n in P];k=[[a[0],a[1],a[2][0]] for a in z]
        if not Z or Z[-1][1]!=k:Z.append((round(time.time()-t0,1),k))
        bekle(150)
    print(sys.argv[1].split('/')[-1],TUR,'evreler (sn, [evre, sonuç ekranı, tur])',Z);os._exit(0)
'''+s[j:]
sys.argv=[p,TUR];exec(compile(s,p,'exec'),{'__file__':p,'__name__':'__main__'})
