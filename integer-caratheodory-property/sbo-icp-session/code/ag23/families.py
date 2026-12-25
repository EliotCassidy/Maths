"""pair lists for ./peel (stdout: "n k1 B1.. k2 B2.."; counts on stderr).  usage: families.py ag | co9 | co10 | rand n r count seed [ctl]
 ag   : AG(2,3) x all labelled copies of AG(2,3), up to Aut
 co9  : C9 = free coextension of AG(2,3)-point (rank 4) x all labelled copies of C9, up to Aut
 co10 : C10 = free coextension of AG(2,3) (rank 4) x all labelled copies of C10, up to Aut
 rand : random sparse paving SBO (ctl: non-SBO) x {sparse paving SBO, transversal, dual transversal, partition}"""
from r4 import *; from dc import *
kind=sys.argv[1]
def fam(B,n):
    assert sbo(B,n) if n==9 else is_matroid(B,n) and sbo_part((B,n,0,1))
    G=aut(B,n); tot,R=copies(B,n,G); print('bases',len(B),'aut',len(G),'copies',tot,'orbits',len(R),file=sys.stderr)
    for b in R: print(n,len(B),*B,len(b),*b)
if kind=='ag': fam([m(v) for v in itertools.combinations(range(9),3) if v not in LN],9)
if kind=='co9': fam(M1,9)
if kind=='co10': fam(sp([tuple(l)+(9,) for l in LN],10,4),10)
if kind=='rand':
    sys.argv=sys.argv[1:]
    n,r,cnt,seed=map(int,sys.argv[1:5]); ctl='ctl' in sys.argv; rng=random.Random(1000*n+100*r+seed)
    def relabel(B):
        p=list(range(n)); rng.shuffle(p); return [sum(1<<p[x] for x in range(n) if b>>x&1) for b in B]
    def trans(r):
        while True:
            s=[rng.sample(range(n),rng.randint(2,max(3,n//2))) for _ in range(r)]; B=set()
            def rec(i,m):
                if i==r: B.add(m); return
                for x in s[i]:
                    if not m>>x&1: rec(i+1,m|1<<x)
            rec(0,0)
            if len(B)>10: return sorted(B)
    def spav(r):
        while True:
            CH=[]; c=[v for v in itertools.combinations(range(n),r)]; rng.shuffle(c); t=rng.randint(4,20 if not ctl else 30)
            for v in c:
                if len(CH)<t and all(len(set(v)&set(h))<=r-2 for h in CH): CH.append(v)
            B=sp(CH,n,r); s=sbo_part((B,n,0,1))
            if s!=ctl: return B
    def part(r):
        # partition matroid with r blocks (capacity 1)
        p=list(range(n)); rng.shuffle(p); cut=sorted(rng.sample(range(1,n),r-1)); bl=[p[a:b] for a,b in zip([0]+cut,cut+[n])]; return [sum(1<<x for x in c) for c in itertools.product(*bl)]
    full=(1<<n)-1; dual=lambda B:[full^b for b in B]
    for i in range(cnt):
        A=spav(r); k=rng.choice('stdp'); B=spav(r) if k=='s' and not ctl else trans(r) if k=='t' else dual(trans(n-r)) if k=='d' else part(r); print(n,len(A),*A,len(B),*B)
