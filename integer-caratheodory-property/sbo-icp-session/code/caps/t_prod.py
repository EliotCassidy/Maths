from lib13 import *
import sys, time
rng=random.Random(1)
F=[bm(t) for t in FANO]
pi=list(range(7)); rng.shuffle(pi)
F2=[bm(tuple(pi[i] for i in t),7) for t in FANO]
X=[a|b for a in F for b in F2]
spec=[(7,3),(7,3)]
t0=time.time()
inst=Inst(spec,X); print(len(inst.M2B),len(inst.V),inst.fulldim(),flush=True)
r,p=py_query(inst,strong=False,timeout=1500000)
print('weak',r,time.time()-t0,flush=True)
if r=='sat':
  r2,p2=py_query(inst,strong=True,timeout=1500000); print('strong',r2,[str(x) for x in p2] if p2 else None)
  if r2=='sat': print(interior(p2,inst), any(true_good(p2,v,inst) for v in inst.V))
