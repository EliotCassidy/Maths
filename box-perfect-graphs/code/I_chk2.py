import numpy as np, sys, itertools
from I_pure3 import has_bad_proper_face, bad, facets
d=(1,1,1,1,-2,-2); n=6
for T in ([[2, 3, 5], [1, 3, 5], [1, 2, 4], [0, 3, 4], [0, 2, 5], [0, 1, 5]],[[2, 3, 5], [1, 3, 5], [1, 2, 4], [0, 3, 4], [0, 2, 5], [0, 1, 4]]):
    V=np.array([[1 if k in K else 0 for k in range(n)] for K in T])
    fs=facets(tuple(range(len(T))),V)
    print(T); print("  facets:",[(f,'BAD' if bad(V,f) else 'good') for f in fs])
    print("  bad proper face:",has_bad_proper_face(V,tuple(range(len(T)))))
