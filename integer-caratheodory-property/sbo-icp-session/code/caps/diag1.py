from lib13 import *
from fractions import Fraction as Fr
X=[263, 209, 354, 297, 163, 332, 142, 184, 282, 228, 308]; x0=209
p=[Fr(s) for s in ['13/28', '71/168', '71/168', '71/168', '71/168', '71/168', '71/168', '1/2', '1/2']]
inst=Inst([(7,3),(2,1)],X)
def show(v): return ''.join(str(e) for e in range(9) if v>>e&1)
print('X', [show(x) for x in X]); print('x0', show(x0), 'slacks', sorted((slack(p,x,inst),show(x)) for x in X)[:5])
for v in inst.V:
    if true_good(p,v,inst): print('good', show(v), 'mv', mv(p,v,inst), 'dist to x0', dist(v,x0))
