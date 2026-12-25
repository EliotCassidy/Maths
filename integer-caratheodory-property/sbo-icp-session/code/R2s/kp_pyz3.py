"""Exact z3: does (PY) fail at some interior p of a K' polytope (blocks capacity 1, sizes s_k, code X of distance>=2)?
Bad(v) iff exists x in X, d=d(v,x)>=3: s_x < (d-1)*p[k][v_k] for all k and s_x < (d-1)*s_y for all y with d(v,y)=2.
Option N=1: only codes satisfying (N*): no 3-dim pair-subbox {a_j,b_j}^3 x (fixed) containing a full parity class of X."""
import sys, random, itertools, os
from z3 import *
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
NEED_N=os.environ.get('N')=='1'
def violatesN(X):
    Xs=set(X)
    for J in itertools.combinations(range(m),3):
        rest=[k for k in range(m) if k not in J]
        for pairs in itertools.product(*[list(itertools.combinations(range(sizes[j]),2)) for j in J]):
            for fix in itertools.product(*[range(sizes[k]) for k in rest]):
                pts={}
                for bits in itertools.product((0,1),repeat=3):
                    t=[0]*m
                    for j,(pr,b) in zip(J,zip(pairs,bits)): t[j]=pr[b]
                    for k,f in zip(rest,fix): t[k]=f
                    pts[bits]=tuple(t) in Xs
                for par in (0,1):
                    if all(pts[b] for b in pts if sum(b)%2==par): return True
    return False
done=0; fails=0; tries=0
while done<ncodes and tries<50*ncodes:
    tries+=1
    X=random_code(sizes,rng,rng.randint(2,60))
    if NEED_N and violatesN(X): continue
    done+=1
    Xs=set(X); V=[v for v in itertools.product(*[range(s) for s in sizes]) if v not in Xs]
    P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
    def sl(x): return Sum([1-P[k][x[k]] for k in range(m)])-1
    S=Solver()
    for k in range(m): S.add(Sum(P[k])==1); S.add([P[k][i]>0 for i in range(sizes[k])])
    S.add([sl(y)>0 for y in X])
    for v in V:
        Y2=[y for y in X if dist(v,y)==2]; dis=[]
        for x in X:
            d=dist(v,x)
            if d<3: continue
            dis.append(And([sl(x)<(d-1)*P[k][v[k]] for k in range(m)]+[sl(x)<(d-1)*sl(y) for y in Y2]))
        S.add(Or(dis) if dis else BoolVal(False))
    if S.check()==sat:
        fails+=1; M=S.model()
        if fails<=3: print('PYFAIL',X,[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)],flush=True)
print(sizes,'N' if NEED_N else 'anyX','codes',done,'PY fails',fails,flush=True)
