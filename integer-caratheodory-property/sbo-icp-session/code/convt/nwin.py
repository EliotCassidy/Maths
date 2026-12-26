"""Every p in Q with Np integral lies in a saturated simplex?  Induction on N, uses only: integral points of dQ are sums of d common bases (SBO), Theorem I (a slack 1 => reduction to N-1).
State: weights m (positive integers, sum N) of k columns (common bases, not nec. distinct) and the set P of possible element patterns x in {0,1}^k (all with 2<=m.x<=N-2).
The adversary's actual pattern set is an unknown subset R of P.  If the k columns are unimodular for R (rows of R and the all-one row generate Z^k) we win: they span a saturated simplex with p inside.
Otherwise R lies in P_c = {x: c.x=0 mod l} for a prime l and some c in F_l^k, c.1=0, c!=0.  For every maximal P_c we need a move:
 z=sum c~_i v_i, c~ = (lambda c mod l)/l in [0,1)^k, is integral of degree d on P_c, hence a sum of d common bases; w = t z + rest; rest = integral part (kept columns) + fractional part (integral vector, decomposed again).
 If c=e_i-e_j mod every l (columns agree on P_c) the columns are merged."""
import sys, itertools, time
from functools import lru_cache
sys.setrecursionlimit(10000)
def primes(b): return [q for q in range(2,b+1) if all(q%i for i in range(2,q))]
HAD={1:1,2:2,3:2,4:3,5:5,6:9,7:32,8:56}   # max |det| of 0/1 matrices of order k (index of k rows incl. the all-one row is <= max det of order k-1 after subtracting... we use order k, safe)
def pats(d,s): return [tuple(1 if i in c else 0 for i in range(d)) for c in itertools.combinations(range(d),s)] if 0<=s<=d else []
def canon(m,P):
    k=len(m); best=None
    # colour refinement-light: sort columns by (weight, column sum), permute inside classes
    key=[(m[i],sum(x[i] for x in P)) for i in range(k)]; order=sorted(range(k),key=lambda i:key[i]); cls=[list(g) for _,g in itertools.groupby(order,key=lambda i:key[i])]
    tot=1
    for c in cls:
        for i in range(2,len(c)+1): tot*=i
    its=itertools.product(*[itertools.permutations(c) for c in cls]) if tot<=720 else [[tuple(c) for c in cls]]
    for pr in its:
        o=[i for c in pr for i in c]; Q=tuple(sorted(tuple(x[i] for i in o) for x in P))
        if best is None or Q<best[1]: best=(tuple(m[i] for i in o),Q)
    return best
def bad(k,P):
    """maximal sets P_c with witnesses (l,c)"""
    D={}
    for l in primes(HAD.get(k,56)):
        for c in itertools.product(range(l),repeat=k):
            f=next((x for x in c if x),0)
            if f!=1 or sum(c)%l: continue
            S=frozenset(x for x in P if sum(a*b for a,b in zip(c,x))%l==0); D.setdefault(S,[]).append((l,c))
    L=[S for S in D if not any(S<T for T in D)]
    return [(S,[w for T in D if S<=T for w in D[T]]) for S in L]
class Solver:
    def __init__(s,N,tl): s.N=N; s.memo={}; s.t0=time.time(); s.tl=tl; s.nodes=0; s.stack=set()
    def win(s,m,P,dep):
        m,P=canon(m,P); key=(m,P)
        if len(m)==1: return True
        r=s.memo.get(key)
        if r is True or (r is not None and r>=dep): return r is True
        if key in s.stack: return False
        if dep==0 or time.time()-s.t0>s.tl: return False
        s.nodes+=1; s.stack.add(key); ok=True
        for S,W in bad(len(m),P):
            if not s.move(m,S,W,dep): ok=False; s.last=(m,sorted(S),W[:2]); break
        s.stack.discard(key); s.memo[key]=True if ok else max(dep,r or 0); return ok
    def move(s,m,S,W,dep):
        k=len(m); opts=[]
        for i in range(k):
            for j in range(i):
                if all(x[i]==x[j] for x in S):
                    keep=[a for a in range(k) if a!=i]; m2=[m[a]+(m[i] if a==j else 0) for a in keep]; opts.append((-1,len(keep),m2,{tuple(x[a] for a in keep) for x in S}))
        # integral dependencies with entries 0,+-1 (sum 0): shift weights until one vanishes
        for c in itertools.product((-1,0,1),repeat=k):
            if sum(c) or not any(c): continue
            if all(sum(a*b for a,b in zip(c,x))==0 for x in S):
                t=min(m[i] for i in range(k) if c[i]<0); m2=[a+t*b for a,b in zip(m,c)]; keep=[a for a in range(k) if m2[a]]; opts.append((-1,len(keep),[m2[a] for a in keep],{tuple(x[a] for a in keep) for x in S}))
        if not opts:
          for l,c in W:
            for lam in range(1,l):
                f=[lam*a%l for a in c]; d=sum(f)//l; T=max(1,min(m[i]*l//f[i] for i in range(k) if f[i]))
                for t in range(1,T+1):
                    if any(t*f[i]>l*m[i] for i in range(k)): continue
                    rest=[l*m[i]-t*f[i] for i in range(k)]; kp=[a//l for a in rest]; fr=[a%l for a in rest]; d2=sum(fr)//l; keep=[i for i in range(k) if kp[i]]
                    m2=[t]*d+[1]*d2+[kp[i] for i in keep]
                    if len(m2)>s.N: continue
                    N2=set()
                    for x in S:
                        z=sum(a*b for a,b in zip(f,x))//l; z2=sum(a*b for a,b in zip(fr,x))//l
                        for a in pats(d,z):
                            for b in pats(d2,z2): N2.add(a+b+tuple(x[i] for i in keep))
                    opts.append((0,len(m2),m2,N2))
        opts.sort(key=lambda o:(o[0],o[1],len(o[3]))); seen=set()
        for o in opts:
            q=canon(o[2],o[3])
            if q in seen: continue
            seen.add(q)
            if s.win(o[2],o[3],dep-1): return True
        return False
if __name__=='__main__':
    N=int(sys.argv[1]); tl=float(sys.argv[2]); P=[x for x in itertools.product((0,1),repeat=N) if 2<=sum(x)<=N-2]
    for dep in range(1,9):
        s=Solver(N,tl); r=s.win([1]*N,P,dep); print('N',N,'depth',dep,'WIN' if r else 'not shown','nodes',s.nodes,'' if r else getattr(s,'last',None),round(time.time()-s.t0,1),flush=True)
        if r or time.time()-s.t0>tl: break
