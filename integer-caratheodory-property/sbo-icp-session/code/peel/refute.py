"""Independent exact check (integers/Fractions, every subset instead of every flat, no code shared with ann*.cpp / pt.py) of the
refutation of Conjecture Peel.  P7 at (3/7)^7 has no Rule 1' base; T8 at w/36 has Rule 1' amounts > 5/14 only and no two-base window for its
unique minimal bit; the direct sum (n=15, r=7) violates Rule 1' and Rule 2.  Then WUC is confirmed at the point by an explicit saturated simplex.
usage: refute.py [which]   which = nongammoid (default: both sides of P7 are non-gammoids) | gammoid (all four matroids gammoids)"""
import sys, os, itertools, random
from fractions import Fraction as F
from math import gcd
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/..',H+'/../verify_ssproof']
from sbo_strict import is_matroid, is_sbo
import numpy as np
trip=lambda t:[sum(1<<int(c) for c in x) for x in t.split()]
def lines(n,L): return [b for b in range(1<<n) if bin(b).count('1')==3 and not any(b&~l==0 for l in L)]
P7={'nongammoid':(lines(7,trip('012 034 135 236 456')),lines(7,trip('013 245 236 146 056'))),
    'gammoid':(lines(7,trip('012 034 135')),lines(7,trip('245 236 146 056')))}
T8A=[15,27,29,30,39,43,51,53,54,57,58,71,75,78,83,85,86,89,92,99,102,106,113,114,116,120,139,141,153,154,156,163,165,169,177,178,180,184,195,197,201,202,204,209,210,212,216,225,226,228,232,240]
T8B=[15,27,30,39,46,51,54,58,75,77,89,90,92,99,101,106,108,113,114,116,120,135,141,142,147,150,153,154,156,165,166,172,177,178,180,184,195,197,201,202,204,209,210,212,216,225,226,228,232,240]
W8,K8=[19,19,19,20,16,20,15,16],36
def ineqs(n,B1,B2,w,k):
    """all inequalities x_e>=0 and rank(S)-x(S)>=0 for EVERY nonempty S and both matroids: arrays (slack at p times k) and, per common base, slack"""
    N=1<<n; S=np.arange(N); pc=np.zeros(N,dtype=np.int64)
    for i in range(n): pc+=S>>i&1
    wt=np.zeros(N,dtype=np.int64)
    for i in range(n): wt+=(S>>i&1)*w[i]
    Q=sorted(set(B1)&set(B2)); sl=[np.array(w)]; H=[np.array([[b>>i&1 for i in range(n)] for b in Q])]; rk=[]
    for B in (B1,B2):
        r=np.zeros(N,dtype=np.int64)
        for b in B: r=np.maximum(r,pc[S&b])
        rk.append(r); sl.append((r*k-wt)[1:]); H.append(np.array([(r-pc[S&b])[1:] for b in Q]))
    return Q,np.concatenate(sl),np.concatenate(H,axis=1),rk
def rule1p(Q,sl,H):
    """list of (base, amount*k): g with slack 1 at v, g(p)>0 and h(p)>=h(v)g(p) for all h; also returns max over v of lambda*(v)*k"""
    out=[]; best=F(0)
    for b,h in zip(Q,H):
        if (h[sl==0]>0).any(): continue            # v not in the minimal face
        one=sl[h==1]; g=int(one.min()); hh=h[h>=1]; ss=sl[h>=1]
        lam=min(F(int(s),int(x)) for x in np.unique(hh) for s in [ss[hh==x].min()]); best=max(best,lam)
        if g>0 and (sl>=h*g).all(): out.append((b,g))
    return out,best
def bits(n,Q,sl,H,rk,w,k):
    """m*k and all functionals attaining it: elements e (included) and rank-one flats K (omitted)"""
    c=[('x',1<<e,w[e]) for e in range(n) if w[e]>0]
    for r in rk:
        for S in range(1,1<<n):
            if r[S]==1 and all(S>>x&1 or r[S|1<<x]==2 for x in range(n)):
                t=k-sum(w[i] for i in range(n) if S>>i&1)
                if t>0: c.append(('c',S,t))
    m=min(t for *_,t in c); return m,sorted({(a,S) for a,S,t in c if t==m})
