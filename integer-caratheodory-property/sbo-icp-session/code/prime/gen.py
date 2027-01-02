"""random SBO matroids on r pairs from the solver; prints their families of common bases"""
import random,sys,time
from multiprocessing import Pool
sys.path.insert(0,'.')
from real import *
def go(a):
    seed,r,secs,lo,hi=a; rng=random.Random(seed); S,ix,C=setup(r); out=set(); t0=time.time(); tr=[sum(1<<(2*i+(X>>i&1)) for i in range(r)) for X in range(1<<r)]; T=S[:]
    while time.time()-t0<secs:
        s=Cadical153(bootstrap_with=C); N=rng.randint(lo,hi); V=rng.sample(range(1<<r),N)
        for X in rng.sample(V,rng.randint(2,r)): s.add_clause([ix[tr[X]]])
        W=set(V)
        for X in range(1<<r):
            if X not in W and rng.random()<.75: s.add_clause([-ix[tr[X]]])
        for v in rng.sample(T,rng.randint(0,40)): s.add_clause([ix[v]*rng.choice((1,-1)),ix[rng.choice(T)]*rng.choice((1,-1))])
        t1=time.time(); ok=s.solve()
        while ok and time.time()-t1<12:
            bases={S[i-1] for i in s.get_model() if i>0}; L=sorted(bases); rng.shuffle(L); bad=0
            for i,A in enumerate(L):
                for B in L[i+1:]:
                    z=sbo_fail(A,B,bases,r)
                    if z is not None: s.add_clause([-ix[A],-ix[B]]+[ix[X] for X in z]); bad+=1
                    if bad>=60: break
                if bad>=60: break
            if not bad: out.add(tuple(X for X in range(1<<r) if tr[X] in bases)); break
            ok=s.solve()
    return out
if __name__=="__main__":
    r,secs,lo,hi,sd=map(int,sys.argv[1:6])
    with Pool(4) as P: R=P.map(go,[(sd*10+i,r,secs,lo,hi) for i in range(4)])
    for V in sorted(set().union(*R)):
        if len(V)>=r+1: print(*V)
