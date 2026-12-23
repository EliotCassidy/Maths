import sys, random
from plib import *
spec=[(2,1)]*5; rng=random.Random(1); f=0; tot=0
for it in range(30):
    X=random_family(spec,rng,tries=rng.randint(5,40),bias=lambda r,s,c:c)
    inst=Inst(spec,X)
    if not inst.fulldim(): continue
    tot+=1
    r,p=py_query(inst,strong=True)
    if r=='sat':
        f+=1; assert interior(p,inst) and not any(true_good(p,v,inst) for v in inst.V)
print('control sparse binary m=5: codes',tot,'strong PY fails',f)
