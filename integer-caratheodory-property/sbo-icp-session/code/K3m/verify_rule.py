"""Exact z3 check of the K3m rule over ALL codewords of random codes:
x0 min-slack, mu=p[k][g] min off-x0 entry over blocks of size>=3, w=x0[k->g].
Claim: w not captured, or (k unique big block, s_k=3, h = third element) w_h=x0[k->h] not captured.
Query 'bad(w) and (s_k>=4 or |B|>=2 or bad(w_h))' must be unsat.  Capture = weak (box) capture."""
import sys, random, itertools
from z3 import *
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
B=[k for k in range(m) if sizes[k]>=3]
q=0; fails=0
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(1,100))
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
    for x0 in X:
        nbs=[(k,g) for k in B for g in range(sizes[k]) if g!=x0[k]]
        def nbv(k,g): w=list(x0); w[k]=g; return tuple(w)
        for (k,g) in nbs:
            S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X]); S.add([P[k][g]<=P[a][b] for a,b in nbs])
            S.add(bad(nbv(k,g)))
            if len(B)==1 and sizes[k]==3:
                h=[i for i in range(3) if i not in (x0[k],g)][0]; S.add(bad(nbv(k,h)))
            q+=1
            if S.check()==sat:
                fails+=1; M=S.model(); print('FAIL',X,x0,(k,g),[[str(M.eval(P[a][i])) for i in range(sizes[a])] for a in range(m)],flush=True)
print(sizes,'codes',ncodes,'queries',q,'FAILS',fails,flush=True)
