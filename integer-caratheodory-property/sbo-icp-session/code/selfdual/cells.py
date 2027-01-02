"""Exact checks for the theorem on cells. Input cells_in.txt: n;coordinate;c;F0;F1;pairs (sets as bit masks)."""
import itertools, math, random, sys
from collections import Counter
from fractions import Fraction as F
from multiprocessing import Pool
from exact import solve, sets
from swaps import det, swaps

def hom(X,n): return tuple([X>>i&1 for i in range(n)]+[1])
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def reduce(M):
    """integer row echelon form; returns rank and the product of pivots, the index of the span in Z^k if the rank is full"""
    M=[list(r) for r in M if any(r)]; r=0; k=len(M[0]) if M else 0; d=1
    for c in range(k):
        while True:
            nz=[i for i in range(r,len(M)) if M[i][c]]
            if not nz: break
            q=min(nz,key=lambda i:abs(M[i][c])); M[r],M[q]=M[q],M[r]
            if len(nz)==1: break
            for i in range(r+1,len(M)):
                f=M[i][c]//M[r][c]
                if f: M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        if r<len(M) and M[r][c]: d*=abs(M[r][c]); r+=1
    return r,d
def facets(n,e,V0,V1):
    """facets from the lemma: twice the functional that is primitive on the lattice of the cell, with its kind"""
    V=V0+V1; out={}
    for a in itertools.product((0,1,-1),repeat=n-1):
        a=list(a); a.insert(e,0); c0=min(dot(a,v) for v in V0); c1=min(dot(a,v) for v in V1)
        h=a+[-c0]; h[e]=c0-c1; val=[dot(h,v) for v in V]
        if not any(val): continue
        Z=[v for v,x in zip(V,val) if x==0]
        if len(Z)<n or reduce(Z)[0]<n: continue
        g=math.gcd(*val); assert g in (1,2)
        out[tuple(x//g for x in val)]=("AB"[g-1],[x*2//g for x in h])
    return V,out
def brute(V,n):
    out=set()
    for I in itertools.combinations(V,n):
        h=[(-1)**j*int(det([v[:j]+v[j+1:] for v in I])) for j in range(n+1)]
        if not any(h): continue
        val=[dot(h,v) for v in V]
        if all(x>=0 for x in val) or all(x<=0 for x in val): g=math.gcd(*val); out.add(tuple(abs(x)//g for x in val))
    return out
def corners(hs,ht,hp):
    """corners with x,y>=0 of {x s+y t<=p}"""
    L=[(F(s),F(t),q) for s,t,q in zip(hs,ht,hp)]; out=[]
    ok=lambda x,y:x>=0 and y>=0 and all(s*x+t*y<=q for s,t,q in L)
    for s,t,q in L:
        if s>0 and ok(q/s,F(0)): out.append((q/s,F(0)))
        if t>0 and ok(F(0),q/t): out.append((F(0),q/t))
    for (s,t,q),(u,v,w) in itertools.combinations(L,2):
        d=s*v-t*u
        if d:
            x,y=(q*v-t*w)/d,(s*w-q*u)/d
            if x>0 and y>0 and ok(x,y): out.append((x,y))
    return set(out)
def job(line):
    a=line.split(';'); n,e,c=map(int,a[:3]); V0,V1=([hom(int(x),n) for x in s.split()] for s in a[3:5]); g=[hom(int(x),n) for x in a[5].split()]
    V,fa=facets(n,e,V0,V1); rng=random.Random(line); cmp=None
    if len(V)<=9: cmp=brute(V,n)==set(fa)
    small=hyp=False; pts=good=0
    for g0,g1 in zip(g[::2],g[1::2]):
        K=[(k,dot(h,g0),dot(h,g1)) for k,h in fa.values()]
        if any(k=="B" and s%2==0 for k,s,t in K): g0,g1=g1,g0; K=[(k,t,s) for k,s,t in K]
        sm=c==1 and all(abs(s)<=2 and abs(t)<=2 for k,s,t in K); small|=sm
        if not(sm and all(s+t==(0 if k=="A" else 1) for k,s,t in K)) : continue
        hyp=True
        for _ in range(3):
            w=[F(rng.randint(1,10**6)**2) for _ in V]; p=[dot(w,[v[i] for v in V]) for i in range(n+1)]; hp=[dot(h,p) for k,h in fa.values()]; pts+=1; found=False
            for x,y in corners([s for _,s,_ in K],[t for _,_,t in K],hp):
                r=[q-x*s-y*t for q,(_,s,t) in zip(hp,K)]; assert min(r)>=0
                zero=[i for i,z in enumerate(r) if z==0]; face=[v for j,v in enumerate(V) if all(list(fa)[i][j]==0 for i in zero)]
                new=([g0] if x else [])+([g1] if y else [])
                R,d=reduce(new+face); assert R==n+1
                if d==1: found=True
            good+=found
    return cmp,c,small,hyp,pts,good
if __name__=="__main__":
    L=open("cells_in.txt").read().split("\n")[:-1]
    with Pool(4) as P: R=P.map(job,L,chunksize=5)
    print("cells",len(R),"| index two",sum(r[1]==1 for r in R)); print("facet lemma against brute force:",dict(Counter(r[0] for r in R if r[0] is not None)))
    print("cells of index two with a pair of heights at most one",sum(r[2] for r in R),"| all hypotheses of the theorem",sum(r[3] for r in R)); print("points",sum(r[4] for r in R),"| with a corner of index one",sum(r[5] for r in R))
    E=[[int(x) for x in l.split()] for l in open("swapfail.txt")]; T=[hom(x,6) for x in E[1]]
    I=next(I for k in (2,4,6) for I in itertools.combinations(range(7),k) if all(sum(T[i][j] for i in I)%2==0 for j in range(7)))
    print("two-swap failure on six elements: half-sum of",len(I),"vertices"); q=[sum(T[i][j] for i in I)//2 for j in range(7)]; H=[hom(x,6) for x in E[0]]
    for b in H:
        d=tuple(x-y for x,y in zip(q,b)); co=solve(T,b)
        if d in H and co[I[0]].denominator==2: print("  decomposition with coordinates",*co)
