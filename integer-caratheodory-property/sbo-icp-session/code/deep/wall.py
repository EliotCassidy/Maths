"""Exact test of the two-base wall rule (Theorem 7). SciPy only proposes supports; everything kept is checked in fractions.
For a literal f with the least value s, and bases u,v with f=1, the remainders q(t) move along a segment in the facet f=0.
Follow q(t) through one saturated simplex of that facet, up to a vertex w that leaves it with coefficient c."""
import json,sys,random
from fractions import Fraction as F
from math import gcd
import numpy as np
from scipy.optimize import linprog
from common import ND,common
def solve(cols,b):
    """unique solution of sum x_i cols_i = b, or None"""
    m=len(b); k=len(cols); A=[[F(cols[j][i]) for j in range(k)]+[F(b[i])] for i in range(m)]; r=0
    for c in range(k):
        q=next((i for i in range(r,m) if A[i][c]),None)
        if q is None: return None
        A[r],A[q]=A[q],A[r]; z=A[r][c]; A[r]=[a/z for a in A[r]]
        for i in range(m):
            if i!=r and A[i][c]: z=A[i][c]; A[i]=[a-z*e for a,e in zip(A[i],A[r])]
        r+=1
    return None if any(A[i][k] for i in range(r,m)) else [A[i][k] for i in range(k)]
def index(cols):
    """index of the lattice spanned in its saturation (0 if dependent)"""
    A=[list(c) for c in cols]; d=1; m=len(A[0])
    for r in range(len(A)):            # Smith form by row and column steps
        while True:
            e=[(abs(A[i][j]),i,j) for i in range(r,len(A)) for j in range(r,m) if A[i][j]]
            if not e: return 0
            _,i,j=min(e); A[r],A[i]=A[i],A[r]
            for R in A: R[r],R[j]=R[j],R[r]
            z=A[r][r]
            for i in range(r+1,len(A)): y=A[i][r]//z; A[i]=[a-y*b for a,b in zip(A[i],A[r])]
            for j in range(r+1,m):
                y=A[r][j]//z
                for R in A: R[j]-=y*R[r]
            if all(A[i][r]==0 for i in range(r+1,len(A))) and all(A[r][j]==0 for j in range(r+1,m)): break
        d*=abs(A[r][r])
    return d
def support(V,y,rng):
    """weights of a vertex solution for the homogeneous point y"""
    A=np.array(V,float).T; z=linprog([rng.random() for _ in V],A_eq=A,b_eq=[float(a) for a in y],method='highs-ds')
    if z.x is None: return None
    S=[i for i in range(len(V)) if z.x[i]>1e-9]; w=solve([V[i] for i in S],y) if S else None
    return None if w is None or min(w)<=0 else dict(zip(S,w))
def run(a):
    d,seed=a; rng=random.Random(seed); m=len(d['w']); H=[v+(1,) for v in common(d['names'],d['var'],m)]; p=[F(x,d['D']) for x in d['w']]+[F(1)]
    s,e,b=min((min(p[e],1-p[e]),e,int(p[e]<=1-p[e])) for e in range(m) if 0<p[e]<1)
    U=[v for v in H if v[e]==b]; W=[v for v in H if v[e]!=b]; c=dict(walls=0,unit=0,inner=0,covered=0)
    for _ in range(d.get('tries',40)):
        u,v=rng.sample(U,2); t=F(rng.randrange(1,60),60); dr=[x-y for x,y in zip(u,v)]
        q=[x-s*(t*y+(1-t)*z) for x,y,z in zip(p,u,v)]; S=support(W,q,rng)
        if not S: continue
        ss=list(S); cf=solve([W[i] for i in ss],dr)
        if cf is None or index([W[i] for i in ss])!=1: continue
        # q(t+h)=q-s*h*dr : weight w_i - s*h*c_i
        for sg in (1,-1):
            lim=(1-t) if sg==1 else t; hit=min(((S[i]/(s*abs(x)),k) for k,(i,x) in enumerate(zip(ss,cf)) if x*sg>0),default=(F(9),0))
            if hit[0]>=lim:                                   # one base is enough
                c['covered']=1; continue
            h,k=hit; h*=sg; T=[W[i] for j,i in enumerate(ss) if j!=k]; wt=[S[i]-s*h*x for i,x in zip(ss,cf)]; assert wt[k]==0 and min(wt)>=0
            a,b2=s*(t+h),s*(1-t-h); new=[a,b2]+[x for j,x in enumerate(wt) if j!=k]; C=[u,v]+T
            assert a>0 and b2>0 and all(sum(x*z[i] for x,z in zip(new,C))==p[i] for i in range(m+1))
            assert index(C)==abs(cf[k]) and cf[k].denominator==1   # Theorem 7
            c['walls']+=1
            if abs(cf[k])==1:
                c['unit']+=1; c['covered']=1
                c['inner']+=support(W,[x-s*(h+F(sg,10**6))*y for x,y in zip(q,dr)],rng) is not None
    return c
if __name__=='__main__':
    from multiprocessing import Pool
    L=[json.loads(l) for l in open(sys.argv[1])]; assert index([(1,1,0,1),(1,0,1,1),(0,1,1,1),(0,0,0,1)])==2
    with Pool(4) as P: R=P.map(run,[(d,i) for i,d in enumerate(L)],chunksize=1)
    t={k:sum(r[k] for r in R) for k in R[0]}; print(sys.argv[1],'points',len(R),t)
