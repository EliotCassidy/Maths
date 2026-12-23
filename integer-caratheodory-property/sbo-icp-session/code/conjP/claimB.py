# Reduced two-corner system for Claim B:  x0=0 has minimal slack, w=e_j, wbar=1-e_j, x1=1_Y doubly captures (w,wbar).
import sys
from pycore import *
def system(m,Y,j,minslack=True):
    P=[z3.Real('q%d'%i) for i in range(m)]
    s=z3.Solver()
    for i in range(m): s.add(P[i]>0,P[i]<1)
    x0=0; x1=sum(1<<k for k in Y)
    S0=z3.Sum([zq(P,x0,k) for k in range(m)])-1; S1=z3.Sum([zq(P,x1,k) for k in range(m)])-1
    s.add(S0>0,S1>0)
    if minslack: s.add(S1>=S0)
    w=1<<j; wb=((1<<m)-1)^w
    for v in (w,wb):
        D=v^x1; d=pc(D)
        if d<3: return 'trivial'
        for k in range(m):
            if bit(D,k): s.add((d-1)*zq(P,x1,k)>S1)
    r=s.check()
    return str(r), (s.model() if r==z3.sat else None)
for m in range(4,int(sys.argv[1])+1):
    out=[]
    for y in range(2,m+1):
        Y=list(range(y))
        for j in (0,m-1):   # j in Y  /  j not in Y
            if j==m-1 and y==m: continue
            r=system(m,Y,j)
            out.append((y,'jinY' if j in Y else 'jout',r[0]))
            if r[0]=='sat': print('SAT',m,y,j,r[1])
    print(m,out)
