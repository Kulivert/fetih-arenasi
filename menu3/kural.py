import re,sys
s=open(sys.argv[1]).read();P=re.compile(sys.argv[2]);n=int(sys.argv[3]) if len(sys.argv)>3 else 300
s=re.sub(r'/\*.*?\*/','',s,flags=re.S);i=0;m=''
for x in re.finditer(r'([^{}]+)\{([^{}]*)\}',s):
    a=x[1].strip()
    if P.search(a):print((a[-170:]+'{'+x[2]+'}')[:n])
