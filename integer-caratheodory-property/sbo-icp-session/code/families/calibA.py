import itertools
from fractions import Fraction as F
from famlib import *
names=['a1','a2','a3','a4','b1','b2','b3','b4']
nb="a1a2a3a4 a1a2a3b1 a1a2a3b2 a1a2a3b3 a1a2a3b4 a1a2b2b3 a1a2b2b4 a1a2b3b4 a1a3b2b3 a1a3b2b4 a1a3b3b4 a1a4b2b3 a1b1b2b3 a1b2b3b4 a2a3b2b3 a2a3b2b4 a2a3b3b4 a2a4b3b4 a2b1b3b4 a2b2b3b4 a3a4b1b2 a3b2b3b4".split()
nbm=set(sum(1<<names.index(s[i:i+2]) for i in (0,2,4,6)) for s in nb)
A=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(8),4)) if x not in nbm]
P=sorted(set(sum(1<<(i+4*s) for i,s in enumerate(ch)) for ch in itertools.product([0,1],repeat=4)))
C=sorted(set(A)&set(P)); V=[tuple((b>>i)&1 for i in range(8)) for b in C]
I=Inst(V,ineqs=candidate_ineqs(A,P,8))
y=[F(10,23),F(25,43),F(20,39),F(24,37)]; x=y+[1-t for t in y]
print('ExA dim',I.d,'hist',I.hdr['hist'],'sj',I.hdr['sj'])
print(I.test_x([x]))
