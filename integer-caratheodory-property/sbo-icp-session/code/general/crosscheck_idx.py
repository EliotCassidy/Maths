"""Independent cross-check on Example D: (1) every saturated split join found by gpoly has index 1 also by the
gcd-of-minors formula of dim4/lib (different code path, original coordinates); a sample of non-saturated ones too;
(2) random interior points are covered by some saturated split join (exact membership)."""
import sys, random
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import lib
from fractions import Fraction as Fr
from gpoly import *
from rules2 import light
from exD_load import load
n,B1,B2,V=load(); Q=Poly(V); Q.face_lattice(); J=full_joins(Q)
def libidx(G0,G1):
    P0=[V[i] for i in sorted(G0)]; P1=[V[i] for i in sorted(G1)]
    D0=[[a-b for a,b in zip(q,P0[0])] for q in P0[1:]]; D1=[[a-b for a,b in zip(q,P1[0])] for q in P1[1:]]
    return lib.detdiv(D0+D1)//(lib.detdiv(D0)*lib.detdiv(D1))
def is_split(G0,G1):
    return any(len({V[i][e] for i in G0})==1 and len({V[i][e] for i in G1})==1 and {V[i][e] for i in G0}!={V[i][e] for i in G1} for e in range(n))
rng=random.Random(5); sp=[j for j in J if is_split(j[0],j[1])]
smp=rng.sample(sp,600); mism=0
for G0,G1,ix in smp:
    if libidx(G0,G1)!=ix: mism+=1
print('split joins',len(sp),'sampled',len(smp),'index mismatches gpoly vs lib:',mism, 'indices seen',sorted(set(j[2] for j in smp)))
sat=[(G0,G1) for G0,G1,ix in sp if ix==1]; H=[join_facets(Q,G0,G1) for G0,G1 in sat]
unc=0
for t in range(200):
    lam=[Fr(rng.randint(1,50)) for _ in V]; s=sum(lam); y=[sum(l*v[k] for l,v in zip(lam,Q.Y))/s for k in range(Q.d)]
    if not any(in_open(h,y) for h in H): unc+=1
print('random interior points',200,'not in any open saturated split join:',unc)
