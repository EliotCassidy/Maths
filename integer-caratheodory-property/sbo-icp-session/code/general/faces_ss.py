"""Lemma SS (exact z3 coverage by saturated coordinate-split joins) on every face of dimension >= dmin of a candidate.
Together with Lemma SS for dim <= 4 (dim4_REPORT) and Theorem 1 this certifies a WUC of the whole polytope."""
import sys, time
from cands import cands
from gpoly import *
from rules2 import light
idx=int(sys.argv[1]); dmin=int(sys.argv[2])
name,n,A,B=cands(True)[idx]; C=sorted(set(A)&set(B)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
Q=Poly(V); fl=Q.face_lattice()
faces=[F for F,k in fl.items() if k>=dmin]
print(name,'dim',Q.d,'faces of dim >=',dmin,':',len(faces),flush=True)
bad=0
for F in sorted(faces,key=lambda F:-fl[F]):
    W=[V[i] for i in sorted(F)]; G=Poly(W); G.face_lattice(); Cl=light(G,full_joins(G))
    sel=[join_facets(G,G0,G1) for G0,G1,ix,t in Cl if 'SS' in t]
    r,y,eps=uncovered(G,sel); selp=[join_facets(G,G0,G1) for G0,G1,ix,t in Cl if 'PY' in t]; rp,_,_=uncovered(G,selp)
    if r!='unsat': bad+=1
    print(' face dim',G.d,'verts',len(W),'SS:',r,'PY:',rp,('x='+str([str(t) for t in G.ch.from_chart(y)])) if y else '',flush=True)
print(name,'faces failing SS:',bad)
