# dünya simgeleri: python3 -I yap.py KÖK
import sys
K=sys.argv[1]+'/js/'
def ed(f,a,b):
    s=open(K+f,encoding='utf-8').read();assert s.count(a)==1,(f,s.count(a));open(K+f,'w',encoding='utf-8').write(s.replace(a,b))
ed('oyun.js','''<circle cx="20" cy="20" r="14.500" fill="#2f7fd6"/><path d="M5.500 20h29M20 5.500C9.500 13.500 9.500 26.500 20 34.500 30.500 26.500 30.500 13.500 20 5.500M8.500 12.500q11.500 5 23 0M8.500 27.500q11.500-5 23 0" fill="none" stroke="#d6ecff" stroke-width="2"/>''',
'''<defs><radialGradient id="mpiD" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#6cb4ff"/><stop offset=".55" stop-color="#2f7fd6"/><stop offset="1" stop-color="#174f98"/></radialGradient></defs><circle cx="20" cy="20" r="14.500" fill="url(#mpiD)"/><g fill="none" stroke="#e6f3ff" stroke-width="1.900"><path d="M7.700 12.400h24.600M7.700 27.600h24.600"/><ellipse cx="20" cy="20" rx="6.800" ry="14.500"/><circle cx="20" cy="20" r="14.500"/></g>''')
ed('simgeler.js','''globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>\'''','''globe:'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>\'''')
