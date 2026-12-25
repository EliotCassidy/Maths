"""Exceptional configuration: one ternary block k=0 (x0_k=0, g=1 [mu, minimal off entry], h=2), binary blocks.
x = (2; 1 on A'), x' = (h'; 1 on D') with classes a=|A'&D'|, b=|A'-D'|, c=|D'-A'|, r rest.
Query: X={x0,x,x'} distance>=2, x0 min slack, interior, p01<=p02, x captures w=(1;0), x' captures w'=(2;0)."""
import sys, itertools
from z3 import *
from kp_rules import dist
N=int(sys.argv[1]); res=[]
for a in range(N+1):
  for b in range(N+1-a):
    for c in range(N+1-a-b):
      if a+b<2: continue
      for r in (0,1,2):
        mb=a+b+c+r; m=1+mb; sizes=[3]+[2]*mb
        Ap=list(range(1,1+a+b)); Dp=list(range(1,1+a))+list(range(1+a+b,1+a+b+c))
        x0=tuple([0]*m); x=tuple([2]+[1 if j in Ap else 0 for j in range(1,m)])
        for hp in (0,1,2):
          xp=tuple([hp]+[1 if j in Dp else 0 for j in range(1,m)])
          X=[x0,x,xp]
          if any(dist(u,v)<2 for u,v in itertools.combinations(X,2)): continue
          w=tuple([1]+[0]*mb); wp=tuple([2]+[0]*mb)
          if dist(w,x)<3 or dist(wp,xp)<3: continue
          P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
          def sl(y): return Sum([1-P[k][y[k]] for k in range(m)])-1
          def capt(v,y):
              d=dist(v,y); return And([sl(y)<(d-1)*P[k][v[k]] for k in range(m) if v[k]!=y[k]])
          S=Solver()
          for k in range(m): S.add(Sum(P[k])==1); S.add([P[k][i]>0 for i in range(sizes[k])])
          S.add([sl(y)>0 for y in X]); S.add([sl(x0)<=sl(y) for y in X]); S.add(P[0][1]<=P[0][2])
          S.add(capt(w,x)); S.add(capt(wp,xp))
          if S.check()==sat:
              M=S.model(); print('SAT a,b,c,r,hp',a,b,c,r,hp,[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)],flush=True)
              res.append((a,b,c,r,hp))
print('done N',N,'sat cases',len(res))
