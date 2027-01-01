"""Exact check of the primitive witnesses of cells_REPORT.md.
For a matroid M and an integer vector w=D*x it is shown that no matroid M' with bases(M') a proper
subset of bases(M), x in B(M') and M' SBO exists. SAT model: one variable per base of M, clauses for
basis exchange and for every rank demand r'(S)>=x(S). Models that are not SBO are excluded by a
valid clause. Needs python-sat. Shares no code with primitive.cpp, which
enumerates all types on at most eight elements."""
import json, sys
from itertools import combinations, permutations
from pysat.solvers import Cadical153
def strong_fail(B, n):
    """None if SBO, else (a,b,Z): a,b bases, and every bijection meets a nonbase in Z."""
    L = sorted(B)
    for a, b in combinations(L, 2):
        P = [1 << i for i in range(n) if (a & ~b) >> i & 1]; Q = [1 << i for i in range(n) if (b & ~a) >> i & 1]
        if len(P) < 2: continue
        Z = set()
        for q in permutations(Q):
            z = None
            for t in range(1, (1 << len(P)) - 1):
                s = a
                for i in range(len(P)):
                    if t >> i & 1: s ^= P[i] | q[i]
                if s not in B: z = s; break
            if z is None: break
            Z.add(z)
        else: return a, b, Z
    return None
def proper_cell(n, r, B, w, D):
    B = set(B); var = {b: i + 1 for i, b in enumerate(sorted(B))}; s = Cadical153()
    for a in B:                                             # exchange
        for b in B:
            for p in range(n):
                if (a & ~b) >> p & 1:
                    s.add_clause([-var[a], -var[b]] + [var[c] for q in range(n) if (b & ~a) >> q & 1 for c in [a ^ 1 << p | 1 << q] if c in B])
    for S in range(1, 1 << n):
        need = -(-sum(w[i] for i in range(n) if S >> i & 1) // D)
        s.add_clause([var[b] for b in B if bin(b & S).count("1") >= need])
    s.add_clause([-v for v in var.values()]); k = 0
    while s.solve():
        m = s.get_model(); M = {b for b in B if m[var[b] - 1] > 0}; f = strong_fail(M, n)
        if f is None: return M, k
        a, b, Z = f; k += 1; s.add_clause([-var[a], -var[b]] + [var[z] for z in Z if z in B])
    return None, k
def check(d):
    n, r, non, x, D = d["n"], d["r"], set(d["nonbases"]), d["x"], d["D"]
    B = [b for b in range(1 << n) if bin(b).count("1") == r and b not in non]; BS = set(B)
    assert sum(x) == r * D and strong_fail(BS, n) is None
    assert all(any(a ^ 1 << p | 1 << q in BS for q in range(n) if (b & ~a) >> q & 1) for a in B for b in B for p in range(n) if (a & ~b) >> p & 1)
    for S in range(1, 1 << n): assert sum(x[i] for i in range(n) if S >> i & 1) <= D * max(bin(b & S).count("1") for b in B)
    M, k = proper_cell(n, r, B, x, D); assert M is None, d
    return len(B)
if __name__ == "__main__":                                  # args: file shard shards
    import os
    here = os.path.dirname(os.path.abspath(__file__)); name = sys.argv[1]; sh, N = int(sys.argv[2]), int(sys.argv[3])
    L = [json.loads(l) for l in open(os.path.join(here, name))]
    sizes = [check(d) for d in L[sh::N]]
    print(f"{name} shard {sh}/{N}: {len(sizes)} SBO matroids with a point in no proper SBO cell, {min(sizes)} to {max(sizes)} bases")
    if sh == 0:
        B = [b for b in range(16) if bin(b).count("1") == 2]
        M, k = proper_cell(4, 2, B, [1, 1, 1, 1], 2); assert M; print("control: the centre of U_2,4 has a proper SBO cell")
