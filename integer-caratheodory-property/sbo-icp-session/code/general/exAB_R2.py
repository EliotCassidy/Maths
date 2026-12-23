import itertools
exec(open('exAB.py').read().split("for lab,M in")[0])
from rules2 import test as test_R2
for lab,M in (('ExampleA',A),('ExampleB',Bm)):
    V=[tuple((x>>i)&1 for i in range(4)) for x in sorted(set(M)&P)]; test_R2(V,lab,rules=('R2','R2s'))
Xw=[sum(((int(s[k]))<<k) for k in range(5)) for s in ['00000','11100','11010','00110','10001','01001','00101']]
V=[tuple((v>>k)&1 for k in range(5)) for v in range(32) if v not in Xw]; test_R2(V,'omega-witness',rules=('R2','R2s'))
