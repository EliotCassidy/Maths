"""Relaxed check of Step 1 (X={x0,x} only): with mu=p[k][g] the min off-x0 entry over big blocks and x0 min-slack,
x can capture w=x0[k->g] only if x_k = third element, k is the unique big block and s_k=3."""
import itertools
from z3 import *
from kp_rules import dist
viol=0; sat_ok=0; tot=0
for sizes in [s for L in range(3,6) for s in itertools.product((2,3,4),repeat=L) if max(s)>=3 and sorted(s)==list(s)][:60]:
    m=len(sizes); B=[k for k in range(m) if sizes[k]>=3]; x0=tuple([0]*m)
    for k in B:
      g=1
      for x in itertools.product(*[range(s) for s in sizes]):
        if dist(x,x0)<2: continue
        w=list(x0); w[k]=g; w=tuple(w)
        if dist(w,x)<3: continue
        tot+=1
        P=[[Real('p%d_%d'%(a,i)) for i in range(s)] for a,s in enumerate(sizes)]
        def sl(y): return Sum([1-P[a][y[a]] for a in range(m)])-1
        S=Solver()
        for a in range(m): S.add(Sum(P[a])==1); S.add([P[a][i]>0 for i in range(sizes[a])])
        S.add(sl(x0)>0, sl(x)>=sl(x0))
        S.add([P[k][g]<=P[a][i] for a in B for i in range(1,sizes[a])])
        d=dist(w,x); S.add(And([sl(x)<(d-1)*P[a][w[a]] for a in range(m) if w[a]!=x[a]]))
        if S.check()==sat:
            ok = x[k] not in (0,g) and len(B)==1 and sizes[k]==3
            if ok: sat_ok+=1
            else: viol+=1; print('VIOLATION',sizes,k,x)
print('pairs tested',tot,'sat in exceptional config',sat_ok,'violations',viol)
