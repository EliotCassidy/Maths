"""Every matroid of rank three on six elements: if two complementary bases have no strong ordering, it is M(K4)."""
from itertools import combinations,permutations
from pysat.solvers import Solver
from examples import strong,k4minors
R=[frozenset(c) for c in combinations(range(6),3)]; v={b:i+1 for i,b in enumerate(R)}; S=Solver(name="cadical153")
A,C=frozenset((0,1,2)),frozenset((3,4,5)); S.add_clause([v[A]]); S.add_clause([v[C]])
for X in R:
    for Y in R:
        if len(X-Y)>1:
            for x in X-Y: S.add_clause([-v[X],-v[Y]]+[v[(X-{x})|{y}] for y in Y-X])
n=bad=0
while S.solve():
    m=S.get_model(); B={b for b in R if m[v[b]-1]>0}; n+=1; S.add_clause([-t for t in m[:20]])
    if not strong(B,A,C): bad+=1; assert k4minors(B,6)==1
print("matroids with two fixed complementary bases",n,"without a strong ordering",bad,"all M(K4)")