def windows(Q,sl,H,f,m):
    """all pairs of eligible bases (f=1, minimal face) for which some real l in [0,m] satisfies l h(u)+(m-l)h(v)<=h(p) for all h"""
    ty,S=f; E=[i for i,b in enumerate(Q) if (bin(b&S).count('1')==1 if ty=='x' else b&S==0) and not (H[i][sl==0]>0).any()]; out=[]
    for a in range(len(E)):
        for c in range(a,len(E)):
            u,v=H[E[a]],H[E[c]]; d=u-v; t=sl-m*v; lo,hi=F(0),F(m)
            if (t[d==0]<0).any(): continue
            for x in np.unique(d):
                if x>0: hi=min(hi,F(int(t[d==x].min()),int(x)))
                if x<0: lo=max(lo,F(int(t[d==x].min()),int(x)))
            if lo<=hi: out.append((Q[E[a]],Q[E[c]],lo,hi))
    return len(E),out
def det_index(rows):
    A=[list(r) for r in rows]; g=1; c=0        # product of pivots after unimodular column operations = index of the row lattice in its saturation (if independent)
    for i in range(len(A)):
        while True:
            nz=[j for j in range(c,len(A[0])) if A[i][j]]
            if not nz: return 0
            j0=min(nz,key=lambda j:abs(A[i][j]))
            if len(nz)==1: break
            for j in nz:
                if j!=j0:
                    q=A[i][j]//A[i][j0]
                    for r in A: r[j]-=q*r[j0]
        for r in A: r[c],r[j0]=r[j0],r[c]
        g*=abs(A[i][c]); c+=1
    return g
def solve(A,b):   # exact unique solution of sum l_i A_i = b or None
    n=len(A); M=[[F(A[i][j]) for i in range(n)]+[F(b[j])] for j in range(len(b))]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: return None
        M[r],M[p]=M[p],M[r]; M[r]=[x/M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: q=M[i][c]; M[i]=[x-q*y for x,y in zip(M[i],M[r])]
        r+=1
    return None if any(M[i][-1] for i in range(r,len(M))) else [M[i][-1] for i in range(n)]
def simplex(n,Q,w,k,tries=400,seed=0):
    from scipy.optimize import linprog
    rng=np.random.default_rng(seed); X=np.array([[1]+[b>>i&1 for i in range(n)] for b in Q]); non=0
    for t in range(tries):
        z=linprog(rng.random(len(Q)),A_eq=X.T,b_eq=[k]+list(w),method='highs-ds'); s=[i for i in range(len(Q)) if z.x[i]>1e-7]
        if det_index([X[i].tolist() for i in s])!=1: non+=1; continue
        l=solve([X[i].tolist() for i in s],[k]+list(w))
        if l and min(l)>0: return t+1,[(Q[i],str(x)) for i,x in zip(s,l)]
    return None
if __name__=='__main__':
    kind=sys.argv[1] if len(sys.argv)>1 else 'nongammoid'; A7,B7=P7[kind]
    for nm,M,n in (('P7 M1',A7,7),('P7 M2',B7,7),('T8 M1',T8A,8),('T8 M2',T8B,8)): print(nm,'bases',len(M),'matroid',is_matroid(M,n),'strictly SBO',is_sbo(M,n))
    k=252; w=[108]*7+[x*7 for x in W8]
    a=ineqs(7,A7,B7,w[:7],k); r,A1=rule1p(*a[:3]); m1,_=bits(7,*a,w[:7],k); print('P7: common bases',len(a[0]),'m',F(m1,k),"Rule 1' bases",len(r),'max lambda*',A1/k)
    b=ineqs(8,T8A,T8B,w[7:],k); r,_=rule1p(*b[:3]); m2,f2=bits(8,*b,w[7:],k); print('T8: common bases',len(b[0]),'m',F(m2,k),'attained by',f2,"Rule 1' amounts",sorted({str(F(g,k)) for _,g in r}))
    for f in f2: e,o=windows(*b[:3],f,m2); print('T8 windows for',f,': eligible bases',e,'pairs with a window',len(o))
    s=lambda X,Y:[x|y<<7 for x in X for y in Y]; M1,M2=s(A7,T8A),s(B7,T8B); c=ineqs(15,M1,M2,w,k); r,A=rule1p(*c[:3]); m,f=bits(15,*c,w,k)
    print('SUM n=15 r=7: bases',len(M1),len(M2),'common',len(c[0]),"Rule 1' bases",len(r),'max lambda*',A/k,'m',F(m,k),'attained by',f)
    e,o=windows(*c[:3],f[0],m) if '--full' in sys.argv else (None,None); print('SUM windows (direct, --full only): eligible',e,'pairs',None if o is None else len(o))
    print('saturated simplex through p:',simplex(15,c[0],w,k))
    # control that must report rules available: the same T8 with P7 replaced by U(3,7)
    U=[x for x in range(128) if bin(x).count('1')==3]; d=ineqs(7,U,U,w[:7],k); print("control U(3,7): Rule 1' bases",len(rule1p(*d[:3])[0]))
