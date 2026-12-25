"""Exact WUC test of Q=conv(common bases): CEGAR over saturated full-dimensional simplices.
returns ('WUC',k simplices) or ('FAIL',p): p in no saturated simplex (checked by exhaustive enumeration of simplices containing p)"""
import itertools, z3, random
from fractions import Fraction as Fr
import numpy as np
def sat_chart(V):
    """V: list of 0/1 int vectors. Returns integer matrix Y (points in chart Z^d) for lattice Z^E cap lin(V-v0) = Z^d"""
    n=len(V[0]); D=[[a-b for a,b in zip(v,V[0])] for v in V[1:]]
    # integer column-style reduction: find unimodular U (n x n) with D*U = [H|0]
    A=[r[:] for r in D]; U=[[int(i==j) for j in range(n)] for i in range(n)]; c=0; rows=[]
    for r in range(len(A)):
        while True:
            nz=[j for j in range(c,n) if A[r][j]]
            if len(nz)<=1: break
            j0=min(nz,key=lambda j:abs(A[r][j]))
            for j in nz:
                if j!=j0:
                    q=A[r][j]//A[r][j0]
                    for M in (A,U):
                        for x in M: x[j]-=q*x[j0]
        if nz:
            for M in (A,U):
                for x in M: x[c],x[nz[0]]=x[nz[0]],x[c]
            c+=1
        if c==n: break
    d=c    # D*U has zero columns beyond d ; coordinates of w in lin span: first d entries of w*U ; saturated since U unimodular
    f=lambda w:[sum(w[i]*U[i][j] for i in range(n)) for j in range(d)]
    o=f(V[0])
    return d,(lambda w:[a-b for a,b in zip(f(w),o)])
def solve(A,b):
    n=len(A); M=[[Fr(x) for x in r]+[Fr(y)] for r,y in zip(A,b)]
    for c in range(n):
        i=next((i for i in range(c,n) if M[i][c]!=0),None)
        if i is None: return None
        M[c],M[i]=M[i],M[c]; M[c]=[x/M[c][c] for x in M[c]]
        for j in range(n):
            if j!=c and M[j][c]!=0: g=M[j][c]; M[j]=[a-g*b for a,b in zip(M[j],M[c])]
    return [r[-1] for r in M]
def wuc(V,maxit=5000,rng=random.Random(0),cap=3000000):
    d,ch=sat_chart(V); Y=[ch(v) for v in V]; N=len(V)
    if d<=2: return 'WUC',0
    C=np.array([[1]+y for y in Y],float); combs=[]
    from math import comb
    if comb(N,d+1)>cap: return 'big',(N,d)
    it=itertools.combinations(range(N),d+1); good=[]
    while True:
        ch_=list(itertools.islice(it,100000))
        if not ch_: break
        I=np.array(ch_); dt=np.linalg.det(C[I]); good.append(I[np.abs(np.abs(dt)-1)<1e-6])
    good=np.concatenate(good)
    if len(good)==0: return 'FAIL',None
    inv=np.linalg.inv(np.transpose(C[good],(0,2,1))); inv=np.rint(inv)  # unimodular => integer inverse
    assert np.allclose(np.einsum('kij,kjl->kil',inv,np.transpose(C[good],(0,2,1))),np.eye(d+1))
    lam=[z3.Real('l%d'%i) for i in range(N)]; y=[z3.Real('y%d'%i) for i in range(d)]; s=z3.Solver()
    s.add(*[l>=0 for l in lam]); s.add(z3.Sum(lam)==1)
    for j in range(d): s.add(y[j]==z3.Sum([lam[i]*Y[i][j] for i in range(N) if Y[i][j]]+[z3.RealVal(0)]))
    k=0
    while k<maxit:
        if s.check()==z3.unsat: return 'WUC',k
        m=s.model(); q=[1]+[Fr(m.eval(v,model_completion=True).as_fraction()) for v in y]
        b=inv@np.array([float(x) for x in q]); cand=np.where(b.min(1)>-1e-9)[0]; best=None; found=None
        for c in cand:
            w=[sum(int(inv[c][i][j])*q[j] for j in range(d+1)) for i in range(d+1)]
            if min(w)>=0:
                if best is None or min(w)>best: best=min(w); found=c
        if found is None:
            lamv=[Fr(m.eval(l,model_completion=True).as_fraction()) for l in lam]
            return 'FAIL',[sum(l*v[i] for l,v in zip(lamv,V)) for i in range(len(V[0]))]
        R=inv[found]; s.add(z3.Or([z3.Sum([int(R[i][j])*y[j-1] for j in range(1,d+1) if R[i][j]]+[z3.RealVal(int(R[i][0]))])<0 for i in range(d+1)])); k+=1
    return 'maxit',k
if __name__=='__main__':
    K4=[c for c in itertools.combinations(range(6),3) if c not in ((0,1,2),(0,4,5),(1,3,5),(2,3,4))]
    prs=[{0,3},{1,4},{2,5}]; f=lambda B:[[int(i in b) for i in range(6)] for b in B]
    print('control K4 x pairs',wuc(f([b for b in K4 if all(len(set(b)&q)==1 for q in prs)])))
    print('U36 x pairs',wuc(f([b for b in itertools.combinations(range(6),3) if all(len(set(b)&q)==1 for q in prs)])))
    ag=[c for c in itertools.combinations([2,4,5,6,7,8],3) if c not in ((2,4,6),(2,5,8),(6,7,8))]
    for name,X in (('none',[]),):
        print('AG|6 x U36',wuc([[int(i in b) for i in (2,4,5,6,7,8)] for b in ag]))
