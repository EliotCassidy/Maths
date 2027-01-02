"""Exact test of the one- and two-base rules, independent of the search: all subsets of every node, integers only.
For bases u,v and amounts a,b>0 the remainder w-a u-b v is in the cone. At a vertex of the set of (a,b), take all tight rows and the gcd of their 2x2 minors."""
import json,sys,itertools
from math import gcd
from fractions import Fraction as F
from common import ND,common
def test(d,verbose=False):
    names,var,w,D=d['names'],d['var'],d['w'],d['D']; m=len(w); V=common(names,var,m)
    rows={}                                    # row values on bases -> value at w (scaled by D)
    def add(val,x):
        if any(val): rows[val]=min(x,rows.get(val,x))
    for j in range(m): add(tuple(v[j] for v in V),w[j]); add(tuple(1-v[j] for v in V),D-w[j])
    off=0
    for s in names:
        n,r,B=ND[s]; loc=[tuple((v[var[off+e][0]])^var[off+e][1] for e in range(n)) for v in V]; lw=[D-w[j] if g else w[j] for j,g in var[off:off+n]]
        for S in range(1,1<<n):
            el=[e for e in range(n) if S>>e&1]; rk=max(bin(b&S).count('1') for b in B); add(tuple(rk-sum(l[e] for e in el) for l in loc),rk*D-sum(lw[e] for e in el))
        off+=n
    assert min(min(k) for k in rows)>=0; R=list(rows.items())
    if min(x for _,x in R)<=0: return None
    N=len(V); one=0
    for v in range(N):
        t=min(F(x,k[v]) for k,x in R if k[v]); G=0
        for k,x in R:
            if k[v]*t==x: G=gcd(G,k[v])
        one+=G==1
        if one and not verbose: return ('one',N)
    two=0
    for u in range(N):
        for v in range(u):
            c={}
            for k,x in R:
                p=(k[u],k[v])
                if p!=(0,0) and x<c.get(p,1<<60): c[p]=x
            it=list(c.items()); done=set()
            for (p,x),(q,y) in itertools.combinations(it,2):
                dt=p[0]*q[1]-p[1]*q[0]
                if not dt: continue
                a=x*q[1]-y*p[1]; b=y*p[0]-x*q[0]
                if dt<0: dt,a,b=-dt,-a,-b
                if a<=0 or b<=0 or (a,b,dt) in done: continue
                if any(z[0]*a+z[1]*b>h*dt for z,h in it): continue
                done.add((a,b,dt)); T=[z for z,h in it if z[0]*a+z[1]*b==h*dt]; G=0
                for z,zz in itertools.combinations(T,2): G=gcd(G,z[0]*zz[1]-z[1]*zz[0])
                if G==1:
                    two+=1
                    if not verbose: return ('two',N)
                    break
    return (one,two,N)
if __name__=='__main__':
    from collections import Counter
    from multiprocessing import Pool
    with Pool(4) as P: R=P.map(test,[json.loads(l) for l in open(sys.argv[1])])
    print(sys.argv[1],dict(Counter('one base' if r[0]=='one' else 'two bases' if r[0]=='two' else 'neither' for r in R if r)))
