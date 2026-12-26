"""t_split.py peelp seed count : tests of Lemma 1 (level splits), Theorem 2 (one-block bound) and Theorem 3 (relaxation) on random matroids, SBO or not."""
import sys, random, collections
from olib import *
exe,seed,cnt=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rg=random.Random(seed); c=collections.Counter()
K4=[b for b in uniform(3,6) if b not in (7,49,42,28)]
def rm(n,r): return rnd_linear(rg,n,r,rg.choice([2,3,5,7]))
ver=lambda r: 'PROVED' if any('WUC-PROVED' in x for x in r) else 'not proved'
for it in range(cnt):
    n=rg.choice([6,7]); r=3; A=rm(n,r)
    for S,k in splits(n,A):                               # Lemma 1
        lo,hi=halves(A,S,k); c['L1 split',is_matroid(n,lo) and is_matroid(n,hi)]+=1
    for _ in range(3):                                    # converse: a non-product level never gives two matroids
        S=rg.randrange(1,1<<(n-1)); lv=levels(A,S)
        if len(lv)>2:
            k=min(lv)+1; a,b,m=lv[k]
            if len(a)*len(b)!=m: lo,hi=halves(A,S,k); c['L1 converse: non-product, both halves matroids',is_matroid(n,lo) and is_matroid(n,hi)]+=1
    S=rg.randrange(1,(1<<n)-1); M=K4 if n==6 and rg.random()<.3 else A                   # Theorem 2
    lo=min(pc(b&S) for b in M)
    if lo==0:
        L=[b for b in uniform(r,n) if pc(b&S)<=1]
        if L: c['Th2 WUC of (M, |B cap S|<=1)',ver(peelp(exe,n,M,L))]+=1
    hs=stressed_relaxed(n,A)                              # Theorem 3
    if hs:
        H=rg.choice(hs); T=tighten(A,H); p=list(range(n)); rg.shuffle(p); N=relabel(rm(n,r) if rg.random()<.6 else (partition([(0,1),(2,3),tuple(range(4,n))])),p)
        if is_matroid(n,T):
            if len(set(T)&set(N))==0 or len(set(A)&set(N))==0: continue
            c['Th3 (tightened, relaxed)',ver(peelp(exe,n,T,N)),ver(peelp(exe,n,A,N))]+=1
        else: c['Th3 tightened set is no matroid']+=1
for k,v in sorted(c.items(),key=str): print(k,v)
r=peelp(exe,6,K4,partition([(0,3),(1,4),(2,5)])); print('control K4 x pairs:',ver(r),r[-1][:80]); print('K4 splits',len(splits(6,K4)),'stressed relaxed',stressed_relaxed(6,K4))
