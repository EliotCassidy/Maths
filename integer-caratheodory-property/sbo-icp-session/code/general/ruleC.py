"""Coordinate slack rules for Lemma SS (exact z3).  For each non-constant coordinate e and side (p_e<=1/2 or >=1/2):
 Rc1: region where the cube facet of e has the minimal slack among cube facets, i.e. min(p_e,1-p_e) <= min(p_f,1-p_f) all f;
 Rc2: region where e is closest to 1/2: min(p_e,1-p_e) >= min(p_f,1-p_f) all f.
Query: exists p in that region (open, margin eps) not covered by saturated split joins at e."""
import sys, pickle, z3
from fractions import Fraction as Fr
from gpoly import *
from rules2 import light
def xexpr(Q,Yv,j): return Q.ch.v0[j]+z3.Sum([Q.ch.B[r][j]*Yv[r] for r in range(Q.d) if Q.ch.B[r][j]]+[z3.RealVal(0)])
def test(V,label,rules=('Rc1','Rc2')):
    Q=Poly(V); Q.face_lattice(); Cl=light(Q,full_joins(Q)); n=len(V[0])
    nc=[j for j in range(n) if len({v[j] for v in V})==2]
    splits={e:[join_facets(Q,G0,G1) for G0,G1,ix,t in Cl if 'SS' in t and
               len({Q.V[i][e] for i in G0})==1 and len({Q.V[i][e] for i in G1})==1 and {Q.V[i][e] for i in G0}!={Q.V[i][e] for i in G1}] for e in nc}
    out={}
    for R in rules:
        fails=[]
        for e in nc:
            for side in (0,1):
                d=Q.d; Yv=[z3.Real('y%d'%i) for i in range(d)]; eps=z3.Real('eps'); s=z3.Solver(); s.add(eps>0)
                lin=lambda a: z3.Sum([a[i]*Yv[i] for i in range(d) if a[i]]+[z3.RealVal(0)])
                for a,b in Q.fac.values(): s.add(lin(a)<=b-eps)
                X=[xexpr(Q,Yv,j) for j in range(n)]
                te = X[e] if side==0 else 1-X[e]
                s.add(te<=Fr(1,2)) 
                for f in nc:
                    if f==e: continue
                    if R=='Rc1': s.add(X[f]>=te, 1-X[f]>=te)
                    else: s.add(z3.Or(X[f]<=te, 1-X[f]<=te))
                for Jf in splits[e]: s.add(z3.Or([lin(a)>=b+eps for a,b in Jf]))
                r=s.check()
                if r==z3.sat:
                    m=s.model(); y=[Fr(str(m.eval(v,model_completion=True).as_fraction())) for v in Yv]
                    fails.append((e,side,[str(t) for t in Q.ch.from_chart(y)]))
        out[R]=fails
        print(label,R,'non-constant coords',len(nc),'failing (e,side):',[(f[0],f[1]) for f in fails],flush=True)
        for f in fails[:3]: print('   witness',f,flush=True)
    return out
if __name__=='__main__':
    from cands import cands
    for idx in map(int,sys.argv[1].split(',')):
        name,n,A,B=cands()[idx]; C=sorted(set(A)&set(B)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
        test(V,name)
