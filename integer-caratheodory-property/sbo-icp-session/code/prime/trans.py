import random,itertools,sys
import numpy as np
r,num,lo,hi,seed=map(int,sys.argv[1:]); rng=random.Random(seed); seen=set()
def match(el,adj,r):
    m={}
    def go(x,vis):
        for s in adj[x]:
            if s not in vis:
                vis.add(s)
                if s not in m or go(m[s],vis): m[s]=x; return True
        return False
    return all(go(x,set()) for x in el)
t=0
while len(seen)<num and t<200000:
    t+=1; k=rng.choice((2,3,3,4)); adj=[rng.sample(range(r),min(r,rng.randint(1,k))) for _ in range(2*r)]
    F=[X for X in range(1<<r) if match([2*i+(X>>i&1) for i in range(r)],adj,r)]
    if not lo<=len(F)<=hi: continue
    A=np.array([[X>>i&1 for i in range(r)]+[1] for X in F])
    if np.linalg.matrix_rank(A)<r+1: continue
    seen.add(tuple(F))
print('\n'.join(' '.join(map(str,F)) for F in sorted(seen)))
