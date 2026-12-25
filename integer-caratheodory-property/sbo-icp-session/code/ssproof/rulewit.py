import sys
from kcube import *
m=5; thr=3; mask=int(sys.argv[1]); e=int(sys.argv[2])
X=mask2set(mask,m); P=[z3.Real('p%d'%i) for i in range(m)]
def sc(e,b): return [x for x in X if (x>>e)&1==b]
def ob(e,b): S=sc(e,b); return any(pc(x^y)>=thr for x in S for y in S if x<y)
def om(e):
    sides=[b for b in (0,1) if ob(e,b)]
    if not sides: return z3.RealVal(-1)
    ws=[(1-P[e]) if b==0 else P[e] for b in sides]
    return ws[0] if len(ws)==1 else z3.If(ws[0]>ws[1],ws[0],ws[1])
W=[om(f) for f in range(m)]
s=z3.Solver(); s.add(intQ_z3(X,m,P)); s.add(z3.And([W[e]<W[f] for f in range(m) if f!=e]))
for f0,f1,ix,B0,B1 in joins(X,m,e):
    if ix==1: s.add(z3.Not(lin_z3(join_relint(f0,f1,X,m,e),P)))
print(s.check()); md=s.model(); p=[Fr(str(md.eval(x,model_completion=True).as_fraction())) for x in P]
print('X (bit i = coord i):',[format(x,'05b')[::-1] for x in X]); print('p=',[str(a) for a in p])
print('omega:',[str(md.eval(w,model_completion=True)) for w in W])
# which coordinates are good at p
for f in range(m):
    good=any(ix==1 and all((lambda v:(v==0) if k=='=' else (v>0))(sum(ai*pi for ai,pi in zip(a,p))+c) for a,c,k in join_relint(f0,f1,X,m,f)) for f0,f1,ix,B0,B1 in joins(X,m,f))
    print('coord',f,'good vertex at p:',good)
