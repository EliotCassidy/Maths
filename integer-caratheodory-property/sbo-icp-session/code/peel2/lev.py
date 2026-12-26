"""Level rule, exact CEGAR (z3 over Q).  Claim tested for one pair: for every relatively interior p and every level m, 0<m<=min positive slack,
either one common base v has m h(v)<=h(p) for all h, or there are u,v and g with |g(u)-g(v)|=1 and l in [0,m], l h(u)+(m-l)h(v)<=h(p) all h, equality at g."""
import sys, random, z3, itertools
import numpy as np
from fractions import Fraction as F
from math import lcm
pc=lambda x: bin(x).count('1')
def rk(B,n):
    N=1<<n; S=np.arange(N); p=np.array([pc(i) for i in range(N)]); r=np.zeros(N,int)
    for b in B: r=np.maximum(r,p[S&b])
    return r
def system(n,A,B):
    """inequalities: x_e and every cyclic-or-any flat of either matroid with q<r (deduplicated); value vectors over common bases"""
    Q=sorted(set(A)&set(B)); r=pc(Q[0]); I=[('x',1<<e,0) for e in range(n)]; D={}
    for M in (A,B):
        R=rk(M,n)
        for S in range(1,1<<n):
            q=int(R[S])
            if q<r and all(S>>x&1 or R[S|1<<x]>q for x in range(n)): D[S]=min(q,D.get(S,99))
    I+=[('f',S,q) for S,q in D.items()]
    H=np.array([[(pc(b&S) if t=='x' else q-pc(b&S)) for t,S,q in I] for b in Q]); keep=H.any(0)
    return Q,r,[i for i,k in zip(I,keep) if k],H[:,keep]
class Lev:
    def __init__(s,n,A,B,tmo=60000,seed=0,extra=None):
        s.n=n; s.Q,s.r,s.I,s.H=system(n,A,B); s.S=z3.Solver(); s.S.set('timeout',tmo); s.S.set('random_seed',seed)
        s.w=[z3.Real('w%d'%i) for i in range(n)]; k=z3.Real('k'); s.k=k
        # scale: level m = 1, total k
        s.S.add(z3.Sum(s.w)==s.r*k)
        s.sl=[]
        zero=[] 
        for t,S,q in s.I:
            e=z3.Sum([s.w[j] for j in range(n) if S>>j&1]); e=e if t=='x' else q*k-e; s.sl.append(e); s.S.add(e>=1)
        # equations of the affine hull (inequalities vanishing on all common bases)
        for M in (A,B):
            R=rk(M,n)
            for S in range(1,1<<n):
                if all(pc(b&S)==R[S] for b in s.Q): s.S.add(z3.Sum([s.w[j] for j in range(n) if S>>j&1])==int(R[S])*k)
        for e in range(n):
            if not any(b>>e&1 for b in s.Q): s.S.add(s.w[e]==0)
        s.crit=[i for i in range(len(s.I)) if s.H[:,i].max()>=2]; s.Hc=s.H[:,s.crit]
        if extra: extra(s)
    def find(s,sv,maxn=8,rng=random):
        sv=[sv[i] for i in s.crit]; L=1
        for x in sv: L=lcm(L,x.denominator)
        a=np.array([int(x*L) for x in sv],dtype=object); a=a.astype(np.int64) if L<10**15 else a
        H=s.Hc; ok=(H*L<=a).all(1)
        if ok.any():
            c=np.where(ok)[0]; return [('1',int(v)) for v in rng.sample(list(c),min(maxn,len(c)))]
        out=[]; N=len(H)
        for g in rng.sample(range(len(sv)),len(sv)):
            for v in np.where((H[:,g]>=1)&(H[:,g]*L<a[g])&((H[:,g]+1)*L>a[g]))[0]:
                U=np.where(H[:,g]==H[v,g]+1)[0]
                if not len(U): continue
                lam=a[g]-H[v,g]*L   # 0<lam<L
                good=(lam*H[U]+(L-lam)*H[v]<=a).all(1)
                for u in U[good]: out.append(('2',int(u),int(v),g))
                if len(out)>=maxn*4: return rng.sample(out,maxn)
        return rng.sample(out,min(maxn,len(out)))
    def clause(s,t):
        H=s.Hc; E=[s.sl[i] for i in s.crit]
        if t[0]=='1': return z3.Or([E[i]<int(H[t[1],i]) for i in range(len(E)) if H[t[1],i]>=2])
        _,u,v,g=t; b=int(H[v,g]); lam=E[g]-b; o=[lam<0,lam>1]
        for i in range(len(E)):
            x,y=int(H[u,i]),int(H[v,i])
            if i==g or max(x,y)<2: continue
            o.append(E[i]<y+lam*(x-y))
        return z3.Or(o)
    def run(s,maxit=5000,rng=random.Random(1),verbose=0):
        s.it=0
        while s.it<maxit:
            s.it+=1; r=s.S.check()
            if r==z3.unsat: return 'PROVED',None
            if r!=z3.sat: return 'UNKNOWN',None
            M=s.S.model(); f=lambda x: M.eval(x,model_completion=True).as_fraction()
            w=[f(x) for x in s.w]; k=f(s.k); sv=[(sum(w[j] for j in range(s.n) if S>>j&1) if t=='x' else q*k-sum(w[j] for j in range(s.n) if S>>j&1)) for t,S,q in s.I]
            I=s.find(sv,rng=rng)
            if not I: return 'FAIL',([str(x) for x in w],str(k))
            for t in I: s.S.add(s.clause(t))
            if verbose and s.it%verbose==0: print('it',s.it,flush=True)
        return 'MAXIT',None
def read(l):
    a=list(map(int,l.split())); n,k=a[0],a[1]; return n,a[2:2+k],a[3+k:]
if __name__=='__main__':
    import time
    for fn in sys.argv[1:]:
        for l in open(fn):
            n,A,B=read(l); t=time.time(); L=Lev(n,A,B); print(fn,len(L.Q),len(L.crit),L.run(),L.it,round(time.time()-t,1),flush=True)
