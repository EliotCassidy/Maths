"""Test Theorem Y with multisets (duplicate subtrees allowed), larger trees.
Y: T tree, F family (multiset) of nonempty subtrees, I subset V(T); if S(x) != {} for x in I and no x in I, y in V(T)
with S(x) < S(y) strictly, then every member of F is in some exact cover of I and aff(exact covers) = {y: A_I y = 1}."""
import random, sys, sympy
from leaf_lib import rand_tree, rand_subtree
from leaf_conjY import covers
rng = random.Random(int(sys.argv[1])); st = {}
def inc(k): st[k] = st.get(k, 0) + 1
for it in range(int(sys.argv[2])):
    n = rng.randint(2, 12); T = rand_tree(n, rng)
    F = [rand_subtree(T, rng, rng.randint(1, max(1, n // 2))) for _ in range(rng.randint(1, 10))]
    F += [F[rng.randrange(len(F))] for _ in range(rng.randint(0, 2))]       # duplicates
    I = frozenset(rng.sample(range(n), rng.randint(0, n)))
    S = {x: frozenset(j for j, s in enumerate(F) if x in s) for x in T}
    dom = any(not S[x] for x in I) or any(S[x] < S[y] for x in I for y in T)
    C = covers(I, F)
    used = set(j for c in C for j in c)
    AI = sympy.Matrix([[1 if x in s else 0 for s in F] for x in sorted(I)]) if I else sympy.zeros(0, len(F))
    pts = [[1 if j in c else 0 for j in range(len(F))] for c in C]
    d = (sympy.Matrix([[a - b for a, b in zip(p, pts[0])] for p in pts]).rank() if len(pts) > 1 else 0) if pts else -1
    full = (d == len(F) - AI.rank())
    inc(('dominated', dom, 'Y1', len(used) == len(F), 'Y2', full))
print(st)
