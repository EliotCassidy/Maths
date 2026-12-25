"""Rule R2 / R2s tests on arbitrary vertex sets (light classification: PY, SS tags only)."""
import sys, pickle, os, random, itertools
from gpoly import *
from rules import rule_query
def light(Q, J):
    n=len(Q.V[0]); out=[]
    for G0,G1,ix in J:
        if ix!=1: continue
        tags=set()
        if (len(G0)==1 and G1 in Q.fac) or (len(G1)==1 and G0 in Q.fac): tags.add('PY')
        for e in range(n):
            v0={Q.V[i][e] for i in G0}; v1={Q.V[i][e] for i in G1}
            if len(v0)==1 and len(v1)==1 and v0!=v1: tags.add('SS')
        out.append((G0,G1,ix,tags))
    return out
def test(V,label,rules=('R2','R2s')):
    Q=Poly(V); Q.face_lattice(); C=light(Q,full_joins(Q)); res={}
    for R in rules:
        tot={}
        for Phi in Q.fac:
            if R=='R2': sel=[(G0,G1) for G0,G1,ix,t in C if G0<=Phi or G1<=Phi]
            elif R=='R2s': sel=[(G0,G1) for G0,G1,ix,t in C if 'SS' in t and (G0<=Phi or G1<=Phi)]
            elif R=='SSall': sel=[(G0,G1) for G0,G1,ix,t in C if 'SS' in t]
            r,y=rule_query(Q,[join_facets(Q,G0,G1) for G0,G1 in sel],Phi)
            tot[r]=tot.get(r,0)+1
            if r=='sat': print(label,R,'facet',Q.fac[Phi],'witness',[str(t) for t in Q.ch.from_chart(y)],flush=True)
        res[R]=tot
    print(label,'dim',Q.d,'verts',len(V),'facets',len(Q.fac),res,flush=True)
if __name__=='__main__':
    sys.path.insert(0,'.')
    from pav import random_code, Xset
    rng=random.Random(int(sys.argv[1])); m=int(sys.argv[2]); N=int(sys.argv[3])
    for t in range(N):
        X=random_code(m,rng,tries=rng.randint(5,40),maxfree=rng.choice([0,1,2]))
        Xs=Xset(X,m); V=[tuple((v>>k)&1 for k in range(m)) for v in range(1<<m) if v not in Xs]
        test(V,'pav m=%d #X=%d'%(m,len(X)))
