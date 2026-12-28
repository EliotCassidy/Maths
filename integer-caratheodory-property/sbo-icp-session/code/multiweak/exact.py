"""Exact checks for multiweak_REPORT.md (standard library only, no code shared with the C++ programs).

  python3 exact.py swap              the two-node example against the one-line lemma
  python3 exact.py lp examples.txt   exact LP value min max_i delta_i/s of the listed systems, with both certificates
                                     (the last system is the control M(K4) against opposite pairs)
  python3 exact.py sum sum.txt       the same for min sum_i delta_i/s, with a test of condition (*) of Theorem 6
"""
import sys, re, itertools
from fractions import Fraction as Fr

def swap():
    # node: c forced, p,p' on l, u on line pc, v on line p'c.  Terminals p,p',u,v of nodes 0 and 1.
    pairs = {'pq': (1, 1, 0, 0), 'pv': (1, 0, 0, 1), 'qu': (0, 1, 1, 0), 'pu': (1, 0, 1, 0), 'qv': (0, 1, 0, 1)}
    link = [(0, 1), (1, 0), (2, 2), (3, 3)]                      # p0-p'1, p'0-p1, u0-u1, v0-v1: exactly one of each
    sol = [(a, b) for a in pairs for b in pairs if all(pairs[a][i] + pairs[b][j] == 1 for i, j in link)]
    bad = {'pu', 'qv'}                                           # collinear with c
    assert all(set(s) & bad for s in sol)                        # no good common base
    for f in itertools.product(sorted(bad), repeat=2):           # one forbidden line per node
        ok = [s for s in sol if s[0] != f[0] and s[1] != f[1]]
        assert ok
        print('forbidding', f, 'leaves', ok[0])
    print('all solutions', sol)

def parse(line):
    nd = []
    for p in line.split('|')[1:]:
        q = p.split()
        if q[0] == 'n':
            i = q.index('blocks'); k = q.index('lines')
            win = [int(x) for x in q[3].split(',')] + ([int(q[5])] if q[4] == 'l2' and int(q[5]) else [])
            nd.append((int(q[1]), win, [int(x) for x in q[k + 1:i]], [int(x) for x in q[i + 1:]]))
        else:
            nd.append((None, [], None, [int(x) for x in q[2:]]))
    return nd, int(re.search(r' e (\d+)', line)[1]), int(re.search(r'kind (\d)', line)[1])

def bases(nd):
    out = [(0, 0, ())]; off = 0
    for n, win, L, b in nd:
        c = []
        for v in itertools.combinations(range(len(b)), 3 if n else 1):
            m = sum(1 << i for i in v); B = {b[i] for i in v}
            if len(B) < len(v) or (n and any(m & ~q == 0 for q in L)): continue
            c.append((m << off, sum(1 << x for x in B), tuple(bin(m & l).count('1') for l in win)))
        out = [(v | m, S | T, d + h) for v, S, d in out for m, T, h in c if not S & T]
        off += len(b)
    return [(v, d) for v, S, d in out], off

def simplex(rows, rhs, c):
    """max c.y, rows y <= rhs, y >= 0 with rhs >= 0; returns value, y and the multipliers of the rows."""
    m, n = len(rows), len(c)
    T = [[Fr(x) for x in rows[i]] + [Fr(rhs[i])] for i in range(m)]; O = [-Fr(x) for x in c] + [Fr(0)]
    B = [n + i for i in range(m)]; N = list(range(n)); cnt = 0
    while True:
        q = min((j for j in range(n) if O[j] < 0), key=lambda j: (O[j], N[j]) if cnt < 400 else (N[j],), default=None)
        if q is None: break
        cnt += 1
        p = min((i for i in range(m) if T[i][q] > 0), key=lambda i: (T[i][n] / T[i][q], B[i]))
        z = T[p][q]; P = [x / z for x in T[p]]; P[q] = 1 / z; T[p] = P; nz = [j for j in range(n + 1) if j != q and P[j]]
        for R in T[:p] + T[p + 1:] + [O]:
            f = R[q]
            if f:
                for j in nz: R[j] -= f * P[j]
                R[q] = -f * P[q]
        B[p], N[q] = N[q], B[p]
    y = [Fr(0)] * n; x = [Fr(0)] * m
    for i in range(m):
        if B[i] < n: y[B[i]] = T[i][n]
    for j in range(n):
        if N[j] >= n: x[N[j] - n] = O[j]
    return O[n], y, x

def star(nd):
    """(*) five points off l, and no line through a point of l has three points off l"""
    return all(n is None or (n - bin(win[0]).count('1') >= 5 and
               not any(m & win[0] and bin(m & ~win[0]).count('1') > 2 for m in L)) for n, win, L, b in nd)

def lp(line, total=False):
    nd, e, kind = parse(line); W, E = bases(nd); M = len(W); t = len(W[0][1])
    side = [(v >> e & 1) == kind for v, d in W]
    assert not any(g and min(d) >= 1 for (v, d), g in zip(W, side)), 'a good base exists'
    A = [[-(v >> h & 1) for v, d in W] + [0] for h in range(E)] + [[(v >> h & 1) - 1 for v, d in W] + [0] for h in range(E)]
    b = [-1] * (2 * E) + [1] + [0] * t
    A += [[int(g) for g in side] + [0]] + [[2 - d[i] for v, d in W] + [-1] for i in range(t)]
    if total: A[-t:] = [[sum(2 - k for k in d) for v, d in W] + [-1]]; b = b[:-t] + [0]; assert star(nd)
    val, y, x = simplex([[-A[i][j] for i in range(len(b))] for j in range(M + 1)], [0] * M + [1], [-z for z in b])
    # primal: weights x, value x[M]; dual: y.  Both are checked against the original inequalities.
    assert min(x) >= 0 and x[M] == val and all(sum(p * q for p, q in zip(A[i], x) if q) <= b[i] for i in range(len(b)))
    assert min(y) >= 0 and all(sum(y[i] * A[i][j] for i in range(len(b)) if y[i]) + (j == M) >= 0 for j in range(M + 1))
    print('nodes', sum(1 for n in nd if n[0]), 'windows', t, 'common bases', M, 'good 0, min', 'sum' if total else 'max', 'delta/s =', val, flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'swap': swap()
    else:
        for line in open(sys.argv[2]):
            if line.startswith('ratio'): lp(line, sys.argv[1] == 'sum')
