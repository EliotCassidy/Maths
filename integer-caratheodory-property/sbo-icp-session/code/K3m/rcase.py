"""z3: mu=p[k][g] min off-x0 entry over big blocks; x captures w=x0[k->g] with x_k=h (third elt); can w'=x0[k->h] also be captured?"""
import sys, random, itertools, os
from z3 import *
from fractions import Fraction as Fr
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
sat_ct=0; q=0
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(2,80)); x0=X[0]
    P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
    def sl(x): return Sum([1-P[k][x[k]] for k in range(m)])-1
    def captby(v,x):
        d=dist(v,x)
        if d<3: return BoolVal(False)
        return And([sl(x)<(d-1)*P[k][v[k]] for k in range(m) if v[k]!=x[k]])
    def bad(v): return Or([captby(v,x) for x in X])
    base=[]
    for k in range(m): base+=[Sum(P[k])==1]+[P[k][i]>0 for i in range(sizes[k])]
    base+=[sl(y)>0 for y in X]
    nbs=[(k,g) for k in range(m) for g in range(sizes[k]) if g!=x0[k] and sizes[k]>=3]
    def nbv(k,g): w=list(x0); w[k]=g; return tuple(w)
    for (k,g) in nbs:
        for x in X:
            h=x[k]
            if h in (g,x0[k]) or dist(nbv(k,g),x)<3: continue
            S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X]); S.add([P[k][g]<=P[a][b] for a,b in nbs])
            S.add(captby(nbv(k,g),x)); S.add(bad(nbv(k,h))); q+=1
            if S.check()==sat:
                sat_ct+=1; M=S.model()
                if sat_ct<=3: print('SAT',X,x0,(k,g),x,[[str(M.eval(P[a][i])) for i in range(sizes[a])] for a in range(m)],flush=True)
print(sizes,'queries',q,'SAT',sat_ct,flush=True)
