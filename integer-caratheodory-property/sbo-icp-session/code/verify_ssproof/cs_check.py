# Independent check of Theorem CS (R2s report): M1 paving (random big hyperplanes), M2 partition with capacities.
# Claim: every split vertex has index 1 or 2.  Uses my own split_index (scratchpad/w/exist.py).
import sys, random, itertools, numpy as np
from collections import Counter
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w')
import splitlat as S, exist as X
from sbo_strict import is_matroid
rng=random.Random(int(sys.argv[1])); NI=int(sys.argv[2])
tot=Counter()
for inst in range(NI):
    n=rng.randint(6,8); r=rng.randint(3,4)
    H=[]
    for _ in range(40):
        h=frozenset(rng.sample(range(n),rng.randint(r,min(n-1,r+2))))
        if all(len(h&g)<=r-2 for g in H): H.append(h)
    B1=[sum(1<<i for i in c) for c in itertools.combinations(range(n),r) if not any(set(c)<=h for h in H)]
    perm=list(range(n)); rng.shuffle(perm); nb=rng.randint(2,r)
    cuts=sorted(rng.sample(range(1,n),nb-1)); blocks=[perm[a:b] for a,b in zip([0]+cuts,cuts+[n])]
    caps=[1]*nb
    for _ in range(r-nb):
        k=rng.choice([k for k in range(nb) if caps[k]<len(blocks[k])] or [0]); caps[k]+=1
    if sum(caps)!=r or any(caps[k]>len(blocks[k]) for k in range(nb)): continue
    B2=[sum(1<<i for i in c) for c in itertools.combinations(range(n),r) if all(sum(1 for i in c if i in blocks[k])==caps[k] for k in range(nb))]
    C=sorted(set(B1)&set(B2))
    if len(C)<n or not is_matroid(B1,n): continue
    V=np.array([[x>>i&1 for i in range(n)] for x in C],dtype=float)
    if np.linalg.matrix_rank(V-V[0])<4: continue
    r1,r2=S.ranks(B1,n),S.ranks(B2,n); tot['inst']+=1
    for s in range(6):
        idx=rng.sample(range(len(C)),rng.randint(2,len(C))); w=np.array([rng.random() for _ in idx]); w/=w.sum()
        p=(w[:,None]*V[idx]).sum(0)
        for e in range(n):
            if 1e-6<p[e]<1-1e-6:
                for _ in range(15):
                    tot[str(X.split_index(n,V,r1,r2,p,e,np.array([rng.gauss(0,1) for _ in range(n)])))]+=1
print(dict(tot))
