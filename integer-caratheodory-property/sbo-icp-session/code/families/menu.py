"""Join menus on a general 0/1 polytope Q (exact).  Classes of full-dimensional saturated joins:
 PY : pyramids ({v}, facet)                       -- ssproof (PY)
 SS : coordinate splits G0 in {x_e=0}, G1 in {x_e=1}  -- Lemma SS
 W1 : splits along any functional of lattice width 1 on Q (G0 on one level, G1 on the other)
 J  : all saturated full-dimensional joins        -- Conjecture J
Coverage of int Q by each menu decided by an exact z3 query with margin (Prop. 4-type closedness)."""
import sys, time
from fractions import Fraction as Fr
from gpoly import *
def width1_levels(Q, G0, G1):
    """is there a functional l (on chart) with l constant c on G0, c+1 on G1, and c<=l<=c+1 on Q?  (exact LP via z3)"""
    d=Q.d; L=[z3.Real('l%d'%i) for i in range(d)]; c=z3.Real('c'); s=z3.Solver()
    f=lambda y: z3.Sum([L[i]*y[i] for i in range(d)])
    for i in G0: s.add(f(Q.Y[i])==c)
    for i in G1: s.add(f(Q.Y[i])==c+1)
    for i in range(len(Q.Y)): s.add(f(Q.Y[i])>=c, f(Q.Y[i])<=c+1)
    return s.check()==z3.sat
def classify(Q, joins):
    n=len(Q.V[0]); out=[]
    for G0,G1,ix in joins:
        tags=set()
        if len(G0)==1 or len(G1)==1:
            other = G1 if len(G0)==1 else G0
            if other in Q.fac: tags.add('PY')
        for e in range(n):
            v0={Q.V[i][e] for i in G0}; v1={Q.V[i][e] for i in G1}
            if len(v0)==1 and len(v1)==1 and v0!=v1: tags.add('SS')
        if 'SS' in tags: tags.add('W1')
        elif width1_levels(Q,G0,G1) or width1_levels(Q,G1,G0): tags.add('W1')
        out.append((G0,G1,ix,tags))
    return out
def run(V, label, menus=('PY','SS','W1','J'), verbose=True):
    t=time.time(); Q=Poly(V); fl=Q.face_lattice()
    J=full_joins(Q); C=classify(Q,J)
    if verbose: print(label,'dim',Q.d,'verts',len(V),'facets',len(Q.fac),'faces',len(fl),'full joins',len(J),
          'index hist',{k:sum(1 for x in J if x[2]==k) for k in sorted(set(x[2] for x in J))},round(time.time()-t,1),flush=True)
    res={}
    for mn in menus:
        sel=[join_facets(Q,G0,G1) for G0,G1,ix,tags in C if ix==1 and (mn=='J' or mn in tags)]
        r,y,eps=uncovered(Q,sel)
        res[mn]=(r,len(sel),y)
        if verbose: print('  menu',mn,'saturated joins',len(sel),'uncovered-point query:',r, ('witness(chart) '+str(y)+' x='+str([str(t) for t in Q.ch.from_chart(y)])) if y else '',flush=True)
    return Q,C,res
if __name__=='__main__':
    from exD_load import load
    n,B1,B2,V=load(); run(V,'ExampleD')
