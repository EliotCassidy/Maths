from exact import *; import sys,json
from pres import pres
out=[]
for l in list(open('n1.txt'))[:9]:
    if ' p ' not in l: continue
    n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p); T=pres(M1,n); T2=pres(M2,n); out.append(dict(n=n,T1=T,T2=T2,w=[int(x) for x in w],k=int(k)))
json.dump(out,open('r14.json','w')); print(out[0])
