import itertools
from sbo_strict import is_sbo,is_matroid
# K4 edges 0..5: 01,02,03,12,13,23 ; bases = spanning trees
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def tree(s):
    par=list(range(4))
    def f(a):
        while par[a]!=a: a=par[a]
        return a
    for i in s:
        a,b=map(f,E[i])
        if a==b: return False
        par[a]=b
    return True
B=[sum(1<<i for i in s) for s in itertools.combinations(range(6),3) if tree(s)]
print('M(K4) bases',len(B),'matroid',is_matroid(B,6),'SBO',is_sbo(B,6))
