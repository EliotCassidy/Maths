"""Independent randomized test of Theorem Y (written from scratch, not using leaf_* code).
Random tree T, random family F of non-empty subtrees (repetitions allowed), random I ⊆ V(T)
satisfying (N): S(x) nonempty for x in I, and no x in I, y in V(T) with S(x) ⊊ S(y).
Check (Y1): each member in some exact cover; (Y2): exact covers affinely span H(I)."""
import random, itertools, sys, numpy as np, networkx as nx
def rand_subtree(T, rng):
    nodes = list(T); start = rng.choice(nodes); S = {start}; target = rng.randint(1, len(nodes))
    frontier = set(T[start])
    while len(S) < target and frontier:
        v = rng.choice(sorted(frontier)); S.add(v); frontier |= set(T[v]); frontier -= S
    return frozenset(S)
def exact_covers(F, I):
    out = []; m = len(F)
    def bt(j, used, chosen):
        if j == m:
            if I <= used: out.append(tuple(chosen))
            return
        bt(j + 1, used, chosen)
        if not (F[j] & used): chosen.append(j); bt(j + 1, used | F[j], chosen); chosen.pop()
    bt(0, frozenset(), []); return out
def check(seed):
    rng = random.Random(seed); n = rng.randint(2, 8)
    T = nx.random_labeled_tree(n, seed=seed) if hasattr(nx, "random_labeled_tree") else nx.random_tree(n, seed=seed)
    F = [rand_subtree(T, rng) for _ in range(rng.randint(1, 9))]
    S = {x: frozenset(j for j, f in enumerate(F) if x in f) for x in T}
    I = frozenset(x for x in T if rng.random() < 0.5)
    if any(not S[x] for x in I): return None
    if any(S[x] < S[y] for x in I for y in T): return None
    C = exact_covers(F, I); m = len(F)
    y1 = all(any(j in c for c in C) for j in range(m)) and len(C) > 0
    # (Y2): affine dim of covers == m - rank(rows of I)
    R = np.array([[1 if j in S[x] else 0 for j in range(m)] for x in I]) if I else np.zeros((0, m))
    target = m - (np.linalg.matrix_rank(R) if len(I) else 0)
    P = np.array([[1 if j in c else 0 for j in range(m)] for c in C])
    d = -1 if len(P) == 0 else (0 if len(P) == 1 else np.linalg.matrix_rank(P[1:] - P[0]))
    return y1, d == target
if __name__ == "__main__":
    N = int(sys.argv[1]); tested = f1 = f2 = 0
    for s in range(N):
        r = check(s)
        if r is None: continue
        tested += 1; f1 += (not r[0]); f2 += (not r[1])
        if not (r[0] and r[1]): print("FAILURE seed", s, r)
    print("instances satisfying (N):", tested, " (Y1) failures:", f1, " (Y2) failures:", f2)
