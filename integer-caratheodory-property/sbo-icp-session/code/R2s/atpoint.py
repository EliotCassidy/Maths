"""At a given exact point x (original coords) of an example, list split vertices at every e with index and anatomy."""
import sys
from fractions import Fraction as Fr
from examples import ALL
from anat import *
from allbad import ss_joins, describe
ex=sys.argv[1]; x=[Fr(t) for t in sys.argv[2].split(',')]; verbose=len(sys.argv)>3
n,B1,B2,names=ALL[ex](); C,V=common(B1,B2,n); Q=Poly(V); fl=Q.face_lattice(); r1=rank_fn(B1,n); r2=rank_fn(B2,n)
y=Q.ch.to_chart(x)
for e in range(n):
    if len({v[e] for v in V})<2: continue
    J=[j for j in ss_joins(Q,e) if in_open(join_facets(Q,j[0],j[1]),y)]
    print('e',names[e],'t',x[e],'vertices',len(J),'indices',sorted(j[2] for j in J),flush=True)
    if verbose:
        for G0,G1,ix in J: describe(n,B1,B2,C,names,Q,e,G0,G1,ix,r1,r2)
