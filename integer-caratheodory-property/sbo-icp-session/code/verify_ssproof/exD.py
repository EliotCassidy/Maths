import sys, random, numpy as np
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w')
import splitlat as S, exist as X
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
n=10; A=list(map(int,L[1].split()))[2:]; B=list(map(int,L[2].split()))[2:]
C=sorted(set(A)&set(B)); r1,r2=S.ranks(A,n),S.ranks(B,n)
V=np.array([[x>>i&1 for i in range(n)] for x in C],dtype=float)
p=np.array([1/2,81/172,85/172,91/258,1/2,91/258,87/172,0,81/172,91/258])
rng=random.Random(5)
for e in range(n):
    if p[e] in (0,1): continue
    res=[X.split_index(n,V,r1,r2,p,e,np.array([rng.gauss(0,1) for _ in range(n)])) for _ in range(60)]
    from collections import Counter
    print(e, dict(Counter(map(str,res))))
