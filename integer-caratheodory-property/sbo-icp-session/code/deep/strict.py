"""Exact test of Theorem 3: rows nested in a maximal chain of tight sets, blocking sum T above one.
Integers and fractions only; a MILP solver proposes the blocking set of least cost, which is then checked."""
import json,sys
from fractions import Fraction as F
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from common import ND,common
def analyse(d):
    names,var,w,D=d['names'],d['var'],d['w'],d['D']; m=len(w); V=common(names,var,m); p=[F(a,D) for a in w]; fr=[j for j in range(m) if 0<p[j]<1]; nodes=[]; off=0
    for s in names:
        n,r,B=ND[s]
        BB=np.array(B); rk=[int(np.bitwise_count(BB&S).max()) for S in range(1<<n)]
        nodes.append((n,rk,[1-p[j] if g else p[j] for j,g in var[off:off+n]],var[off:off+n])); off+=n
    lit=lambda v,part:sum((v[j]^g)<<e for e,(j,g) in enumerate(part))
    slack=[[rk[S]-sum(q[e] for e in range(n) if S>>e&1) for S in range(1<<n)] for n,rk,q,_ in nodes]
    V=[v for v in V if all(0<p[j]<1 or p[j]==v[j] for j in range(m)) and all(sl[S]!=0 or rk[S]==(lit(v,part)&S).bit_count() for (n,rk,q,part),sl in zip(nodes,slack) for S in range(1<<n))]
    rows={}
    for j in fr: rows[tuple(v[j] for v in V)]=p[j]; rows[tuple(1-v[j] for v in V)]=1-p[j]
    for (n,rk,q,part),sl in zip(nodes,slack):
        assert min(sl)>=0; chain=[0]; full=(1<<n)-1; L=[lit(v,part) for v in V]
        while chain[-1]!=full: chain.append(min((S for S in range(1<<n) if sl[S]==0 and S&chain[-1]==chain[-1] and S!=chain[-1]),key=int.bit_count))
        for a,b in zip(chain,chain[1:]):
            for S in range(1<<n):
                if S&a==a and S|b==b and sl[S]>0: rows[tuple(rk[S]-(l&S).bit_count() for l in L)]=sl[S]
    N=len(V); mv=[min(x for k,x in rows.items() if k[i]==1) for i in range(N)]; M=max(mv)
    assert sum(a>F(1,2) for a in mv)<=1                      # only the rounding of p
    R=list(rows.items()); block=[[mv[i]*k[i]>x for i in range(N)] for k,x in R]; free=[i for i in range(N) if not any(b[i] for b in block)]
    if free: return dict(free=len(free))
    use=[j for j,b in enumerate(block) if any(b)]; n_=[max(2,R[j][1]//M+1) for j in use]; cost=[R[j][1]/h for j,h in zip(use,n_)]
    A=np.array([[block[j][i] for j in use] for i in range(N)],float); z=milp([float(c) for c in cost],constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(len(use)),bounds=Bounds(0,1)); C=[i for i in range(len(use)) if z.x[i]>.5]
    assert all(any(block[use[i]][v] for i in C) for v in range(N)); T=sum(cost[i] for i in C); Lv=[sum(F(R[use[i]][0][v],n_[i]) for i in C) for v in range(N)]; assert min(Lv)>=1
    w_=all(max((Lv[v] for v in range(N) if R[use[i]][0][v]%n_[i]),default=F(0))>=1+F(1,n_[i]) for i in C)
    z2=milp(np.ones(len(use)),constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(len(use)),bounds=Bounds(0,1)); return dict(free=0,T=T,c=round(z2.fun),M=M,w=w_,names=names,Lmin=min(Lv),Lmax=max(Lv))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as P: Q=P.map(analyse,[json.loads(l) for l in open(sys.argv[1])],chunksize=1)
    B=[r for r in Q if not r['free']]; t=min(B,key=lambda r:r['T'])
    print(sys.argv[1],'points',len(Q),'blocked',len(B),'strict',sum(r['T']>1 for r in B),'nonmultiple vertices',sum(r['w'] for r in B))
    print('  least T %s = %.5f at %s, fewest rows %d, values of L there %s to %s'%(t['T'],t['T'],' '.join(t['names']),min(r['c'] for r in B),t['Lmin'],t['Lmax']))
