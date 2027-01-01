"""For each recorded hard point: exact primitivity on both sides and an exact index-one simplex of common bases.
args: shard shards. Needs cells9.txt. Floating point only proposes the nine bases."""
import json,os,sys,random
from fractions import Fraction as F
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sh,N=int(sys.argv[1]),int(sys.argv[2]); rng=random.Random(5)
R=[s for s in range(512) if bin(s).count("1")==4]; dec=lambda h:[b for i,b in enumerate(R) if int(h,16)>>i&1]
T={l.split()[0]:l.split()[2:] for l in open(os.path.join(here,"cells9.txt"))}
def outside(x,cells):
    y=[sum((x[i] for i in range(9) if S>>i&1),F(0)) for S in range(512)]
    return all(any(y[S]>max(bin(b&S).count("1") for b in dec(h)) for S in range(1,512)) for h in cells)
def solve(B,x):                                             # exact: weights and determinant
    A=[[F(b>>i&1) for b in B]+[x[i]] for i in range(9)]; det=F(1)
    for c in range(9):
        p=next((i for i in range(c,9) if A[i][c]),None)
        if p is None: return None,0
        if p!=c: A[p],A[c]=A[c],A[p]; det=-det
        det*=A[c][c]; A[c]=[v/A[c][c] for v in A[c]]
        for i in range(9):
            if i!=c and A[i][c]: A[i]=[u-A[i][c]*v for u,v in zip(A[i],A[c])]
    return [A[i][9] for i in range(9)],det
n=0
for l in list(open(os.path.join(here,"hardest.txt")))[sh::N]:
    t=l.split(); a,b=t[1],t[2]; p=list(map(int,t[4:13])); x=[F(round(float(v)*10**9),10**9) for v in t[16:25]]
    e=max(range(9),key=lambda i:min(x[i],1-x[i])); x[e]+=4-sum(x)
    assert outside(x,T[a][1:]) and outside([x[p[i]] for i in range(9)],T[b][1:])
    M2={sum(1<<p[i] for i in range(9) if s>>i&1) for s in dec(T[b][0])}; C=[s for s in dec(T[a][0]) if s in M2]; assert len(C)==int(t[14])
    V=np.array([[s>>i&1 for s in C] for i in range(9)],float); xf=np.array([float(v) for v in x])
    from scipy.optimize import linprog
    while True:
        r=linprog([rng.random() for _ in C],A_eq=V,b_eq=xf,method="highs-ds"); J=[j for j in range(len(C)) if r.x[j]>1e-11]
        if len(J)==9 and abs(np.linalg.det(V[:,J]))>.5: break
    done=False; k=0
    inv=np.linalg.inv(V[:,J]); w=inv@xf; det=np.linalg.det(V[:,J])
    while not done:
        c=rng.randrange(len(C)); d=inv@V[:,c]; q=[(w[i]/d[i],i) for i in range(9) if d[i]>1e-7]; th,i=min(q); det*=d[i]; w=w-th*d; w[i]=th; J[i]=c
        row=inv[i]/d[i]; inv=inv-np.outer(d,row); inv[i]=row; k+=1
        if k%50==0: inv=np.linalg.inv(V[:,J]); w=inv@xf; det=np.linalg.det(V[:,J])
        if abs(abs(det)-4)<.01:
            W,D=solve([C[j] for j in J],x); done=abs(D)==4 and min(W)>=0
        assert k<2000000
    n+=1
print(f"shard {sh}/{N}: {n} hard points, all primitive on both sides, each in an index-one simplex")
