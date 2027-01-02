"""Floating-point test for saturated splits of decomposable delta-matroids. args: seed secs sizes. Sampling only."""
import sys,random,itertools,numpy as np,time
from scipy.optimize import linprog
rng=random.Random(int(sys.argv[1])); secs=float(sys.argv[2]); ns=[int(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else [5]
def det(A,p):
    A=[r[:] for r in A]; n=len(A); d=1
    for i in range(n):
        q=next((k for k in range(i,n) if A[k][i]%p),None)
        if q is None: return 0
        if q!=i: A[i],A[q]=A[q],A[i]; d=-d
        d=d*A[i][i]%p; inv=pow(A[i][i],-1,p)
        for k in range(i+1,n):
            f=A[k][i]*inv%p; A[k]=[(x-f*y)%p for x,y in zip(A[k],A[i])]
    return d%p
def rand(n):
    p=rng.choice((2,2,3,3,5,7,101)); q=rng.uniform(.3,.95); l=rng.choice((0,0,.15,.4))
    A=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            if rng.random()<q: A[i][j]=A[j][i]=rng.randint(1,p-1)
        if rng.random()<l: A[i][i]=rng.randint(1,p-1)
    F=[S for S in range(1<<n) if det([[A[i][j] for j in range(n) if S>>j&1] for i in range(n) if S>>i&1],p)]
    return (p,A),F
def support(F,n):
    V=np.array([[S>>i&1 for i in range(n)] for S in F]); sg=SG[n]; return V,(sg@V.T).max(1)
SG={n:np.array([s for s in itertools.product((-1,0,1),repeat=n) if any(s)]) for n in range(1,9)}
def idp2(V,f,n):
    have={tuple(a+b) for a in V for b in V}
    X=np.array(list(itertools.product((0,1,2),repeat=n))); ok=(SG[n]@X.T<=2*f[:,None]).all(0)
    return all(tuple(x) in have for x in X[ok])
def index(rows):
    """order of torsion = product of elementary divisors; rows integer vectors"""
    A=[list(map(int,r)) for r in rows if any(r)]
    if not A: return 1
    n=len(A[0]); out=1; c=0; r=0
    # smith-like diagonalisation
    while True:
        nz=[(abs(A[i][j]),i,j) for i in range(r,len(A)) for j in range(r,n) if A[i][j]]
        if not nz: return out
        _,i,j=min(nz); A[r],A[i]=A[i],A[r]
        for R in A: R[r],R[j]=R[j],R[r]
        piv=A[r][r]; clean=True
        for i in range(r+1,len(A)):
            q=A[i][r]//piv
            if q: A[i]=[x-q*y for x,y in zip(A[i],A[r])]
            if A[i][r]: clean=False
        for j in range(r+1,n):
            q=A[r][j]//piv
            if q:
                for R in A: R[j]-=q*R[r]
            if A[r][j]: clean=False
        if clean: out*=abs(piv); r+=1
        if r==min(len(A),n): return out
def face(V,f,p,sg):
    t=np.abs(sg@p-f)<1e-7; return V[(np.abs((sg[t]@V.T)-f[t][:,None])<1e-9).all(0)] if t.any() else V
def split(V,n,p,e,tries):
    """number of LPs until a saturated vertex; None if not found"""
    oth=[i for i in range(n) if i!=e]; c1=V[:,e]==1; V0,V1=V[~c1][:,oth],V[c1][:,oth]; sg=SG[n-1]
    f0=(sg@V0.T).max(1); f1=(sg@V1.T).max(1); A=np.vstack([V.T,np.ones(len(V))]); b=np.append(p,1); idx=[]
    for t in range(tries):
        l=np.array([rng.gauss(0,1) for _ in oth]); c=(V[:,oth]@l)*c1
        r=linprog(c,A_eq=A,b_eq=b,method='highs-ds')
        if r.status: return None,idx
        x=r.x; p1=(x[c1]@V1)/p[e]; p0=(x[~c1]@V0)/(1-p[e])
        F0=face(V0,f0,p0,sg); F1=face(V1,f1,p1,sg)
        k=index(list(F0-F0[0])+list(F1-F1[0])); idx.append(k)
        if k==1: return t+1,idx
    return None,idx
if __name__=="__main__":
    t0=time.time(); st=dict(dm=0,idp=0,pts=0,firstbad=0,efail=0,fail=0)
    while time.time()-t0<secs:
        n=rng.choice(ns); M,F=rand(n); st['dm']+=1
        if len(F)<n+2: continue
        V,f=support(F,n)
        if np.linalg.matrix_rank(V-V[0])<n or not idp2(V,f,n): continue
        st['idp']+=1
        for _ in range(6):
            k=rng.choice((n+1,n+1,len(F),n//2+2)); B=rng.sample(range(len(F)),min(k,len(F))); w=np.array([rng.random()**rng.choice((.3,1,3))+.01 for _ in B]); w/=w.sum(); p=w@V[B]
            E=[e for e in range(n) if 1e-6<p[e]<1-1e-6]
            if not E: continue
            st['pts']+=1; good=0
            for e in E:
                t,i=split(V,n,p,e,25); st['firstbad']+= i[0]>1 if i else 0
                if t: good+=1
                else: st['efail']+=1
            if not good: st['fail']+=1; print('FAIL',n,M,p.tolist(),flush=True)
    print(ns,st)
