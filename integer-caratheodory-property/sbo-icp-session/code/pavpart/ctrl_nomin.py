"""control: drop the minimal-slack constraint on K0 -> pairs (w,u) should become capturable."""
import sys, random
from plib import *
spec=[(3,1),(2,1),(2,1),(2,1),(2,1)]; rng=random.Random(5); tot=sat=0
for it in range(40):
    X=random_family(spec,rng,tries=rng.randint(3,400),bias=(lambda r,s,c: c if r.random()<0.8 else r.randint(c,s)))
    inst=Inst(spec,X)
    if len(X)<2 or not inst.fulldim(): continue
    P=zvars(inst); K0=X[0]
    pairs=[(w,u) for w in inst.V if dist(w,K0)==1 for u in inst.V if u&w==0]; rng.shuffle(pairs)
    for w,u in pairs[:10]:
        tot+=1; s=z3.Solver(); s.add(zinterior(P,inst)); s.add(zweakcapt(P,w,inst)); s.add(zweakcapt(P,u,inst))
        if s.check()==z3.sat: sat+=1
print('control without minimality: pairs',tot,'both captured sat',sat)
