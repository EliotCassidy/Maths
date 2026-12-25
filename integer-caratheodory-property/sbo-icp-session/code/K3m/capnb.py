"""Capacity>1: x0 = min-slack codeword; can ALL exchange-neighbours x0-e+f inside blocks of size>=3 be weakly captured?
Also mode PY (env MODE=py): plain (PY) failure search.  Codes random; blocks spec s:c."""
import sys, random, itertools, os
from z3 import *
spec=[tuple(map(int,t.split(':'))) for t in sys.argv[1].split(',')]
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
    P=[Real('p%d'%e) for e in E]
    def sl(H): return Sum([P[e] for e in E if e not in H])-1
    def bad(v):
        terms=[P[e] for e in v]+[1-P[e] for e in E if e not in v]; dis=[]
        for H in X:
            d=len(v-H)
            if d>=3: dis.append(And([sl(H)<(d-1)*t for t in terms]))
        return Or(dis) if dis else BoolVal(False)
    S=Solver()
    for b,(s,c) in zip(blocks,spec): S.add(Sum([P[e] for e in b])==c); S.add([And(P[e]>0,P[e]<1) for e in b])
    S.add([sl(H)>0 for H in X])
    x0=X[0]; S.add([sl(x0)<=sl(H) for H in X])
    nbs=[]
    for b,(s,c) in zip(blocks,spec):
        if s<3: continue
        for e in b:
            for f in b:
                if e in x0 and f not in x0: nbs.append((x0-{e})|{f})
    S.add([bad(w) for w in nbs])
    if S.check()==sat:
        fails+=1; M=S.model()
        if fails<=2: print('SAT',[sorted(H) for H in X],[str(M.eval(P[e])) for e in E],flush=True)
print(spec,'codes',ncodes,'all big-block neighbours captured: SAT count',fails,flush=True)
