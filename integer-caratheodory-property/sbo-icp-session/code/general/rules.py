"""Slack-type rules on a general polytope: for each facet Phi (as the minimal-lattice-slack facet), is the region
{p in int Q : Phi has minimal slack} covered by saturated full-dim joins from a restricted menu?
 R2 : joins (G0,G1) with G0 subset of Phi or G1 subset of Phi
 R2s: coordinate splits with one side inside Phi
 R3 : joins with one side a single vertex... (pyramids) apex in Phi  [expected to fail where PY fails]"""
import sys, pickle, time, os
from gpoly import *
from menu import classify
def prepare(V, cache):
    if os.path.exists(cache): return pickle.load(open(cache,'rb'))
    Q=Poly(V); Q.face_lattice(); J=full_joins(Q)
    C=[(G0,G1,ix,tags) for G0,G1,ix,tags in classify(Q,[j for j in J if j[2]==1])]
    pickle.dump((Q,C),open(cache,'wb')); return Q,C
def rule_query(Q, sel, Phi, timeout_ms=None):
    d=Q.d; Yv=[z3.Real('y%d'%i) for i in range(d)]; eps=z3.Real('eps'); s=z3.Solver()
    if timeout_ms: s.set('timeout',timeout_ms)
    lin=lambda a: z3.Sum([a[i]*Yv[i] for i in range(d) if a[i]]+[z3.RealVal(0)])
    s.add(eps>0)
    for a,b in Q.fac.values(): s.add(lin(a)<=b-eps)
    a0,b0=Q.fac[Phi]
    for F,(a,b) in Q.fac.items():
        if F!=Phi: s.add(b0-lin(a0) <= b-lin(a))      # Phi has minimal lattice slack
    for Jf in sel: s.add(z3.Or([lin(a)>=b+eps for a,b in Jf]))
    r=s.check()
    if r==z3.sat:
        m=s.model(); return 'sat',[Fr(str(m.eval(v,model_completion=True).as_fraction())) for v in Yv]
    return str(r),None
def run_rules(Q,C,label,rules=('R2','R2s')):
    for R in rules:
        tot={}
        for Phi in Q.fac:
            if R=='R2': sel=[(G0,G1) for G0,G1,ix,t in C if G0<=Phi or G1<=Phi]
            elif R=='R2s': sel=[(G0,G1) for G0,G1,ix,t in C if 'SS' in t and (G0<=Phi or G1<=Phi)]
            elif R=='R3': sel=[(G0,G1) for G0,G1,ix,t in C if 'PY' in t and ((len(G0)==1 and G0<=Phi) or (len(G1)==1 and G1<=Phi))]
            r,y=rule_query(Q,[join_facets(Q,G0,G1) for G0,G1 in sel],Phi)
            tot[r]=tot.get(r,0)+1
            if r!='unsat': print(label,R,'facet',sorted(Phi),'a,b',Q.fac[Phi],'njoins',len(sel),r,[str(t) for t in Q.ch.from_chart(y)] if y else '',flush=True)
        print(label,R,'facets',len(Q.fac),tot,flush=True)
if __name__=='__main__':
    from exD_load import load
    n,B1,B2,V=load(); Q,C=prepare(V,'exD.pkl'); print('prepared',len(C),flush=True)
    run_rules(Q,C,'ExD',rules=sys.argv[1].split(','))
