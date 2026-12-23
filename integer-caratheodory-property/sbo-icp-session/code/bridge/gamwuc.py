"""EXACT check of the TU-lift WUC theorem (bridge_REPORT §1) on random transversal x transversal pairs.
P = flow polytope sets1 -> elements -> sets2 (network matrix, all vars in [0,1]); Q = pi(P) = B(M1) cap B(M2).
For random rational p in Q: fibre vertex f (exact), minimal face G, check pi injective on T(G); pyramid recursion in G
gives a unimodular simplex containing f; its image must be a saturated simplex of common bases containing p."""
import sys, random, itertools
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from mats import transversal
from math import gcd
def rank_exact(rows):
    R = [list(map(Fr, r)) for r in rows]; rk = 0; ncol = len(R[0]) if R else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(len(R)):
            if i != rk and R[i][c] != 0:
                f = R[i][c] / R[rk][c]; R[i] = [a - f * b for a, b in zip(R[i], R[rk])]
        rk += 1
    return rk
def solve_exact(A, b):
    """unique solution of A x = b (A full column rank, consistent) or None"""
    m, k = len(A), len(A[0]); R = [list(map(Fr, A[i])) + [Fr(b[i])] for i in range(m)]; piv = []; rk = 0
    for c in range(k):
        p = next((i for i in range(rk, m) if R[i][c] != 0), None)
        if p is None: return None
        R[rk], R[p] = R[p], R[rk]
        R[rk] = [a / R[rk][c] for a in R[rk]]
        for i in range(m):
            if i != rk and R[i][c] != 0:
                f = R[i][c]; R[i] = [a - f * bb for a, bb in zip(R[i], R[rk])]
        piv.append(c); rk += 1
    if any(R[i][k] != 0 for i in range(rk, m)): return None
    return [R[i][k] for i in range(k)]
def det(M):
    M = [list(map(Fr, r)) for r in M]; n = len(M); d = Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d
def build(sets1, sets2, n):
    var = []  # ('y1',i,e), ('y2',j,e), ('x',e)
    for i, A in enumerate(sets1):
        for e in range(n):
            if A >> e & 1: var.append(('y1', i, e))
    for j, A in enumerate(sets2):
        for e in range(n):
            if A >> e & 1: var.append(('y2', j, e))
    for e in range(n): var.append(('x', e))
    idx = {v: k for k, v in enumerate(var)}; rows = []; rhs = []
    for i in range(len(sets1)):
        rows.append([1 if v[0] == 'y1' and v[1] == i else 0 for v in var]); rhs.append(1)
    for j in range(len(sets2)):
        rows.append([1 if v[0] == 'y2' and v[1] == j else 0 for v in var]); rhs.append(1)
    for e in range(n):
        rows.append([1 if (v[0] == 'y1' and v[2] == e) else (-1 if v == ('x', e) else 0) for v in var]); rhs.append(0)
        rows.append([1 if v == ('x', e) else (-1 if (v[0] == 'y2' and v[2] == e) else 0) for v in var]); rhs.append(0)
    xs = [idx[('x', e)] for e in range(n)]
    return var, rows, rhs, xs
def lp_vertex(rows, rhs, fix, rng, extra_eq=()):
    k = len(rows[0]); A = [r[:] for r in rows]; b = list(rhs)
    for (a, val) in extra_eq: A.append([1 if t == a else 0 for t in range(k)]); b.append(val)
    bounds = [(fix[a], fix[a]) if a in fix else (0, 1) for a in range(k)]
    c = [rng.gauss(0, 1) for _ in range(k)]
    res = linprog(c, A_eq=np.array(A, float), b_eq=np.array(b, float), bounds=bounds, method='highs-ds')
    return res
