import random,itertools; from fractions import Fraction as Fr; from partner import run
pts=[(a,b) for a in range(3) for b in range(3)]
AG=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3) if not all(sum(pts[i][k] for i in c)%3==0 for k in (0,1))]
rng=random.Random(2)
print('AG(2,3), p=(1/3)^9:',run(AG,9,3,[Fr(1,3)]*9,60,rng))
