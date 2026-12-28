"""Independent verification of gammoid covers.  No code shared with gc.cpp.

usage: check.py TYPES CERT N R [START STEP]
For each certified type: recompute every gammoid from its presentation by augmenting paths,
check that its bases are bases of M, and prove over the rationals that the polytopes cover B(M).
The covering proof is a branch and bound with Fractions-free exact simplex on integers (Bland's rule),
working with the values of all 2^N subset sums through rank tables, not with facets."""
import sys
from fractions import Fraction as F
from itertools import combinations
if not __debug__: raise SystemExit("enable assertions")

def matchable(rows):
    mate = {}
    def aug(u, seen):
        for j in rows[u]:
            if j not in seen:
                seen.add(j)
                if j not in mate or aug(mate[j], seen):
                    mate[j] = u
                    return True
        return False
    return all(aug(u, set()) for u in range(len(rows)))

def ranks(B, n):
    r = [0] * (1 << n)
    for b in B: r[b] = b.bit_count()
    # rank = largest part of a base inside the set
    ind = [False] * (1 << n)
    for b in B: ind[b] = True
    for x in reversed(range(1 << n)):
        if not ind[x]: ind[x] = any(ind[x | 1 << e] for e in range(n) if not x >> e & 1)
    for x in range(1, 1 << n):
        r[x] = x.bit_count() if ind[x] else max(r[x & ~(1 << e)] for e in range(n) if x >> e & 1)
    return r

def strictly_feasible(rows, n):
    """Is there x with a.x > 0 for all integer rows a?  Gordan: otherwise a nonnegative
    combination of the rows vanishes.  Maximise t with a.x >= t, |x| bounded, by exact simplex
    on the dual side: look for y >= 0, sum y = 1, y A = 0.  Returns a point x or None."""
    # Phase one tableau for A^T y = 0, 1 y = 1, artificial basis; exact fractions, Bland's rule.
    m = len(rows)
    T = [[F(rows[j][i]) for j in range(m)] + [F(0)] for i in range(n)] + [[F(1)] * m + [F(1)]]
    k = n + 1
    inv = [[F(int(i == j)) for j in range(k)] for i in range(k)]
    basis = [m + i for i in range(k)]
    z = [sum(T[i][j] for i in range(k)) for j in range(m + 1)]
    u = [F(1)] * k                                  # multipliers of the equations
    while True:
        j = next((j for j in range(m) if z[j] > 0), None)
        if j is None: break
        i = min((i for i in range(k) if T[i][j] > 0), key=lambda i: (T[i][m] / T[i][j], basis[i]))
        q = T[i][j]
        T[i] = [a / q for a in T[i]]; inv[i] = [a / q for a in inv[i]]
        for h in range(k):
            if h != i and T[h][j]:
                c = T[h][j]
                T[h] = [a - c * b for a, b in zip(T[h], T[i])]; inv[h] = [a - c * b for a, b in zip(inv[h], inv[i])]
        c = z[j]
        z = [a - c * b for a, b in zip(z, T[i])]; u = [a - c * b for a, b in zip(u, inv[i])]
        basis[i] = j
    if z[m] == 0:
        y = {basis[i]: T[i][m] for i in range(k) if basis[i] < m}
        assert all(v >= 0 for v in y.values()) and sum(y.values()) == 1
        assert all(sum(v * rows[j][i] for j, v in y.items()) == 0 for i in range(n))
        return None
    x = [-a for a in u[:n]]
    assert all(sum(a * b for a, b in zip(r, x)) > 0 for r in rows)
    return x

def covers(M, cells, n, r):
    RM = ranks(M, n)
    full = (1 << n) - 1
    row = lambda S, k: tuple(k - r * (S >> e & 1) for e in range(n))      # r times (k t - x(S)), t = x(E)/r
    start = [tuple(int(e == i) for e in range(n)) for i in range(n)]
    for S in range(1, full):
        if RM[S] < min(S.bit_count(), r):
            start.append(row(S, RM[S]))
    start += [row(1 << e, 1) for e in range(n)]
    cut = []
    for c in cells:
        R = ranks(c, n)
        low = [S for S in range(1, full) if R[S] < RM[S]]
        # keep closed inseparable sets; any other bound is a sum of kept bounds and bounds of M
        keep = [S for S in low if all(R[S | 1 << e] > R[S] for e in range(n) if not S >> e & 1)
                and not any(R[X] + R[S ^ X] == R[S] for X in subsets(S))]
        for S in low: assert implied(S, R, RM, keep, n)
        cut.append([row(S, R[S]) for S in keep])
    nodes = 0
    def rec(rows):
        nonlocal nodes
        x = strictly_feasible(rows, n)
        if x is None: return True
        nodes += 1
        best = None
        for c in cut:
            if all(sum(a * b for a, b in zip(f, x)) >= 0 for f in c) and (best is None or len(c) < len(best)): best = c
        if best is None: return False
        rows = list(rows)
        for f in best:
            if not rec(rows + [tuple(-a for a in f)]): return False
            rows.append(f)
        return True
    return rec(start), nodes

def subsets(S):
    low = S & -S; x = (S - 1) & S
    while x:
        if x & low: yield x
        x = (x - 1) & S

def implied(S, R, RM, keep, n):
    """x(S) <= R[S] follows from kept bounds, bounds of M and nonnegativity."""
    for e in range(n):
        if not S >> e & 1 and R[S | 1 << e] == R[S]: return implied(S | 1 << e, R, RM, keep, n)
    if S == (1 << n) - 1 or R[S] == RM[S] or S in keep: return True
    return any(R[X] + R[S ^ X] == R[S] and implied(X, R, RM, keep, n) and implied(S ^ X, R, RM, keep, n) for X in subsets(S))

def main(types, cert, n, r, start=0, step=1):
    L = open(types).read().split()
    F_ = [x for x in range(1 << n) if x.bit_count() == r]
    full = (1 << n) - 1
    blocks = []; cur = None
    for l in open(cert):
        t = l.split()
        if t[0] in 'TD':
            if cur: cur[1].append((t[0], int(t[1]), list(map(int, t[2:]))))
        else:
            cur = [int(t[0]), []] if len(t) > 2 and t[2] == 'GC' else None
            if cur: blocks.append(cur)
    good = 0
    for num, (i, pres) in enumerate(blocks):
        if num % step != start: continue
        M = {F_[j] for j, c in enumerate(L[i]) if c == '1'}
        cells = []
        for kind, k, A in pres:
            R = n - r if kind == 'D' else r
            assert len(A) == R + k
            nb = [[j for j, a in enumerate(A) if a >> x & 1] for x in range(n + k)]
            T = [sum(1 << x for x in c) for c in combinations(range(n), R) if matchable([nb[x] for x in c] + nb[n:])]
            B = {full ^ b for b in T} if kind == 'D' else set(T)
            assert B and B <= M
            cells.append(B)
        ok, nodes = covers(M, cells, n, r)
        assert ok, i
        good += 1
    print('verified', good, 'of', len(blocks), 'shard', start, step)

if __name__ == '__main__':
    a = sys.argv
    main(a[1], a[2], *map(int, a[3:]))
