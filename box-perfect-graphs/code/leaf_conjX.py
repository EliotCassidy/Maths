"""Test Conjecture X: tree T, family F of subtrees, I subset V(T).  If no x in I has S(x) strictly
contained in S(y) for some node y, then I has an exact cover by pairwise disjoint members of F."""
import random, sys, networkx as nx
from leaf_lib import rand_tree, rand_subtree
def exact_cover(I, F):
    I = set(I)
    def rec(rem, used):
        if not rem: return True
        r = min(rem)
        for s in F:
            if r in s and not (s & used) and True:
                if rec(rem - s, used | s): return True
        return False
    return rec(I, frozenset())
rng = random.Random(int(sys.argv[1])); bad = 0; tested = 0
for it in range(int(sys.argv[2])):
    n = rng.randint(3, 11); T = rand_tree(n, rng)
    F = list({rand_subtree(T, rng, rng.randint(1, max(1, n // 2))) for _ in range(rng.randint(2, 9))})
    I = set(rng.sample(range(n), rng.randint(1, n)))
    S = {x: frozenset(j for j, s in enumerate(F) if x in s) for x in T}
    if any(S[x] < S[y] for x in I for y in T): continue
    tested += 1
    if not exact_cover(I, F):
        bad += 1
        if bad <= 3: print("COUNTEREXAMPLE", sorted(T.edges()), sorted(I), [sorted(s) for s in F])
print("tested", tested, "bad", bad)
