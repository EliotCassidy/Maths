"""Exact verification of counterexample 1 to the Leaf Lemma."""
import itertools, sympy, networkx as nx, numpy as np
from leaf_lib import is_tu, packings, structure, affine_dim, matrix, strict_lp
Tedges=[(1,5),(1,6),(1,10),(6,8),(7,8),(3,8),(3,9)]   # T' (rest of T irrelevant)
T=nx.Graph(Tedges)
subs=[frozenset(s) for s in ([3,7,8,9],[1,3,6,7,8,10],[1,5,6,8,10],[1,5],[6,7,8],[1,3,6,7,8,9])]
rows=[1,5,6,7,9,10]
A=sympy.Matrix(matrix(rows,subs).tolist()); print(A); print("det",A.det()); print("2A^-1=",2*A.inv())
# exact mnTU: all proper minors in {0,+-1}
ok=True
for t in range(1,6):
    for R in itertools.combinations(range(6),t):
        for C in itertools.combinations(range(6),t):
            if abs(A.extract(list(R),list(C)).det())>1: ok=False
print("all proper minors unimodular:",ok)
Tp,L,I,Sig=structure(T,rows); print("L",L,"I",I,"Sigma",Sig)
for l in L: print("rows V(T')\\{%d} TU:"%l, is_tu(matrix([v for v in Tp if v!=l],subs)))
P=packings(T,rows,subs); print([(p,sorted(U)) for p,U in P])
print("affine dim of U-vectors",affine_dim([[1 if l in U else 0 for l in L] for _,U in P]),"|L|",len(L))
print("strict LP t*",strict_lp(T,rows,subs))
