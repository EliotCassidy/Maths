# Reduced two-corner system: x0=0 minimal slack, w=1_T (|T|=t), wbar, x1=1_Y doubly captures (w,wbar)?
import sys
from pycore import *
def system(m,T,Y):
    P=[z3.Real('q%d'%i) for i in range(m)]
    s=z3.Solver()
    for i in range(m): s.add(P[i]>0,P[i]<1)
    x1=sum(1<<k for k in Y)
    S0=z3.Sum(P)-1; S1=z3.Sum([zq(P,x1,k) for k in range(m)])-1
    s.add(S0>0,S1>=S0)
    w=sum(1<<k for k in T); wb=((1<<m)-1)^w
    for v in (w,wb):
        D=v^x1; d=pc(D)
        if d<3: return 'triv'
        for k in range(m):
            if bit(D,k): s.add((d-1)*zq(P,x1,k)>S1)
    return str(s.check())
t=int(sys.argv[2])
for m in range(max(4,t+1),int(sys.argv[1])+1):
    T=list(range(t)); res={}
    for a in range(0,t+1):        # |Y ∩ T|
        for b in range(0,m-t+1):  # |Y \ T|
            if a+b<2: continue
            Y=list(range(a))+list(range(t,t+b))
            r=system(m,T,Y); res[r]=res.get(r,[])+[(a,b)]
    print(m,{k:(v if k=='sat' else len(v)) for k,v in res.items()},flush=True)
