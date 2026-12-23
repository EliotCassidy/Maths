import itertools, sys
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code')
from sbolib import sbo
import sbo_strict
# M(K4): edges 0..5 of K4, bases = spanning trees
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def tree(S):
    p=list(range(4))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for i in S:
        a,b=f(E[i][0]),f(E[i][1])
        if a==b: return False
        p[a]=b
    return True
B=[sum(1<<i for i in S) for S in itertools.combinations(range(6),3) if tree(S)]
print('MK4',sbo(B,6), sbo_strict.is_sbo(B,6))
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
for line in L[1:3]:
    a=list(map(int,line.split())); print('exD',sbo(a[2:],10), sbo_strict.is_sbo(a[2:],10))
# random tests vs python
import random
rng=random.Random(1)
for t in range(30):
    n=7; r=3
    allS=[sum(1<<i for i in S) for S in itertools.combinations(range(n),r)]
    # random paving: remove random lines
    Bs=[x for x in allS if rng.random()<0.85]
    res=sbo(Bs,n)
    if res=='NOTMATROID': continue
    print(res[:6], sbo_strict.is_matroid(Bs,n) and sbo_strict.is_sbo(Bs,n))
