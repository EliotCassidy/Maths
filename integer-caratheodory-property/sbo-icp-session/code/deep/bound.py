"""Exact test of Theorem 1: integers and fractions only. Rows come from all subsets of every node."""
import json,sys
from fractions import Fraction as F
from common import ND,common
def analyse(d):
    names,var,w,D=d['names'],d['var'],d['w'],d['D']; m=len(w); V=common(names,var,m); p=[F(a,D) for a in w]
    V=[v for v in V if all(0<p[j]<1 or p[j]==v[j] for j in range(m))]
    rows={}; off=0
    for s in names:
        n,r,B=ND[s]; loc=[sum((v[var[off+e][0]]^var[off+e][1])<<e for e in range(n)) for v in V]; q=[1-p[j] if g else p[j] for j,g in var[off:off+n]]
        for S in range(1,1<<n):
            rk=max((b&S).bit_count() for b in B); k=tuple(rk-(l&S).bit_count() for l in loc)
            if any(k): x=rk-sum(q[e] for e in range(n) if S>>e&1); rows[k]=min(x,rows.get(k,x))
        off+=n
    assert min(rows.values())>=0
    # bases of the minimal face only
    keep=[i for i in range(len(V)) if all(k[i]==0 for k,x in rows.items() if x==0)]; V=[V[i] for i in keep]; rows={tuple(k[i] for i in keep):x for k,x in rows.items() if x>0}
    fr=[j for j in range(m) if 0<p[j]<1];
    if not fr: return None
    mv=[min(x for k,x in rows.items() if k[i]==1) for i in range(len(V))]; M=max(mv)   # node rows contain all literals
    crit=[k for k,x in rows.items() if any(mv[i]*k[i]>x for i in range(len(V)))]
    # one blocking row per base is enough, so a greedy cover of the bases may replace the set of all critical rows
    good=[i for i in range(len(V)) if all(mv[i]*k[i]<=x for k,x in rows.items())]
    T=lambda C:sum(rows[k]/max(2,rows[k]//M+1) for k in C)
    bad=set(range(len(V)))-set(good); C=[]; left=set(bad); cs=[(k,{i for i in bad if mv[i]*k[i]>rows[k]}) for k in crit]
    while left:
        k,s=max(cs,key=lambda z:(len(z[1]&left)/float(rows[z[0]]/max(2,rows[z[0]]//M+1)))); C.append(k); left-=s
    return dict(good=len(good),n=len(V),M=M,c=len(C),T=T(C),h=min(max(p[j],1-p[j]) for j in fr))
if __name__=='__main__':
    from multiprocessing import Pool
    L=[json.loads(l) for l in open(sys.argv[1])]
    with Pool(4) as P: R=P.map(analyse,L,chunksize=4)
    R=[r for r in R if r]; B=[r for r in R if not r['good']]
    for r in R: assert r['M']<=r['h'] and (r['good'] or (r['T']>=1 and r['c']*r['M']>1))
    print(sys.argv[1],'points',len(R),'no single base',len(B),'criterion T<1 at',sum(r['T']<1 for r in R))
    if B: print(' blocked: min T %.3f min cM %.3f min c %d'%(min(map(float,(r['T'] for r in B))),min(float(r['c']*r['M']) for r in B),min(r['c'] for r in B)))
