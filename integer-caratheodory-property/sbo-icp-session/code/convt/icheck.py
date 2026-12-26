"""Numeric test of Cor. I5/I6: random p with Np integral (random sums of N common bases), N=5,6; exact search for a saturated simplex containing p among common bases of the minimal face.
usage: icheck.py file(log-format lines) N samples seed"""
import sys,random,itertools
from fractions import Fraction as F
from sysx import parse
def unimod(cols,n):
    k=len(cols); A=[[c>>e&1 for c in cols] for e in range(n)]+[[1]*k]; r=0
    for c in range(k):
        while True:
            nz=[i for i in range(r,len(A)) if A[i][c]]
            if not nz: return False
            p=min(nz,key=lambda i:abs(A[i][c])); A[r],A[p]=A[p],A[r]; f=False
            for i in range(r+1,len(A)):
                if A[i][c]:
                    q=A[i][c]//A[r][c]; A[i]=[a-q*b for a,b in zip(A[i],A[r])]; f|=A[i][c]!=0
            if not f: break
        if abs(A[r][c])!=1: return False
        r+=1
    return True
def solve(cols,w,n):
    k=len(cols); A=[[F(c>>e&1) for c in cols]+[F(w[e])] for e in range(n)]; r=0
    for c in range(k):
        p=next((i for i in range(r,n) if A[i][c]),None)
        if p is None: return None
        A[r],A[p]=A[p],A[r]; q=A[r][c]; A[r]=[x/q for x in A[r]]
        for i in range(n):
            if i!=r and A[i][c]: q=A[i][c]; A[i]=[x-q*y for x,y in zip(A[i],A[r])]
        r+=1
    if any(A[i][k] for i in range(k,n)): return None
    return [A[i][k] for i in range(k)]
def find(Q,w,N,n,rnd,tries=4000):
    lo=sum(1<<e for e in range(n) if w[e]==N); ze=sum(1<<e for e in range(n) if w[e]==0); V=[b for b in Q if b&lo==lo and not b&ze]
    # integral decompositions first (at most N columns), then random real simplices
    for _ in range(tries):
        rest=list(w); got=[]
        X=V[:]; rnd.shuffle(X); f=[F(x) for x in w]; cols=[]; 
        # greedy rational peeling: subtract random base maximally inside the cone of V (checked by final solve)
        for b in X:
            if all(rest[e]>=1 for e in range(n) if b>>e&1): 
                while all(rest[e]>=1 for e in range(n) if b>>e&1) and len(got)<N: rest=[rest[e]-(b>>e&1) for e in range(n)]; got.append(b)
            if len(got)==N: break
        if any(rest): continue
        cols=sorted(set(got))
        s=solve(cols,w,n)
        if s and all(x>=0 for x in s) and unimod(cols,n): return cols,s
    for _ in range(tries):
        k=rnd.randint(2,min(n,len(V))); cols=rnd.sample(V,k)
        s=solve(cols,w,n)
        if s and all(x>=0 for x in s) and unimod(cols,n): return cols,s
    return None
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[4])); N=int(sys.argv[2]); tot=ok=skip=0; badl=[]
    for l in open(sys.argv[1]):
        if ' p ' not in l: continue
        n,M1,M2,p=parse(l); Q=sorted(set(M1)&set(M2)); pc=[bin(x).count('1') for x in range(1<<n)]; R=[[max(pc[b&S] for b in M) for S in range(1<<n)] for M in (M1,M2)]
        for _ in range(int(sys.argv[3])):
            v=[rnd.choice(Q) for _ in range(N)]; w=[sum(b>>e&1 for b in v) for e in range(n)]; 
            if any(0<x<2 for x in w) or any(0<N*r[S]-sum(w[e] for e in range(n) if S>>e&1)<2 for r in R for S in range(1<<n)): skip+=1; continue
            tot+=1
            if find(Q,w,N,n,rnd): ok+=1
            else: badl.append(w)
    print(sys.argv[1],'N',N,'skipped (slack 1)',skip,'points with all slacks >=2:',tot,'in saturated simplex',ok,'not found',badl[:3],len(badl))
