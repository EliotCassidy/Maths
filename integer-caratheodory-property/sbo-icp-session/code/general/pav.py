"""Paving rainbow class: Q = conv({0,1}^m \\ X), X = union of subcubes K=(F,c) (F = fixed-coordinate mask,
c = values on F, c subset of F).  Cut of K: sigma_K(y) = sum_{k in F} |y_k - c_k| >= 1.
Paving condition: delta(K,K') >= 2 + |S cap S'| (S = free coords).  Exact arithmetic (Fractions / z3)."""
from fractions import Fraction as Fr
from itertools import combinations, product
import random, z3
def pc(v): return bin(v).count('1')
def bit(v,k): return (v>>k)&1
def pts(K,m):
    F,c=K; S=[k for k in range(m) if not bit(F,k)]
    out=[]
    for sub in range(1<<len(S)):
        v=c
        for j,k in enumerate(S):
            if bit(sub,j): v|=1<<k
        out.append(v)
    return out
def delta(K,L): return pc((K[1]^L[1])&K[0]&L[0])
def common_free(K,L,m): return pc(~K[0]&~L[0]&((1<<m)-1))
def compat(K,L,m,paving=True):
    return delta(K,L) >= 2 + (common_free(K,L,m) if paving else 0)
def Xset(X,m):
    s=set()
    for K in X: s.update(pts(K,m))
    return s
def matroid_bases(X,m):
    """bases of the canonical paving matroid N_X on 2m elements (a_k=k, b_k=m+k)"""
    H=[]
    for F,c in X:
        h=0
        for k in range(m):
            if bit(F,k): h|= (1<<k) if bit(c,k) else (1<<(m+k))
            else: h|=(1<<k)|(1<<(m+k))
        H.append(h)
    B=[]
    for S in combinations(range(2*m),m):
        s=sum(1<<i for i in S)
        if not any(s&h==s for h in H): B.append(s)
    return B
def transversal_mask(v,m): return sum((1<<k) if bit(v,k) else (1<<(m+k)) for k in range(m))
def cond_N(X,m):
    Xs=Xset(X,m)
    for free in combinations(range(m),3):
        fm=sum(1<<i for i in free)
        for base in range(1<<m):
            if base&fm: continue
            cube=[base|sum(bit(s,j)<<free[j] for j in range(3)) for s in range(8)]
            inX=[v in Xs for v in cube]
            for par in (0,1):
                cls=[i for i in range(8) if pc(i)%2==par]
                if all(inX[i] for i in cls) and not any(inX[i] for i in range(8) if pc(i)%2!=par): return False
    return True
def random_code(m,rng,tries=60,paving=True,maxfree=None,fullN=True):
    X=[]
    full=(1<<m)-1
    for _ in range(tries):
        s=rng.choice([0,0,0,1,1,2]) if maxfree is None else rng.randint(0,maxfree)
        s=min(s,m-2)
        S=rng.sample(range(m),s); F=full&~sum(1<<k for k in S); c=rng.randrange(1<<m)&F
        K=(F,c)
        if all(compat(K,L,m,paving) for L in X):
            X.append(K)
            if fullN and not cond_N(X,m): X.pop()
    return X
# ---------- exact capture ----------
def sl(p,K,m):
    F,c=K; return sum(abs(p[k]-bit(c,k)) for k in range(m) if bit(F,k))-1
def captured(p,v,K,m):
    F,c=K; D=(v^c)&F; d=pc(D)
    if d<3: return False
    dl=[abs(p[k]-bit(v,k)) for k in range(m)]
    num=sum(dl[k] for k in range(m) if bit(D,k))-sum(dl[k] for k in range(m) if bit(F,k) and not bit(D,k))
    return all(num>(d-1)*dl[k] for k in range(m))
def interior(p,X,m): return all(0<x<1 for x in p) and all(sl(p,K,m)>0 for K in X)
# ---------- z3 ----------
def zabs(P,k,b): return P[k] if b==0 else 1-P[k]
def zslack(P,K,m):
    F,c=K; return z3.Sum([zabs(P,k,bit(c,k)) for k in range(m) if bit(F,k)])-1
def zcapt(P,v,K,m):
    F,c=K; D=(v^c)&F; d=pc(D)
    if d<3: return None
    dl=[zabs(P,k,bit(v,k)) for k in range(m)]
    num=z3.Sum([dl[k] for k in range(m) if bit(D,k)])-z3.Sum([dl[k] for k in range(m) if bit(F,k) and not bit(D,k)]+[z3.RealVal(0)])
    return z3.And([num>(d-1)*dl[k] for k in range(m)])
def zinterior(P,X,m):
    return [P[i]>0 for i in range(m)]+[P[i]<1 for i in range(m)]+[zslack(P,K,m)>0 for K in X]
def zallcapt(P,v,X,m):
    dis=[z for z in (zcapt(P,v,K,m) for K in X) if z is not None]
    return z3.Or(dis) if dis else z3.BoolVal(False)
def getp(md,P): return [Fr(str(md.eval(c,model_completion=True).as_fraction())) for c in P]
def py_query(X,m,timeout=None):
    P=[z3.Real('p%d'%i) for i in range(m)]; s=z3.Solver()
    if timeout: s.set('timeout',timeout)
    s.add(zinterior(P,X,m)); Xs=Xset(X,m)
    for v in range(1<<m):
        if v in Xs: continue
        s.add(zallcapt(P,v,X,m))
    r=s.check()
    return (str(r), getp(s.model(),P) if r==z3.sat else None)
