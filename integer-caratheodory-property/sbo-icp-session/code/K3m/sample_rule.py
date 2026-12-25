"""Random exact (Fraction) points: the K3m rule apex is a good apex by the FULL first-exit test (true_good)."""
import sys, random, itertools
from fractions import Fraction as Fr
from kp_rules import dist, random_code, rand_p, slack, true_good, interior
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); npts=int(sys.argv[3]); m=len(sizes)
B=[k for k in range(m) if sizes[k]>=3]
def capt(p,v,X):
    for x in X:
        d=dist(v,x)
        if d>=3:
            s=slack(p,x)
            if all(s<(d-1)*p[k][v[k]] for k in range(m) if v[k]!=x[k]): return x
    return None
done=0; bad=0; used_alt=0; tries=0
while done<npts and tries<100*npts:
    tries+=1
    X=random_code(sizes,rng,rng.randint(1,100))
    # random point: mixture of vertices with random weights (+ random mode)
    Xs=set(X); V=[v for v in itertools.product(*[range(s) for s in sizes]) if v not in Xs]
    if rng.random()<0.5:
        p=rand_p(sizes,rng,rng.choice('ucx'))
    else:
        S=rng.sample(V,min(len(V),rng.randint(2,6))); wts=[Fr(rng.randint(1,30)) for _ in S]; t=sum(wts)
        p=[[sum(w for v,w in zip(S,wts) if v[k]==i)/t for i in range(sizes[k])] for k in range(m)]
        eps=Fr(1,rng.randint(20,200)); p=[[(1-eps)*a+eps/len(r) for a in r] for r in p]
    if not interior(p,X) or any(a<=0 for r in p for a in r): continue
    done+=1
    x0=min(X,key=lambda x:slack(p,x))
    nbs=[(k,g) for k in B for g in range(sizes[k]) if g!=x0[k]]
    k,g=min(nbs,key=lambda t:p[t[0]][t[1]])
    w=list(x0); w[k]=g; w=tuple(w)
    x=capt(p,w,X)
    if x is not None:
        assert len(B)==1 and sizes[k]==3 and x[k] not in (x0[k],g), ('unexpected capture',X,p,x0,w,x)
        w=list(x0); w[k]=x[k]; w=tuple(w); used_alt+=1
        assert capt(p,w,X) is None, ('alt captured',X,p)
    if not true_good(p,w,X,sizes): bad+=1; print('NOT GOOD',X,p,w)
print(sizes,'points',done,'alt used',used_alt,'not good',bad,flush=True)