def check_instance(rng, n, r, npts=10):
    while True:
        sets1 = [sum(1 << e for e in range(n) if rng.random() < 0.45) | (1 << rng.randrange(n)) for _ in range(r)]
        sets2 = [sum(1 << e for e in range(n) if rng.random() < 0.45) | (1 << rng.randrange(n)) for _ in range(r)]
        B1, B2 = transversal(sets1, n), transversal(sets2, n)
        if bin(B1[0]).count('1') != r or bin(B2[0]).count('1') != r: continue
        C = sorted(set(B1) & set(B2))
        if len(C) >= 6: break
    var, rows, rhs, xs = build(sets1, sets2, n); k = len(var); Cs = set(C)
    Vx = [[(c >> e) & 1 for e in range(n)] for c in C]
    dQ = rank_exact([[a - b for a, b in zip(v, Vx[0])] for v in Vx[1:]])
    stats = dict(points=0, ok=0, simplex_dims=[])
    for _ in range(npts):
        lam = [Fr(rng.randint(0, 5)) for _ in C]
        if sum(lam) == 0: continue
        s = sum(lam); p = [sum(l * v[e] for l, v in zip(lam, Vx)) / s for e in range(n)]
        # 1. fibre vertex
        res = lp_vertex(rows, rhs, {}, rng, extra_eq=[(xs[e], float(p[e])) for e in range(n)])
        assert res.status == 0
        f0 = res.x; fix = {a: int(round(f0[a])) for a in range(k) if abs(f0[a] - round(f0[a])) < 1e-9}
        A = [r_ for r_ in rows] + [[1 if t == a else 0 for t in range(k)] for a in fix] + [[1 if t == xs[e] else 0 for t in range(k)] for e in range(n)]
        bvec = list(rhs) + [fix[a] for a in fix] + [p[e] for e in range(n)]
        f = solve_exact(A, bvec); assert f is not None and all(0 <= z <= 1 for z in f), 'fibre vertex not exact'
        # 2. minimal face G: Fix = coords of f at 0/1; injectivity of pi on T(G)
        Fix = {a: int(f[a]) for a in range(k) if f[a] in (0, 1)}
        TG = [r_ for r_ in rows] + [[1 if t == a else 0 for t in range(k)] for a in Fix]
        rkT = rank_exact(TG); rkTx = rank_exact(TG + [[1 if t == xs[e] else 0 for t in range(k)] for e in range(n)])
        assert rkTx == k, 'pi not injective on T(G)'   # ker [M;I_Fix;I_E] = 0
        # 3. pyramid recursion inside G
        apexes = []; g = f; curfix = dict(Fix)
        while True:
            rv = lp_vertex(rows, rhs, curfix, rng); assert rv.status == 0
            v = [Fr(int(round(z))) for z in rv.x]
            assert all(sum(a * b for a, b in zip(rw, v)) == rh for rw, rh in zip(rows, rhs)) and all(v[a] == curfix[a] for a in curfix)
            apexes.append(v)
            if v == g: break
            dlt = [a - b for a, b in zip(g, v)]; lamb = None; hit = None
            for a in range(k):
                if a in curfix or dlt[a] == 0: continue
                bound = 1 if dlt[a] > 0 else 0; l = (bound - v[a]) / dlt[a]
                if lamb is None or l < lamb: lamb, hit = l, (a, bound)
            assert lamb >= 1
            g = [a + lamb * b for a, b in zip(v, dlt)]; curfix[hit[0]] = hit[1]
            # g on the facet; recursion continues in the smaller face
        W = [[int(v[xs[e]]) for e in range(n)] for v in apexes]
        masks = [sum(1 << e for e in range(n) if w[e]) for w in W]
        assert all(m in Cs for m in masks), 'image vertex not a common base'
        D = [[a - b for a, b in zip(w, W[0])] for w in W[1:]]; m = len(D)
        assert m == 0 or rank_exact(D) == m, 'image not affinely independent'
        # p in conv(W): barycentric coordinates
        if m:
            bc = solve_exact([[D[i][e] for i in range(m)] for e in range(n)], [p[e] - W[0][e] for e in range(n)])
            assert bc is not None and all(z >= 0 for z in bc) and sum(bc) <= 1, 'p not in image simplex'
            gg = 0
            for cols in itertools.combinations(range(n), m):
                gg = gcd(gg, int(abs(det([[D[i][c] for c in cols] for i in range(m)]))))
                if gg == 1: break
            assert gg == 1, 'image simplex not saturated'
        stats['points'] += 1; stats['ok'] += 1; stats['simplex_dims'].append(m)
    return dQ, len(C), stats
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2]); tot = 0; okc = 0
    for t in range(N):
        n = rng.randint(7, 11); r = rng.randint(3, min(5, n - 3))
        dQ, nv, st = check_instance(rng, n, r)
        tot += st['points']; okc += st['ok']
        print('inst', t, 'n', n, 'r', r, 'dimQ', dQ, '#V', nv, 'points ok', st['ok'], '/', st['points'], 'simplex dims', sorted(set(st['simplex_dims'])), flush=True)
    print('TOTAL', okc, '/', tot)
