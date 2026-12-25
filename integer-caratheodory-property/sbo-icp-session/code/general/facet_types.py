"""Identify each facet of a common-base polytope as x(S)<=r1(S), x(S)<=r2(S) or x_e>=0, and analyse the PY failure
at a witness: for every vertex, the first-hit facets and their lattice distances."""
import sys
from fractions import Fraction as Fr
from gpoly import Poly
from cands import cands
def rank_fn(B,n):
    r={}
    for S in range(1<<n): r[S]=max(bin(b&S).count('1') for b in B)
    return r
idx=int(sys.argv[1]); x=[Fr(t) for t in sys.argv[2].split(',')]
name,n,A,B=cands(True)[idx]; C=sorted(set(A)&set(B)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
Q=Poly(V); r1=rank_fn(A,n); r2=rank_fn(B,n); Cm=C
desc={}
for F in Q.fac:
    Fv={Cm[i] for i in F}; d=[]
    for e in range(n):
        if all(not (c>>e)&1 for c in Fv) and any((c>>e)&1 for c in Cm): d.append('x%d>=0'%e)
    for S in range(1,(1<<n)-1):
        for lab,r in (('M1',r1),('M2',r2)):
            tight={c for c in Cm if bin(c&S).count('1')==r[S]}
            if tight==Fv: d.append('%s:x(%s)<=%d'%(lab,''.join(str(i) for i in range(n) if S>>i&1),r[S]))
    desc[F]=min(d,key=len) if d else '?'
y=Q.ch.to_chart(x); lin=lambda a,z: sum(Fr(ai)*zi for ai,zi in zip(a,z))
far={}
for i,v in enumerate(Q.Y):
    best=None
    for F,(a,b) in Q.fac.items():
        sl=lin(a,[yi-vi for yi,vi in zip(y,v)])
        if sl<=0: continue
        s=(b-lin(a,v))/sl
        if best is None or s<best[0]: best=(s,[F])
        elif s==best[0]: best[1].append(F)
    for F in best[1]: far.setdefault(desc[F],[]).append((V[i],int(Q.fac[F][1]-lin(Q.fac[F][0],v))))
for F in Q.fac: print('facet',desc[F],'#verts',len(F),'slack',Q.fac[F][1]-lin(Q.fac[F][0],y))
for k,L in far.items(): print('first-hit facet',k,'for',len(L),'vertices, lattice distances',sorted(set(d for _,d in L)))
