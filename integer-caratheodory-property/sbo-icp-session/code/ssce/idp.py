from itertools import product
from gx import Poly
def is_idp(V, maxdeg=None, Q=None):
    """V: full list of 0/1 points; Q affine lattice assumed generated (checked separately). Exact:
    every lattice point of kQ (in k*aff) is a sum of k points, k <= dim-1 (Lemma 5)."""
    if Q is None: Q = Poly(V)
    n = Q.n; d = Q.k
    if maxdeg is None: maxdeg = max(d - 1, 1)
    sums = {tuple([0]*n)}
    for k in range(1, maxdeg + 1):
        sums = {tuple(a + b for a, b in zip(s, v)) for s in sums for v in V}
        for x in product(range(k + 1), repeat=n):
            if x in sums: continue
            ok = True
            for c in Q.eqs:
                if sum(ci*xi for ci, xi in zip(c, x)) != k * sum(ci*pi for ci, pi in zip(c, Q.p0)): ok = False; break
            if not ok: continue
            for a, b, _ in Q.facets:
                if sum(ai*xi for ai, xi in zip(a, x)) > k*b: ok = False; break
            if ok: return False, (k, x)
    return True, None
