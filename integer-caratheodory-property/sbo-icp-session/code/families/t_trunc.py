import random
from gen import *
rng=random.Random(2)
for (n0,B0) in KNOWN:
    r0=popc(B0[0])
    print('known n',n0,'r',r0,sbo(B0,n0), 'trunc', [ (k,sbo(truncate(B0,k),n0)) for k in range(2,r0)], flush=True)
# sums with small pieces then truncate by one
cnt={}
for t in range(60):
    n0,B0=rng.choice(KNOWN); m=rng.randint(2,3); rr=rng.randint(1,m-1)
    piece=rng.choice(['U','T'])
    Bp=list(subsets_of_size(m,rr)) if piece=='U' else rand_transversal(rng,m,rr)[0]
    S=direct_sum(B0,n0,Bp,m); rs=popc(S[0]); k=rs-1; T=truncate(S,k)
    s=sbo(T,n0+m,120); cnt[s]=cnt.get(s,0)+1
    if s!='SBO': print('NOT SBO: T%d(K%d+%s%d,%d)'%(k,n0,piece,m,rr))
print(cnt)
