"""Exact linear algebra for the checks in this folder."""
from fractions import Fraction as Fr
def solve(cols,rhs):
    """solution of sum t_i cols_i = rhs for independent columns, or None"""
    n,m=len(rhs),len(cols); A=[[Fr(c[i]) for c in cols]+[Fr(rhs[i])] for i in range(n)]
    for c in range(m):
        p=next((i for i in range(c,n) if A[i][c]!=0),None)
        if p is None: return None
        A[c],A[p]=A[p],A[c]; q=A[c][c]; A[c]=[t/q for t in A[c]]
        for i in range(n):
            if i!=c and A[i][c]!=0: f=A[i][c]; A[i]=[s-f*t for s,t in zip(A[i],A[c])]
    return None if any(A[i][m]!=0 for i in range(m,n)) else [A[i][m] for i in range(m)]
def diagonal(rows):
    """integer column operations bring independent rows to triangular form; the product of the first p entries is the
    index of the lattice of the first p rows in its saturation"""
    A=[list(r) for r in rows]; d=[]
    for i in range(len(A)):
        while True:
            nz=[j for j in range(i,len(A[i])) if A[i][j]]
            if not nz: return None
            p=min(nz,key=lambda j:abs(A[i][j]))
            for R in A: R[i],R[p]=R[p],R[i]
            if len(nz)==1: break
            for j in range(i+1,len(A[i])):
                q=A[i][j]//A[i][i]
                if q:
                    for R in A: R[j]-=q*R[i]
        d.append(abs(A[i][i]))
    return d
def level(rows,w):
    """largest t such that the rows of weight at least t span a non-saturated lattice, 0 if none"""
    o=sorted(range(len(w)),key=lambda i:-w[i]); d=diagonal([rows[i] for i in o])
    return None if d is None else max([w[o[i]] for i in range(len(o)) if d[i]>1],default=Fr(0))
