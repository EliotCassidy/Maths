import numpy as np, sympy as sp
from I_pure3 import bad, facets
def facet_normals(d,T,n):
    V=np.array([[1 if k in K else 0 for k in range(n)] for K in T])
    out=[]
    for f in facets(tuple(range(len(T))),V):
        M=sp.Matrix([list(V[i]) for i in f]+[list(d)])
        ns=M.nullspace()   # vectors orthogonal to facet sets and d -> that's not the normal; normal = complement
        # normal h: h.q=0 on facet, h not multiple of d: h in (span facet)^perp, which is span(d,h)
        P=sp.Matrix([list(V[i]) for i in f]).nullspace()
        # choose h in span P with h independent of d; reduce by d
        H=[p for p in P]
        out.append((f,'BAD' if bad(V,f) else 'good',[list(h) for h in H]))
    return out
d=(1,1,1,1,-2,-2); n=6
T=[[2, 3, 5], [1, 3, 5], [1, 2, 4], [0, 3, 4], [0, 2, 5], [0, 1, 5]]
for f,s,H in facet_normals(d,T,n): print(f,s,"facet sets",[T[i] for i in f],"perp basis",H)
