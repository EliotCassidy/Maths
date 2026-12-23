"""Examples A, B (code/checkA.py, checkB.py; SBO strict-checked) and the omega-witness code of ssproof Thm 10(e):
menus PY/SS/J and coordinate rules Rc1/Rc2, exact."""
import itertools, sys
from sbolib import sbo
from menu import run
from ruleC import test
names=['a1','a2','a3','a4','b1','b2','b3','b4']
nb="a1a2a3a4 a1a2a3b1 a1a2a3b2 a1a2a3b3 a1a2a3b4 a1a2b2b3 a1a2b2b4 a1a2b3b4 a1a3b2b3 a1a3b2b4 a1a3b3b4 a1a4b2b3 a1b1b2b3 a1b2b3b4 a2a3b2b3 a2a3b2b4 a2a3b3b4 a2a4b3b4 a2b1b3b4 a2b2b3b4 a3a4b1b2 a3b2b3b4".split()
nbm=set(sum(1<<names.index(s[i:i+2]) for i in (0,2,4,6)) for s in nb)
A=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(8),4)) if x not in nbm]
CH=[0b11110000]+[(0b1111&~(1<<i))|(1<<(4+i)) for i in range(4)]
Bm=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(8),4)) if x not in CH]
P=set(sum(1<<(i+4*s) for i,s in enumerate(ch)) for ch in itertools.product([0,1],repeat=4))
for lab,M in (('ExampleA',A),('ExampleB',Bm)):
    print(lab,'M1 strict SBO:',sbo(M,8),flush=True)
    V=[tuple((x>>i)&1 for i in range(4)) for x in sorted(set(M)&P)]   # rainbow chart: y_k = [a_k chosen]
    run(V,lab,menus=('PY','SS','J')); test(V,lab)
Xw=[0b00000,0b00111,0b01011,0b01100,0b10001,0b10010,0b10100]   # bit k = coordinate k ; 00000,11100,11010,00110,10001,01001,00101
Xw=[sum(((int(s[k]))<<k) for k in range(5)) for s in ['00000','11100','11010','00110','10001','01001','00101']]
V=[tuple((v>>k)&1 for k in range(5)) for v in range(32) if v not in Xw]
run(V,'omega-witness K m=5',menus=('PY','SS','J')); test(V,'omega-witness K m=5')
