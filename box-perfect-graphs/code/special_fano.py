"""3-dimensional simplex faces: by Grassmann-Pluecker duality a face F = conv(S0..S3) is non-equimodular iff
D = [S1-S0; S2-S0; S3-S0] is.  D's column for vertex v depends only on its membership class
(7 classes mod complement: 4 singletons {i}, 3 pair-splits ij|kl).  Enumerate all 2^7 class sets."""
import itertools, numpy as np
from special_lib import maxminor_values
cls = [v for v in itertools.product([0, 1], repeat=4) if v[0] == 0 and any(v)]   # representatives with p0 = 0
name = {v: ("pair" if sum(v) == 2 else "single") for v in cls}
bad = []
for r in range(1, 8):
    for T in itertools.combinations(cls, r):
        D = np.array([[p[i] - p[0] for p in T] for i in range(1, 4)])
        if np.linalg.matrix_rank(D) < 3: continue
        if len(maxminor_values(D)) > 1: bad.append(T)
pairs = [v for v in cls if sum(v) == 2]
claim = all((set(pairs) <= set(T) and len(T) >= 4) for T in bad)
full = [T for r in range(4, 8) for T in itertools.combinations(cls, r) if set(pairs) <= set(T)]
print("bad class sets:", len(bad), "| claim 'bad iff all 3 pair classes + >=1 singleton class':", claim and len(full) == len(bad))
