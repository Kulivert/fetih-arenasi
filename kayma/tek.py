# ekran testinin tek sahnesini iki kopyada dener: python3 -I tek.py KÖK SAHNE
import sys,re
KOK,SC=sys.argv[1:3]
s=open('/home/user/fetih-arenasi/tests/ekran-testi.py',encoding='utf-8').read()
s=re.sub(r'ROOT=.*','ROOT=%r'%KOK,s,count=1)
s=s.replace('os.makedirs(OUT,exist_ok=True)','SCENES=[x for x in SCENES if x[0]==%r];SIZES=SIZES[:7:3]+[SIZES[7],SIZES[12]]\nos.makedirs(OUT,exist_ok=True)'%SC,1)
sys.argv=['ekran-testi.py','/tmp/claude-0/s/974029130000/scratchpad/kayma/cikti']
exec(compile(s,'ekran-testi.py','exec'))
