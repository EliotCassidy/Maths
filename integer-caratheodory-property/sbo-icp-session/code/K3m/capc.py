"""Capacity>1 exploration.  M2 = sum U(c_j,S_j), M1 sparse paving with circuit-hyperplane family X of M2-bases,
|H & H'| <= r-2.  Q = prod Delta(c_j,S_j) cap {y(E-H) >= 1}.  z3: exists interior p with EVERY vertex weakly captured?
(weak capture: some H with d=|v-H|>=3 and s_H < (d-1)*m_v, m_v = min(p_e (e in v), 1-p_e (e notin v)).)"""
import sys, random, itertools
from z3 import *
spec=[tuple(map(int,t.split(':'))) for t in sys.argv[1].split(',')]   # s:c per block
rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3])
E=[]; blocks=[]
for j,(s,c) in enumerate(spec):
    blocks.append(list(range(len(E),len(E)+s))); E+=list(range(len(E),len(E)+s))
r=sum(c for s,c in spec)
M2B=[frozenset(itertools.chain(*t)) for t in itertools.product(*[itertools.combinations(b,c) for b,(s,c) in zip(blocks,spec)])]
fails=0
for cc in range(ncodes):
    L=M2B[:]; rng.shuffle(L); X=[]; tgt=rng.randint(1,len(L))
    for H in L:
        if len(X)>=tgt: break
        if all(len(H&G)<=r-2 for G in X): X.append(H)
    V=[v for v in M2B if v not in X]
    P=[Real('p%d'%e) for e in E]
    def sl(H): return Sum([P[e] for e in E if e not in H])-1
    S=Solver()
    for b,(s,c) in zip(blocks,spec): S.add(Sum([P[e] for e in b])==c); S.add([And(P[e]>0,P[e]<1) for e in b])
    S.add([sl(H)>0 for H in X])
    for v in V:
        terms=[P[e] for e in v]+[1-P[e] for e in E if e not in v]
        dis=[]
        for H in X:
            d=len(v-H)
            if d>=3: dis.append(And([sl(H)<(d-1)*t for t in terms]))
        S.add(Or(dis) if dis else BoolVal(False))
    res=S.check()
    if res==sat:
        fails+=1; M=S.model()
        print('PYFAIL |X|=%d'%len(X),[sorted(H) for H in X],[str(M.eval(P[e])) for e in E],flush=True)
print(spec,'codes',ncodes,'PY fails',fails,flush=True)
