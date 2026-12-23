# z3 search (exact LRA) for a counterexample to Lemma E / Theorem K3m in the exceptional configuration:
# one block of size 3 (block 0), others binary. Asks: exists interior p with x0 min-slack, mu=p_{0,g}<=p_{0,h},
# w=x0[0->g] captured by some x AND w'=x0[0->h] captured by some x' (x'=x allowed).  Expect unsat.
import sys, random, itertools
from z3 import Real, Solver, And, Or, sat
rng=random.Random(int(sys.argv[1])); NC=int(sys.argv[2]); m=int(sys.argv[3])
sz=[3]+[2]*(m-1); ham=lambda a,b:sum(x!=y for x,y in zip(a,b))
res={'sat':0,'unsat':0}
for it in range(NC):
    allv=list(itertools.product(*[range(s) for s in sz])); rng.shuffle(allv); Xc=[]
    for v in allv[:rng.randint(4,30)]:
        if all(ham(v,x)>=2 for x in Xc): Xc.append(v)
    p=[[Real(f'p{j}_{i}') for i in range(sz[j])] for j in range(m)]
    sl={x:sum(1-p[j][x[j]] for j in range(m))-1 for x in Xc}
    base=[pi>0 for b in p for pi in b]+[sum(b)==1 for b in p]+[sl[x]>0 for x in Xc]
    def capt(v): return Or([And([sl[x]<(ham(v,x)-1)*p[j][v[j]] for j in range(m) if v[j]!=x[j]]) for x in Xc if ham(v,x)>=3] or [False])
    found=False
    for x0 in Xc:
        for g in range(3):
            if g==x0[0]: continue
            h=3-g-x0[0]; w=(g,)+x0[1:]; w2=(h,)+x0[1:]
            s=Solver(); s.add(base); s.add([sl[x0]<=sl[x] for x in Xc]); s.add(p[0][g]<=p[0][h]); s.add(capt(w)); s.add(capt(w2))
            if s.check()==sat: found=True; print('SAT',Xc,x0,g,s.model()); break
        if found: break
    res['sat' if found else 'unsat']+=1
print(m,res)
