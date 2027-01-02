import sys,itertools,numpy as np,random
from collections import Counter
from multiprocessing import Pool
from fractions import Fraction as Fr
def parse(l):
    a=l.strip().split(';'); n,e,c=map(int,a[:3]); F=[list(map(int,x.split())) for x in a[3:5]]; g=list(map(int,a[5].split())); return n,e,c,F[0],F[1],list(zip(g[::2],g[1::2]))
def hom(X,n): return [X>>i&1 for i in range(n)]+[1]
def facets(n,e,F0,F1):
    """functionals a.x-c0(1-x_e)-c1 x_e with a in {0,1,-1}; returns (2h primitive on the sublattice) as integer vectors times 2"""
    A=np.array([hom(X,n) for X in F0]); B=np.array([hom(X,n) for X in F1]); V=np.vstack([A,B]); out={}
    dif=np.vstack([A-A[0],B-B[0]])
    for a in itertools.product((0,1,-1),repeat=n-1):
        a=list(a); a.insert(e,0); a=np.array(a+[0]); va,vb=A@a,B@a; c0,c1=va.min(),vb.min()
        h=a.copy(); h[n]-=c0; h[e]-=c1-c0; v=V@h
        if not v.any(): continue
        Z=V[v==0]
        if len(Z)<n or np.linalg.matrix_rank(Z)<n: continue
        g=np.gcd.reduce(v); typ='B' if g==2 else 'A'; assert g in(1,2),g
        k=tuple(np.array(h)*(2//g)); out[tuple(v//g)]=(typ,k)
    return V,out
def brute(V,n):
    out=set()
    for I in itertools.combinations(range(len(V)),n):
        M=V[list(I)]
        if np.linalg.matrix_rank(M)<n: continue
        h=np.array([round(float(x)) for x in [(-1)**j*np.linalg.det(np.delete(M,j,1)) for j in range(n+1)]]); v=V@h
        if (v>=0).all() or (v<=0).all(): v=abs(v); out.add(tuple(v//np.gcd.reduce(v)))
    return out
def job(l):
    n,e,c,F0,F1,P=parse(l); V,fa=facets(n,e,F0,F1); ok=None
    if n<=6 and len(V)<=11: ok= brute(V,n)==set(fa)
    best=None
    for g0,g1 in P:
        x,y=np.array(hom(g0,n)),np.array(hom(g1,n)); R=[]
        for t,k in fa.values():
            s,u=int(np.dot(k,x)),int(np.dot(k,y)); R.append((t,s,u))
        if any(t=='B' and s%2==0 for t,s,u in R): R=[(t,u,s) for t,s,u in R]   # b is the base off the sublattice
        A=max([max(abs(s),abs(u)) for t,s,u in R if t=='A'],default=0); Bm=max([max(abs(s),abs(u)) for t,s,u in R if t=='B'],default=0)
        q=max([s+u for t,s,u in R if t=='A'],default=0)
        z=(max(A,Bm),A,Bm,q); best=z if best is None or z<best else best
    return ok,best,c,l
if __name__=="__main__":
    L=open(sys.argv[1]).read().split('\n')[:-1][:int(sys.argv[2])]
    with Pool(4) as p: R=p.map(job,L,chunksize=10)
    print(sys.argv[1],len(R),"facet lemma vs brute",Counter(r[0] for r in R)); print(" doubled heights (max, A, B, A on q) best pair:",sorted(Counter(r[1] for r in R).items()))
    for r in [r for r in R if r[1][0]>2][:2]: print(r[3],r[1])
