"""z3: x0 min-slack; can ALL neighbours x0[k->g] be WEAKLY captured (s_x<(d-1)p_{j,w_j} for j in D(w,x), d>=3)?
mode env W=1 weak (ignore d=2 cuts), W=0 full bad."""
import sys, random, itertools, os
from z3 import *
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
W=os.environ.get('W','1')=='1'
fails=0; q=0
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(2,80))
    P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
    def sl(x): return Sum([1-P[k][x[k]] for k in range(m)])-1
    def bad(v):
        Y2=[y for y in X if dist(v,y)==2]; dis=[]
        for x in X:
            d=dist(v,x)
            if d>=3:
                c=[sl(x)<(d-1)*P[k][v[k]] for k in range(m) if v[k]!=x[k]]
                if not W: c+=[sl(x)<(d-1)*sl(y) for y in Y2]
                dis.append(And(c))
        return Or(dis) if dis else BoolVal(False)
    base=[]
    for k in range(m): base+=[Sum(P[k])==1]+[P[k][i]>0 for i in range(sizes[k])]
    base+=[sl(y)>0 for y in X]
    x0=X[0]
    nbs=[(k,g) for k in range(m) for g in range(sizes[k]) if g!=x0[k]]
    def nbv(k,g): w=list(x0); w[k]=g; return tuple(w)
    S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X]); S.add([bad(nbv(k,g)) for k,g in nbs]); q+=1
    if S.check()==sat:
        fails+=1; M=S.model(); print('FAIL',X,x0,[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)],flush=True)
print(sizes,'W',W,'codes',ncodes,'FAILS',fails,flush=True)
