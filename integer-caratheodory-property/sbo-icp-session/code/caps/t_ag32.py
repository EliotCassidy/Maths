from lib13 import *
import sys
# AG(3,2): points = F_2^3, planes = affine 2-dim subspaces (14 of them)
pts=list(range(8))
planes=set()
for a in range(8):
  for b in range(8):
    for c in range(8):
      if len({0,b,c,b^c})==4:
        planes.add(frozenset({a,a^b,a^c,a^b^c}))
planes=[bm(tuple(sorted(P))) for P in planes]
print(len(planes))
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 0)
for k in [14,13,12,11,10,9,8,7]:
  for t in range(3 if k<14 else 1):
    X=rng.sample(planes,k)
    inst=Inst([(8,4)],X)
    r,p=py_query(inst,strong=False)
    out=[k,'fd',inst.fulldim(),'weak',r]
    if r=='sat':
      r2,p2=py_query(inst,strong=True); out+=['strong',r2]
      if r2=='sat': out+=[interior(p2,inst) and not any(true_good(p2,v,inst) for v in inst.V),[str(x) for x in p2]]
    out+=[inst_sbo(inst)]
    print(*out,flush=True)
