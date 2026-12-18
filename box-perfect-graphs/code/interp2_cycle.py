import itertools, sys
from mntu import *
from constructions import cycle_matrix
from solver import xs_vectors
from interp2 import interp2
def search(m):
    A = cycle_matrix(m); Ainv = inverse_frac(A); n, EA = column_graph(A)
    for R in itertools.combinations(range(m), 3):
        X = xs_vectors(A, Ainv, R)
        if len(X) < 4: continue
        forb = set()
        for s, x in X.items():
            sup = [j for j in range(m) if x[j]]; forb |= set(itertools.combinations(sup, 2))
        free = [p for p in itertools.combinations(range(m), 2) if p not in EA and p not in forb]
        for k in range(len(free) + 1):
            for add in itertools.combinations(free, k):
                H = set(EA) | set(add)
                if not is_perfect(n, H): continue
                M, nG, EG = build_extension(A, R, H)
                if not is_perfect(nG, EG): continue
                ok2, rowsmax, extra = interp2(A, R, H)
                if ok2: return R, sorted(add)
    return None
for m in map(int, sys.argv[1:]): print("C_%d" % m, "Interpretation II with r=3:", search(m), flush=True)
