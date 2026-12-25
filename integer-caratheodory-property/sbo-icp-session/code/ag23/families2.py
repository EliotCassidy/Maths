"""pair lists for peel: co9co (free coextension of C9, n=10 r=5), agsum (AG(2,3)+U(1,2), n=11 r=4), random relabellings: kind count seed"""
from r4 import *
kind,cnt,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rng=random.Random(seed)
def coext(B,n,r):  # free coextension by element n: B' = {B+n} u {T: |T|=r+1 spanning}
    Bs=set(B); out=[b|1<<n for b in B]; rk=lambda T: max(bin(T&b).count('1') for b in B)
    return out+[t for t in (sum(1<<x for x in v) for v in itertools.combinations(range(n),r+1)) if rk(t)==r]
AG=[m(v) for v in itertools.combinations(range(9),3) if v not in LN]
if kind=='co9co': M,n=coext(M1,9,4),10
if kind=='agsum': M,n=[b|c for b in AG for c in (1<<9,1<<10)],11
print(kind,n,len(M),is_matroid(M,n),sbo_part((M,n,0,1)),file=sys.stderr)
for i in range(cnt):
    L=[]
    for _ in 0,1: p=list(range(n)); rng.shuffle(p); L.append([sum(1<<p[x] for x in range(n) if b>>x&1) for b in M])
    print(n,len(M),*L[0],len(M),*L[1])
