from lib import *
import pickle, z3
R=pickle.load(open('run4.pkl','rb')); P=cube_pts(4)
cube3=frozenset(cube_pts(3))
def is_cma(S):
    if len(S)!=6: return False
    M=cube3-S; a,b=list(M); return all(x+y==1 for x,y in zip(a,b))
def lvl(V,e,b): return frozenset(tuple(x for i,x in enumerate(v) if i!=e) for v in V if v[e]==b)
def weight(V,e,X):
    sides=[b for b in (0,1) if is_cma(lvl(V,e,b))]
    if not sides: return z3.RealVal(-1)
    ws=[(1-X[e]) if b==0 else X[e] for b in sides]
    return ws[0] if len(ws)==1 else z3.If(ws[0]>ws[1],ws[0],ws[1])
fails=[]
for m,r in R.items():
    if r['tag']!='idp' or all(u is None for u in r['per']): continue
    V=[P[i] for i in range(16) if m>>i&1]
    X=[z3.Real('x%d'%i) for i in range(4)]
    W=[weight(V,e,X) for e in range(4)]
    for e in range(4):
        if r['per'][e] is None: continue
        s=z3.Solver(); s.add(relint_expr(V,X))
        s.add(z3.And([W[e]<=W[f] for f in range(4)]))   # e is a (weak) minimiser
        for G0,G1,ix in joins_at(V,e):
            if ix==1: s.add(z3.Not(relint_expr(G0+G1,X)))
        res=s.check(); print(m,e,res)
        if res==z3.sat: fails.append((m,e,s.model()))
print('fails',len(fails))
