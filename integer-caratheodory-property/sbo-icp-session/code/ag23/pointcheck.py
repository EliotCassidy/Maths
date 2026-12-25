"""Independent sampled cross-check of 'WUC-PROVED' (numpy + exact Fractions; no code shared with peel.cpp).
For random p in B(M1) cap B(M2): random-pivot search for an affinely independent set of common bases, containing p, whose homogenized
lattice is saturated (gcd of maximal minors via integer row reduction = 1); the final simplex is verified exactly."""
import sys,random,numpy as np
from fractions import Fraction as F
def hnf_index(rows):  # rows independent integer vectors: index of their lattice in its saturation = product of Smith factors = gcd of maximal minors
    A=[r[:] for r in rows]; idx=1; m=len(A[0]); row=0
    # Smith-like diagonalisation
    M=A; r0=0
    while r0<len(M):
        best=None
        for i in range(r0,len(M)):
            for j in range(r0,m):
                if M[i][j] and (best is None or abs(M[i][j])<abs(M[best[0]][best[1]])): best=(i,j)
        if best is None: return 0
        i,j=best; M[r0],M[i]=M[i],M[r0]
        for x in M: x[r0],x[j]=x[j],x[r0]
        while True:
            done=True
            for i in range(r0+1,len(M)):
                q=M[i][r0]//M[r0][r0]
                if q: M[i]=[a-q*b for a,b in zip(M[i],M[r0])]
                if M[i][r0]: M[r0],M[i]=M[i],M[r0]; done=False
            for j in range(r0+1,m):
                q=M[r0][j]//M[r0][r0]
                if q:
                    for x in M: x[j]-=q*x[r0]
                if M[r0][j]:
                    for x in M: x[r0],x[j]=x[j],x[r0]
                    done=False
            if done: break
        idx*=abs(M[r0][r0]); r0+=1
    return idx
def solve(cols,b):   # exact solve of sum l_i cols_i = b (overdetermined, independent columns)
    n=len(cols); R=[[F(c[k]) for c in cols]+[F(b[k])] for k in range(len(b))]; r=0
    for c in range(n):
        i=next((i for i in range(r,len(R)) if R[i][c]!=0),None)
        if i is None: return None
        R[r],R[i]=R[i],R[r]; R[r]=[x/R[r][c] for x in R[r]]
        for j in range(len(R)):
            if j!=r and R[j][c]!=0: g=R[j][c]; R[j]=[a-g*x for a,x in zip(R[j],R[r])]
        r+=1
    if any(R[i][n]!=0 for i in range(r,len(R))): return None
    return [R[i][n] for i in range(n)]
def test(n,A,B,rng,npts,maxit=4000):
    C=[b for b in A if b in set(B)]; V=np.array([[1]+[b>>x&1 for x in range(n)] for b in C]); D=np.linalg.matrix_rank(V); bad=0; st=[]
    # integral coordinates: choose D columns that give rank D
    cols=[]; 
    for j in range(n+1):
        if np.linalg.matrix_rank(V[:,cols+[j]])==len(cols)+1: cols.append(j)
    W=V[:,cols].astype(float)
    for _ in range(npts):
        k=rng.randint(max(2,D-1),min(len(C),D+6)); s=rng.sample(range(len(C)),k); w=[rng.choice([1,2,3,5,8,13,30]) for _ in s]; p=[F(int(sum(a*V[i][x] for a,i in zip(w,s))),sum(w)) for x in range(n+1)]
        # start: independent subset containing p by exact Caratheodory in floats
        from scipy.optimize import linprog
        c=np.array([rng.random() for _ in C]); res=linprog(c,A_eq=W.T,b_eq=np.array([float(p[j]) for j in cols]),method='highs-ds'); x=res.x; I=[i for i in range(len(C)) if x[i]>1e-9]
        for i in rng.sample(range(len(C)),len(C)):
            if len(I)==D: break
            if i not in I and np.linalg.matrix_rank(W[I+[i]])==len(I)+1: I.append(i)
        ok=False; b=np.array([float(p[j]) for j in cols])
        for it in range(maxit):
            if hnf_index([list(map(int,V[i])) for i in I])==1:
                l=solve([list(map(int,V[i])) for i in I],p)
                if l is not None and min(l)>=0: ok=True; break
            Bi=np.linalg.inv(W[I].T); l=Bi@b; j=rng.randrange(len(C))
            if j in I: continue
            a=Bi@W[j]; q=[(max(l[t],0)/a[t],rng.random(),t) for t in range(D) if a[t]>1e-9]
            if q: I[min(q)[2]]=j
        bad+=not ok; st.append(it)
    return len(C),int(D)-1,bad,max(st)
if __name__=='__main__':
    npts=int(sys.argv[1]); step=int(sys.argv[2]); rng=random.Random(5); tot=0; B=0
    for i,L in enumerate(sys.stdin):
        if i%step: continue
        a=list(map(int,L.split())); n=a[0]; k=a[1]; r=test(n,a[2:2+k],a[3+k:],rng,npts); tot+=npts; B+=r[2]; print(i,'n',n,'(common bases, dim, uncovered points, max pivots)',r,flush=True)
    print('points',tot,'uncovered',B)
