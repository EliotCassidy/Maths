"""Exact (PY) machinery for class K.  Points of the m-cube are ints (bit k = coordinate k).
Capture (strict): v in V is captured by x in X at p iff D = v^x has |D|>=3 and
   (|D|-1) * q^x_k > s_x  for all k in D,   q^x_k = |p_k - x_k|,  s_x = sum_k q^x_k - 1.
(PY) fails somewhere in int Q  <=>  exists p in int Q with every v in V captured (open condition)."""
from fractions import Fraction as Fr
from itertools import combinations, product
import z3

def pc(v): return bin(v).count('1')
def bit(v,k): return (v>>k)&1

def cond_N(X,m):
    Xs=set(X)
    for free in combinations(range(m),3):
        fm=sum(1<<i for i in free)
        seen=set()
        for x in X:
            b=x&~fm
            if b in seen: continue
            seen.add(b)
            cnt=0
            for sub in range(8):
                v=b
                for j,i in enumerate(free):
                    if (sub>>j)&1: v|=1<<i
                if v in Xs: cnt+=1
            if cnt>=4: return False
    return True

def is_code(X):
    return all(pc(a^b)>=2 for a,b in combinations(X,2))

def q(p,x,k): return p[k] if not bit(x,k) else 1-p[k]

def slack(p,x,m): return sum(q(p,x,k) for k in range(m))-1

def interior(p,X,m):
    return all(0<c<1 for c in p) and all(slack(p,x,m)>0 for x in X)

def captured_by(p,v,X,m):
    """list of x capturing v at p (exact, Fractions)"""
    out=[]
    for x in X:
        D=v^x; d=pc(D)
        if d<3: continue
        s=slack(p,x,m)
        if all((d-1)*q(p,x,k)>s for k in range(m) if bit(D,k)): out.append(x)
    return out

def py_ok_at(p,X,m):
    """return a vertex v witnessing (PY) at p (not captured), or None"""
    Xs=set(X)
    for v in range(1<<m):
        if v in Xs: continue
        if not captured_by(p,v,X,m): return v
    return None

def zq(P,x,k): return P[k] if not bit(x,k) else 1-P[k]

def py_query(X,m,timeout=None,extra=None):
    """z3: exists p in int Q with every v captured?  returns (result, witness p or None)"""
    P=[z3.Real('p%d'%i) for i in range(m)]
    s=z3.Solver()
    if timeout: s.set('timeout',timeout)
    Xs=set(X)
    for i in range(m): s.add(P[i]>0,P[i]<1)
    S={}
    for x in X:
        S[x]=z3.Sum([zq(P,x,k) for k in range(m)])-1
        s.add(S[x]>0)
    for v in range(1<<m):
        if v in Xs: continue
        dis=[]
        for x in X:
            D=v^x; d=pc(D)
            if d<3: continue
            dis.append(z3.And([(d-1)*zq(P,x,k)>S[x] for k in range(m) if bit(D,k)]))
        s.add(z3.Or(dis) if dis else z3.BoolVal(False))
    if extra is not None: s.add(extra(P))
    r=s.check()
    if r==z3.sat:
        md=s.model()
        w=[Fr(str(md.eval(c,model_completion=True).as_fraction())) for c in P]
        return 'sat',w
    return str(r),None
