"""own basic tools: all flats of both matroids, slack tables, exact LC_f / LC / T point tests (integers)."""
import numpy as np, itertools
from fractions import Fraction as F
from math import gcd,lcm
pc=lambda x: bin(x).count('1')
def rankfn(B,n):
    N=1<<n; S=np.arange(N); P=np.array([pc(i) for i in range(N)]); r=np.zeros(N,int)
    for b in B: r=np.maximum(r,P[S&b])
    return r
def system(n,M1,M2):
    """Q common bases; H[b,g] slacks; A,c with slack g(p)=A p + c (c scaled by k); names"""
    Q=sorted(set(M1)&set(M2)); X=np.array([[b>>i&1 for i in range(n)] for b in Q]); A=[];c=[];nm=[]
    for i in range(n): A.append([int(j==i) for j in range(n)]); c.append(0); nm.append(('x',i))
    for t,M in ((1,M1),(2,M2)):
        r=rankfn(M,n)
        for S in range(1,(1<<n)-1):
            if r[S]<r[-1] and all(S>>x&1 or r[S|1<<x]>r[S] for x in range(n)):
                A.append([-(S>>j&1) for j in range(n)]); c.append(int(r[S])); nm.append((t,tuple(j for j in range(n) if S>>j&1)))
    A=np.array(A); c=np.array(c); return Q,X@A.T+c,A,c,nm
def windows(H,s,m,f=None):
    """H bases x ineq, integer slacks s, level m (integers, same scale). Returns (single index or None, best odd triple or None) , exact."""
    K=(H[:,s==0]==0).all(1)
    if f is not None: K&=H[:,f]==1
    I=np.where(K)[0]; h=H[I]
    if not len(I): return None,None
    ok=(h*m<=s).all(1)
    if ok.any(): return int(I[np.where(ok)[0][0]]),None
    cr=[g for g in range(H.shape[1]) if s[g]>0 and h[:,g].max()>=2]
    for g in cr:
        b,lam=divmod(int(s[g]),m)
        if lam==0 or b<1: continue
        V=np.where(h[:,g]==b)[0]; U=np.where(h[:,g]==b+1)[0]
        for v in V:
            good=(lam*h[U]+(m-lam)*h[v]<=s).all(1)
            if good.any(): return None,(int(I[U[np.where(good)[0][0]]]),int(I[v]),g,F(lam,m))
    return None,None
def parse(l):
    l=l.split('|')[1] if '|' in l else l
    a,_,p=l.partition(' p '); a=list(map(int,a.split())); n=a[0];k=a[1]; M1=a[2:2+k]; a=a[2+k:]; M2=a[1:1+a[0]]; return n,M1,M2,[float(x) for x in p.split()]
if __name__=='__main__':
    K4=[b for b in range(64) if pc(b)==3 and b not in (7,49,42,28)]; O=[sum(1<<i for i in c) for c in itertools.product((0,3),(1,4),(2,5))]
    Q,H,A,c,nm=system(6,K4,O); s=A@np.ones(6,int)+2*c; print('control M(K4):',windows(H,s,1),[windows(H,s,1,f) for f in range(6)])
