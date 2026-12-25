"""R5: if the minimal-lattice-slack facet Phi0 is a coordinate facet {x_e=c} (as a vertex set), then the split at e
alone must cover; otherwise splits with one side inside Phi0 (=R2s).  Exact z3 per facet region."""
import sys, itertools
from gpoly import *
from rules import rule_query
from rules2 import light
def coord_of(Q,Phi):
    n=len(Q.V[0]); out=[]
    for e in range(n):
        for c in (0,1):
            S=frozenset(i for i,v in enumerate(Q.V) if v[e]==c)
            if S==Phi and len(S)<len(Q.V): out.append(e)
    return out
def split_at(Q,G0,G1,e):
    a={Q.V[i][e] for i in G0}; b={Q.V[i][e] for i in G1}; return len(a)==1 and len(b)==1 and a!=b
def test5(V,label):
    Q=Poly(V); Q.face_lattice(); C=light(Q,full_joins(Q)); tot={}; 
    for Phi in Q.fac:
        es=coord_of(Q,Phi)
        if es: sel=[(G0,G1) for G0,G1,ix,t in C if any(split_at(Q,G0,G1,e) for e in es)]; kind='coord'
        else: sel=[(G0,G1) for G0,G1,ix,t in C if 'SS' in t and (G0<=Phi or G1<=Phi)]; kind='rank'
        r,y=rule_query(Q,[join_facets(Q,G0,G1) for G0,G1 in sel],Phi)
        tot[(kind,r)]=tot.get((kind,r),0)+1
        if r=='sat': print(label,'R5 FAIL',kind,es,'facet',Q.fac[Phi],'witness x=',[str(t) for t in Q.ch.from_chart(y)],flush=True)
    print(label,'dim',Q.d,'R5',tot,flush=True)
if __name__=='__main__':
    exec(open('exAB.py').read().split("for lab,M in")[0])
    for lab,M in (('ExampleA',A),('ExampleB',Bm)):
        test5([tuple((x>>i)&1 for i in range(4)) for x in sorted(set(M)&P)],lab)
    Xw=[sum(((int(s[k]))<<k) for k in range(5)) for s in ['00000','11100','11010','00110','10001','01001','00101']]
    test5([tuple((v>>k)&1 for k in range(5)) for v in range(32) if v not in Xw],'omega-witness')
    from cands import cands
    for idx in (9,0,4,7):
        name,n,A_,B_=cands()[idx]; Cc=sorted(set(A_)&set(B_)); test5([tuple((b>>i)&1 for i in range(n)) for b in Cc],name)
