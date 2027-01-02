"""Exact checks, standard library only: one coordinate without a saturated split, the tetrahedron, and edge directions."""
import itertools
from fractions import Fraction as F

def solve(cols,b):
    """unique solution of sum x_i cols_i = b for independent columns, else None"""
    n=len(b); k=len(cols); A=[[F(c[i]) for c in cols]+[F(b[i])] for i in range(n)]; r=0
    for j in range(k):
        q=next((i for i in range(r,n) if A[i][j]),None)
        if q is None: return None
        A[r],A[q]=A[q],A[r]; d=A[r][j]; A[r]=[x/d for x in A[r]]
        for i in range(n):
            if i!=r and A[i][j]: f=A[i][j]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        r+=1
    return None if any(A[i][k] for i in range(r,n)) else [A[i][k] for i in range(k)]
def inside(vs,p):
    """p in conv(vs), by Caratheodory"""
    n=len(p); return any((x:=solve([v+(1,) for v in T],tuple(p)+(1,))) is not None and min(x)>=0
                         for k in range(1,min(len(vs),n+1)+1) for T in itertools.combinations(vs,k))
def elim(rows):
    """(rank, product of elementary divisors) by integer row and column operations"""
    A=[list(r) for r in rows if any(r)]; r=0; out=1
    if not A: return 0,1
    n=len(A[0])
    while True:
        nz=[(abs(A[i][j]),i,j) for i in range(r,len(A)) for j in range(r,n) if A[i][j]]
        if not nz: return r,out
        _,i,j=min(nz); A[r],A[i]=A[i],A[r]
        for R in A: R[r],R[j]=R[j],R[r]
        v=A[r][r]; ok=True
        for i in range(r+1,len(A)):
            q=A[i][r]//v; A[i]=[x-q*y for x,y in zip(A[i],A[r])]; ok&=A[i][r]==0
        for j in range(r+1,n):
            q=A[r][j]//v
            for R in A: R[j]-=q*R[r]
            ok&=A[r][j]==0
        if ok: out*=abs(v); r+=1
def faces(V):
    """all nonempty faces of a polytope whose facet normals are in {0,1,-1}, as vertex lists"""
    n=len(V[0]); tight=[]
    for s in itertools.product((-1,0,1),repeat=n):
        h=[sum(a*b for a,b in zip(s,v)) for v in V]; m=max(h); tight.append(frozenset(i for i,x in enumerate(h) if x==m))
    fs=set(tight); new=set(fs)
    while new:
        new={a&b for a in new for b in tight if a&b}-fs; fs|=new
    return [[V[i] for i in f] for f in fs]
def splits(V,p,e):
    """(saturated, not saturated) numbers of pairs of faces with independent directions whose join contains p"""
    V0=[v for v in V if v[e]==0]; V1=[v for v in V if v[e]==1]; good=bad=0; d=lambda f:[[a-b for a,b in zip(v,f[0])] for v in f]
    for f0 in faces(V0):
        for f1 in faces(V1):
            (r0,_),(r1,_)=elim(d(f0)),elim(d(f1)); r,t=elim(d(f0)+d(f1))
            if r<r0+r1 or not inside(f0+f1,p): continue
            sat=t==1; good+=sat; bad+=not sat
    return good,bad
def sets(masks,n): return [tuple(S>>i&1 for i in range(n)) for S in masks]
def idp(V,top):
    n=len(V[0]); sums={tuple([0]*n)}; nor=[s for s in itertools.product((-1,0,1),repeat=n)]; f=[max(sum(a*b for a,b in zip(s,v)) for v in V) for s in nor]
    for k in range(1,top+1):
        sums={tuple(a+b for a,b in zip(x,v)) for x in sums for v in V}
        if {x for x in itertools.product(range(k+1),repeat=n) if all(sum(a*b for a,b in zip(s,x))<=k*c for s,c in zip(nor,f))}!=sums: return False
    return True
if __name__=="__main__":
    D=[0,3,5,6,7,9,10,11,12,13,14]; V=sets(D,4); S=set(D)
    assert all(any(X^(1<<x)^(0 if x==y else 1<<y) in S for y in range(4) if (X^Y)>>y&1) for X in D for Y in D for x in range(4) if (X^Y)>>x&1)
    print("D4 is a delta-matroid, decomposition in degrees 1 to 4:",idp(V,4))
    for p in ((F(45,100),F(32,100),F(33,100),F(27,100)),(F(44,100),F(35,100),F(61,100),F(47,100))):
        print("point",*p,"| (saturated, not) for each coordinate:",*[splits(V,p,e) for e in range(4)])
    T=sets([0,3,5,6],3); h=(F(1,2),)*3; print("tetrahedron decomposition:",idp(T,2),"| splits at the centre:",*[splits(T,h,e) for e in range(3)])
    U=sets([0,3,5,6,7],3); print("with the set 123 added:",idp(U,3),"| splits:",*[splits(U,h,e) for e in range(3)])
