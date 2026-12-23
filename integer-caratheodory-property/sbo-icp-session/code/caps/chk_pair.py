import sys
from lib13 import *
from fractions import Fraction as Fr
spec=[(5,2),(2,1)]
for l in open('logs/pair_0_5_2_2_1.log'):
    if not l.startswith('SAT'): continue
    a=l.split(']',1); X=eval(a[0][4:]+']'); rest=a[1].split('[')
    x0,w,u=map(int,rest[0].split()); p=[Fr(s) for s in eval('['+rest[1])]
    inst=Inst(spec,X)
    ok = interior(p,inst) and all(slack(p,x0,inst)<=slack(p,h,inst) for h in X) and pc(w&~x0)==1 and u&w==0 and w in inst.V and u in inst.V
    print(ok, true_good(p,w,inst), true_good(p,u,inst), captured_by(p,w,inst), captured_by(p,u,inst), 'mv', mv(p,w,inst), mv(p,u,inst), [bin(v) for v in (x0,w,u)])
    break
