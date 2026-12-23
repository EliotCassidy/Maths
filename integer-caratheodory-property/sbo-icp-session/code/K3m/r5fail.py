"""find p where argmin-big-entry neighbour of min-slack x0 is weakly captured; print anatomy (all neighbours)."""
import sys, random, itertools, os
from z3 import *
from fractions import Fraction as Fr
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
def capt(p,v,X):
    out=[]
    for x in X:
        d=dist(v,x)
        if d>=3:
            s=sum(1-p[k][x[k]] for k in range(m))-1
            if all(s<(d-1)*p[k][v[k]] for k in range(m) if v[k]!=x[k]): out.append(x)
    return out
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(2,80)); x0=X[0]
    P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
    def sl(x): return Sum([1-P[k][x[k]] for k in range(m)])-1
    def bad(v):
        dis=[]
        for x in X:
            d=dist(v,x)
            if d>=3: dis.append(And([sl(x)<(d-1)*P[k][v[k]] for k in range(m) if v[k]!=x[k]]))
        return Or(dis) if dis else BoolVal(False)
    base=[]
    for k in range(m): base+=[Sum(P[k])==1]+[P[k][i]>0 for i in range(sizes[k])]
    base+=[sl(y)>0 for y in X]
    nbs=[(k,g) for k in range(m) for g in range(sizes[k]) if g!=x0[k] and sizes[k]>=3]
    def nbv(k,g): w=list(x0); w[k]=g; return tuple(w)
    for (k,g) in nbs:
        S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X]); S.add([P[k][g]<=P[a][b] for a,b in nbs]); S.add(bad(nbv(k,g)))
        if S.check()==sat:
            M=S.model(); p=[[Fr(str(M.eval(P[a][i]))) for i in range(sizes[a])] for a in range(m)]
            print('X',X,'x0',x0); print(' p',[[str(t) for t in r] for r in p])
            print(' slacks',{x:str(sum(1-p[a][x[a]] for a in range(m))-1) for x in X})
            for (a,b) in [(a,b) for a in range(m) for b in range(sizes[a]) if b!=x0[a]]:
                w=nbv(a,b); print('  nb',w,'size',sizes[a],'entry',str(p[a][b]),'captured by',capt(p,w,X))
            break
