"""random partners for the free coextension of AG(2,3) (n=10, r=4) and of AG-pt (n=9): args: which count seed"""
from r4 import *
which,cnt,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rng=random.Random(seed)
A9=LN; n=10 if which.startswith('10') else 9
L=[tuple(l)+(9,) for l in A9] if n==10 else base
M=sp(L,n,4)
if seed==0: print(len(M),is_matroid(M,n),sbo_part((M,n,0,1)),file=sys.stderr)
def relabel(B):
    p=list(range(n)); rng.shuffle(p); return [sum(1<<p[x] for x in range(n) if b>>x&1) for b in B]
def trans(r):   # random transversal / gammoid-like: T/Z not used; transversal with random sets
    while True:
        s=[rng.sample(range(n),rng.randint(2,6)) for _ in range(r)]; B={sum(1<<x for x in c) for c in itertools.product(*s) if len(set(c))==r}
        if len(B)>10 and all(any(b>>x&1 for b in B) for x in range(n)): return sorted(B)
def spav(r):    # random sparse paving SBO
    while True:
        CH=[]; c=[v for v in itertools.combinations(range(n),r)]; rng.shuffle(c); t=rng.randint(3,14)
        for v in c:
            if len(CH)<t and all(len(set(v)&set(h))<=r-2 for h in CH): CH.append(v)
        B=sp(CH,n,r)
        if sbo_part((B,n,0,1)): return B
for i in range(cnt):
    N=relabel(M) if 'self' in which else trans(4) if 'trans' in which else spav(4)
    M2=relabel(M); print(n,len(M2),*M2,len(N),*N)
