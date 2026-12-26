# The argument for Corollary I6 uses only: 0/1 vertices, and "integral points of dQ are sums of d vertices" (IDP). Test of its reach on the 10-vertex binary polytope of
# ../../../higher/binary_obstruction.py (Bruns-Gubeladze-Henk-Martin-Weismantel cone in 0/1 coordinates). Own code.
# (1) IDP: every integral point of dP for d<=5 is a sum of d vertices (dim 5, so d<=4 already implies all d). (2) for each N: integral points of NP with no saturated simplex.
import itertools
from fractions import Fraction as F
import numpy as np
V=[tuple([1]+[(i>>j)&1 for j in range(5)]) for i in (0,4,7,9,10,15,18,19,21,25)]
def det(M):
    M=[list(map(F,r)) for r in M]; d=F(1)
    for c in range(len(M)):
        p=next((i for i in range(c,len(M)) if M[i][c]),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,len(M)): f=M[i][c]/M[c][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return d
# full simplices: adjugate gives exact barycentric coordinates
B=[]; 
for c in itertools.combinations(range(10),6):
    A=np.array([V[i] for i in c]).T; d=int(det(A.tolist()))
    if d: adj=np.rint(np.linalg.inv(A)*d).astype(int); assert (adj@A==d*np.eye(6,dtype=int)).all(); B.append((d,adj))
print('full simplices',len(B),'unimodular',sum(abs(d)==1 for d,_ in B))
G=lambda N: np.array([(N,)+t for t in itertools.product(range(N+1),repeat=5)]).T
def inP(X,uni):
    r=np.zeros(X.shape[1],bool)
    for d,a in B:
        if uni and abs(d)!=1: continue
        r|=((a@X)*(1 if d>0 else -1)>=0).all(0)
    return r
sums={(0,)*6}
for N in range(1,6):
    sums={tuple(a+b for a,b in zip(s,v)) for s in sums for v in V}; X=G(N); L={tuple(x) for x in X[:,inP(X,False)].T.tolist()}; print('degree',N,'lattice points',len(L),'all sums of vertices:',L==sums)
for N in range(6,21):
    if N<=12: X=G(N)
    else: # only test the known target and its permutations of data: too many points otherwise
        if N!=20: continue
        X=np.array([[20,12,11,8,8,8]]).T
    i=inP(X,False); u=inP(X,True); print('degree',N,'points tested',int(i.sum()),'without a unimodular simplex',int((i&~u).sum()),flush=True)
# (3) the degree-10 point: ALL affinely independent vertex sets (any dimension) containing p in their hull, with exact weights and lattice index
from splitlat_min import index_of
X=G(10); w=X[:,inP(X,False)&~inP(X,True)].T.tolist()[0]; print('degree-10 point w =',w[1:])
def solve(S):
    M=[[F(V[i][r]) for i in S]+[F(w[r])] for r in range(6)]; k=len(S); r=0
    for c in range(k):
        p=next((i for i in range(r,6) if M[i][c]),None)
        if p is None: return None
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[a/q for a in M[r]]
        for i in range(6):
            if i!=r and M[i][c]: f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return None if any(M[i][k] for i in range(k,6)) else [M[i][k] for i in range(k)]
n=0; res=[]
for k in range(1,7):
    for S in itertools.combinations(range(10),k):
        x=solve(S)
        if x and min(x)>=0: n+=1; res.append((index_of([list(V[i]) for i in S]),k,all(a.denominator==1 for a in x)))
print('independent vertex sets containing p',n,'; with index 1:',sum(i==1 for i,_,_ in res),'; with integral weights (ICP):',sum(z for _,_,z in res),'; indices',sorted({i for i,_,_ in res}))
