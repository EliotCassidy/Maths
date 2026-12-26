import sys
from fractions import Fraction
from exact import *
for fn in ('n14hits.txt','margall.txt'):
    tot=r1=bl=0; ns={}; prs=set()
    for l in open(fn):
        if ' p ' not in l: continue
        n,M1,M2,p=parse(l); Q,H,A,c,nm,w,k,s,m,fs,err=test(n,M1,M2,p); K=(H[:,s==0]==0).all(1); h=H[K].tolist(); S=[int(z) for z in s]; tot+=1; ns[n]=ns.get(n,0)+1; prs.add((tuple(sorted(M1)),tuple(sorted(M2)))); any1=False; single=False
        for v in h:
            j=[i for i in range(len(S)) if v[i]>0]; b=min(j,key=lambda i:Fraction(S[i],v[i])); lam=Fraction(S[b],v[b])
            any1|=any(v[i]==1 and S[i]==lam for i in j); single|=lam>=int(m)
        r1+=any1; bl+=not single
    print(fn,'points',tot,'n',ns,'distinct pairs',len(prs),'with Rule1 base',r1,'no single base at level m',bl)
