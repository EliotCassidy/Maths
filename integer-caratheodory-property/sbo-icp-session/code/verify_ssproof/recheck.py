import itertools, sys
from sbo_strict import *
names=['a1','a2','a3','a4','b1','b2','b3','b4']
nb="a1a2a3a4 a1a2a3b1 a1a2a3b2 a1a2a3b3 a1a2a3b4 a1a2b2b3 a1a2b2b4 a1a2b3b4 a1a3b2b3 a1a3b2b4 a1a3b3b4 a1a4b2b3 a1b1b2b3 a1b2b3b4 a2a3b2b3 a2a3b2b4 a2a3b3b4 a2a4b3b4 a2b1b3b4 a2b2b3b4 a3a4b1b2 a3b2b3b4".split()
nbm=set(sum(1<<names.index(s[i:i+2]) for i in (0,2,4,6)) for s in nb)
A=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(8),4)) if x not in nbm]
print('Example A M1: bases',len(A),'matroid',is_matroid(A,8),'SBO',is_sbo(A,8))
CH=[0b11110000]+[(0b1111&~(1<<i))|(1<<(4+i)) for i in range(4)]
Bm=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(8),4)) if x not in CH]
print('Example B M1: bases',len(Bm),'matroid',is_matroid(Bm,8),'SBO',is_sbo(Bm,8))
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
for line in L[1:3]:
    a=list(map(int,line.split())); bs=a[2:]
    print('Example D: rank',a[0],'bases',len(bs),'matroid',is_matroid(bs,10),'SBO',is_sbo(bs,10))
