import sys, random, itertools, numpy as np
from collections import Counter
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w')
import splitlat as S, exist as X
m=5; n=10  # a_k = k, b_k = m+k
Xc=['00000','11100','11010','00110','10001','01001','00101']   # bit k = coordinate k
def trans(bits): return sum((1<<k) if bits[k]=='1' else (1<<(m+k)) for k in range(m))
CH=set(trans(b) for b in Xc)
M1=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(n),m)) if x not in CH]
M2=[trans(''.join(t)) for t in itertools.product('01',repeat=m)]
C=sorted(set(M1)&set(M2)); print('common',len(C))
r1,r2=S.ranks(M1,n),S.ranks(M2,n)
V=np.array([[x>>i&1 for i in range(n)] for x in C],dtype=float)
pa=[1/7,1/8,1/8,1/56,23/28]; p=np.array(pa+[1-z for z in pa])
rng=random.Random(3)
for e in range(m):
    res=[X.split_index(n,V,r1,r2,p,e,np.array([rng.gauss(0,1) for _ in range(n)])) for _ in range(150)]
    print('coord',e, dict(Counter(map(str,res))))
