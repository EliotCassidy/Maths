"""Full (PY) z3 query (independent of the proof) on random paving subcube codes with (N'), strict SBO check of N_X."""
import random, sys, time
from pav import *
from sbolib import sbo
rng=random.Random(int(sys.argv[1])); m=int(sys.argv[2]); N=int(sys.argv[3])
stats={}
for t in range(N):
    mf=rng.choice([None,1,2,3,m-3])
    X=random_code(m,rng,tries=rng.randint(3,40),maxfree=mf)
    if not X: continue
    nbig=sum(pc(F)<m for F,c in X); maxS=max(m-pc(F) for F,c in X)
    sb=sbo(matroid_bases(X,m),2*m)[:6] if m<=7 else '-'
    t0=time.time(); r,p=py_query(X,m,timeout=900000)
    stats[(sb,r)]=stats.get((sb,r),0)+1
    print(t,len(X),nbig,maxS,sb,r,round(time.time()-t0,1),X if r!='unsat' else '',p if p else '',flush=True)
print(stats)
