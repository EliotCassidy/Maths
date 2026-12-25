import random, sys, time
from pav import *
from sbolib import sbo
rng=random.Random(int(sys.argv[1])); m=int(sys.argv[2]); N=int(sys.argv[3])
stats={}
for t in range(N):
    X=random_code(m,rng,tries=rng.randint(3,40))
    if not X: continue
    hasbig=any(pc(F)<m for F,c in X)
    sb='-'
    if m<=6:
        B=matroid_bases(X,m); sb=sbo(B,2*m)[:6]
    t0=time.time(); r,p=py_query(X,m,timeout=600000)
    key=(sb,r); stats[key]=stats.get(key,0)+1
    print(t,len(X),'big' if hasbig else 'pts',sb,r,round(time.time()-t0,1),X if r!='unsat' else '',p if p else '',flush=True)
print(stats)
