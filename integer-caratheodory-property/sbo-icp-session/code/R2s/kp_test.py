import sys, random, itertools
from kp_rules import *
sizes=list(map(int,sys.argv[1].split(','))); seed=int(sys.argv[2]); ncodes=int(sys.argv[3]); npts=int(sys.argv[4])
rng=random.Random(seed)
stats={'pts':0,'PYfail':0,'nb_fail':0,'d2_fail':0,'boxgood_fail':0}
ex=[]
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(1,40)); Xs=set(X)
    V=[v for v in itertools.product(*[range(s) for s in sizes]) if v not in Xs]
    for _ in range(npts):
        p=rand_p(sizes,rng,rng.choice('ucx'))
        if not interior(p,X): continue
        stats['pts']+=1
        good=[v for v in V if true_good(p,v,X,sizes)]
        if not good: stats['PYfail']+=1; continue
        if all(captured(p,v,X) for v in V): stats['boxgood_fail']+=1
        x0=min(X,key=lambda x:slack(p,x))
        nb=[v for v in V if dist(v,x0)==1]; d2=[v for v in V if dist(v,x0)<=2]
        if all(captured(p,v,X) for v in nb):
            stats['nb_fail']+=1
            if len(ex)<3: ex.append((X,[[str(a) for a in b] for b in p]))
        if all(captured(p,v,X) for v in d2): stats['d2_fail']+=1
print(sizes,stats); 
for e in ex: print(e)
