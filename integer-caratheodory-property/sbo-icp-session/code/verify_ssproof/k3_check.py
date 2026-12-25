# Exact check of Theorem K3 rule (R2s report): blocks of size >=3, code X of distance >=2, p interior.
# Apex w = x0[k->g], x0 = argmin slack cut, mu = p_{k,g} smallest entry off x0.  Claim: every cut x with d(w,x)>=3 has
# s_x >= (d-1)*m_w  (so the exit facet can be taken at lattice distance 1).  Adversarial p: biased towards small slacks.
import sys, random, itertools
from fractions import Fraction as F
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); fails=0; pts=0
def ham(a,b): return sum(x!=y for x,y in zip(a,b))
for it in range(N):
    m=rng.randint(3,5); sz=[rng.randint(3,4) for _ in range(m)]
    allv=list(itertools.product(*[range(s) for s in sz])); rng.shuffle(allv); Xc=[]
    for v in allv[:rng.randint(3,25)]:
        if all(ham(v,x)>=2 for x in Xc): Xc.append(v)
    for t in range(30):
        # random p: mostly concentrate near a cut to make slacks small
        c=rng.choice(Xc); p=[]
        for j in range(m):
            wts=[rng.randint(1,30) for _ in range(sz[j])]
            if rng.random()<0.7: wts[c[j]]+=rng.randint(0,400)
            S=sum(wts); p.append([F(a,S) for a in wts])
        sl={x:sum(1-p[j][x[j]] for j in range(m))-1 for x in Xc}
        if min(sl.values())<=0: continue
        pts+=1
        x0=min(Xc,key=lambda x:sl[x])
        mu,k,g=min((p[j][i],j,i) for j in range(m) for i in range(sz[j]) if i!=x0[j])
        w=list(x0); w[k]=g; w=tuple(w); assert w not in Xc
        mw=min(p[j][w[j]] for j in range(m))
        for x in Xc:
            d=ham(w,x)
            if d>=3 and sl[x] < (d-1)*mw: fails+=1; print('FAIL',sz,Xc,p,x); break
print('points',pts,'fails',fails)
