"""Find a saturated simplex of common bases containing p. Floating LP only proposes; every answer is re-verified in Fractions/integers.
find(...) returns (simplex, weights) or None (None is NOT a proof). exhaust(...) enumerates ALL affinely independent sets with p in the relative interior."""
import random, itertools
import numpy as np
from scipy.optimize import linprog
from mlib import *
def minface(Q,p,n,A,B):
    """common bases in the minimal face of p in Q (exact LP-free: tight rank inequalities over all subsets, both matroids); also checks p in Q"""
    keep=list(Q); full=(1<<n)-1
    N=1<<n; D=1
    for x in p: D=D*x.denominator//gcd(D,x.denominator)
    w=[int(x*D) for x in p]; s=np.zeros(N,dtype=object if D>1<<40 else np.int64); 
    for i in range(n): s[1<<i:1<<i+1]=s[:1<<i]+w[i]
    c=np.array([pc(i) for i in range(N)]) if N<=1<<16 else np.bitwise_count(np.arange(N,dtype=np.uint32)).astype(int)
    for M in (A,B):
        r=np.array(rank_table(n,M)); g=r*D-s; assert g.min()>=0,'p outside'; assert g[full]==0
        for S in np.where(g==0)[0].tolist(): keep=[b for b in keep if pc(b&S)==r[S]]
    return [b for b in keep if all(w[i]>0 or not b>>i&1 for i in range(n))]
def find(face,p,n,tries=200,seed=0,stat=None):
    rg=np.random.default_rng(seed); X=np.array([[1]+[b>>i&1 for i in range(n)] for b in face],float).T; q=np.array([1.0]+[float(x) for x in p])
    for t in range(tries):
        c=rg.standard_normal(len(face)) if t%2 else rg.exponential(size=len(face))**3
        r=linprog(c,A_eq=X,b_eq=q,bounds=(0,None),method='highs-ds')
        if r.status!=0: continue
        vs=[face[i] for i in np.where(r.x>1e-9)[0]]; l=solve(vs,p,n)
        if l is None or min(l)<=0: continue
        ok,ix=saturated(vs,n)
        if stat is not None: stat[ix]=stat.get(ix,0)+1
        if ok: return vs,l
    return None
def exhaust(face,p,n,limit=10**7):
    """all minimal supports by branching on exact Caratheodory circuits; returns (count, list of indices found, first saturated)"""
    k0=affdim(face,n)+1; cnt={}; first=None; c=0
    for k in range(1,k0+1):
        for vs in itertools.combinations(face,k):
            c+=1
            if c>limit: return None
            l=solve(vs,p,n)
            if l is None or min(l)<=0: continue
            ok,ix=saturated(vs,n); cnt[ix]=cnt.get(ix,0)+1
            if ok and first is None: first=vs
    return cnt,first
