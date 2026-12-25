import sys, pickle
from kcube import *
m=5; thr=int(sys.argv[1]); part=int(sys.argv[2]); npart=int(sys.argv[3])
R=pickle.load(open('ss5_all.pkl','rb'))
P=[z3.Real('p%d'%i) for i in range(m)]
def slice_code(X,e,b): return [x for x in X if (x>>e)&1==b]
def obstructed(X,e,b):
    S=slice_code(X,e,b); return any(pc(x^y)>=thr for x in S for y in S if x<y)
def omega(X,e):
    sides=[b for b in (0,1) if obstructed(X,e,b)]
    if not sides: return z3.RealVal(-1)
    ws=[(1-P[e]) if b==0 else P[e] for b in sides]
    return ws[0] if len(ws)==1 else z3.If(ws[0]>ws[1],ws[0],ws[1])
jobs=[(mask,e) for mask,r in sorted(R.items()) for e in range(m) if r['per'][e] is not None]
for idx,(mask,e) in enumerate(jobs):
    if idx%npart!=part: continue
    X=mask2set(mask,m)
    ob=[obstructed(X,e,b) for b in (0,1)]
    W=[omega(X,f) for f in range(m)]
    s=z3.Solver(); s.set('timeout',1800000); s.add(intQ_z3(X,m,P)); s.add(z3.And([W[e]<=W[f] for f in range(m)]))
    for f0,f1,ix,B0,B1 in joins(X,m,e):
        if ix==1: s.add(z3.Not(lin_z3(join_relint(f0,f1,X,m,e),P)))
    res=s.check()
    print(mask,e,'X0',sorted(format(x,'05b') for x in slice_code(X,e,0)),'X1',sorted(format(x,'05b') for x in slice_code(X,e,1)),'obstructed',ob,'rule',res,flush=True)
