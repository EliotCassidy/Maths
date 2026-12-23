"""z3: x0 min-slack; can all neighbours in a chosen SUBSET be weakly captured?  subsets: big (blocks size>=3), small (size 2)."""
import sys, random, itertools, os
from z3 import *
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
SUB=sys.argv[4]
fails=0
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(2,80))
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
    x0=X[0]
    nbs=[(k,g) for k in range(m) for g in range(sizes[k]) if g!=x0[k]]
    if SUB=='big': nbs=[(k,g) for k,g in nbs if sizes[k]>=3]
    elif SUB=='small': nbs=[(k,g) for k,g in nbs if sizes[k]==2]
    elif SUB.startswith('blk'): kk=int(SUB[3:]); nbs=[(k,g) for k,g in nbs if k==kk]
    def nbv(k,g): w=list(x0); w[k]=g; return tuple(w)
    S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X]); S.add([bad(nbv(k,g)) for k,g in nbs])
    if S.check()==sat:
        fails+=1; M=S.model()
        if fails<=2: print('SAT',X,x0,[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)],flush=True)
print(sizes,SUB,'codes',ncodes,'SAT count',fails,flush=True)
