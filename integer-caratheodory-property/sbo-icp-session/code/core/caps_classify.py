"""Caps class: M1 sparse paving (CH family X), M2 any matroid, Q = B(M1) cap B(M2) = conv(B(M2) minus X).
For every split join (G0,G1) with index>1 found by fam (exact integer index), classify each side as
  type I  : G_i full-dimensional in its matroid face  (normal rows = a partition of E')
  type II : G_i inside a cap hyperplane x(H) = r-1 (H in X, side 1: e in H) -> root polytope of an exchange subgraph
and recompute the index from the formula of Prop. S:  index = [Z^beta : <phi(u_i)>], beta = cyclomatic number of the
block graph Gamma_B, phi = pairing with a fundamental-cycle basis.  Reports agreement (independent check).
usage: caps_classify.py count seed kind"""
import sys, random, json, itertools, math
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, mats, famlib, t_core
from famlib import Inst, candidate_ineqs
def popc(x): return bin(x).count('1')
def rank_int(rows):
    if not rows: return 0
    return int(np.linalg.matrix_rank(np.array(rows, dtype=float)))
def side_rows(Vs, Eidx, X, r, e, side):
    """Vs: list of 0/1 tuples (vertices of G_i, full ground set). Eidx: list of elements of E' = E - e.
    returns (blocks, extra) : blocks = list of sets partitioning E', extra = list of u-row sets (0 or 1 of them)."""
    # cap hyperplane test
    capH = None
    for H in X:
        if side == 1 and not H >> e & 1: continue
        if side == 0 and H >> e & 1: continue
        if all(sum(v[j] for j in range(len(v)) if H >> j & 1) == r - 1 for v in Vs): capH = H; break
    n = len(Vs[0])
    fixed = [f for f in Eidx if len(set(v[f] for v in Vs)) == 1]
    if capH is None:
        # type I: blocks = classes f~g iff e_f - e_g in span of differences
        D = [[v[f] - Vs[0][f] for f in Eidx] for v in Vs[1:]]; rD = rank_int(D)
        free = [f for f in Eidx if f not in fixed]; pos = {f: i for i, f in enumerate(Eidx)}
        par = {f: f for f in free}
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for f, g in itertools.combinations(free, 2):
            if find(f) == find(g): continue
            w = [0] * len(Eidx); w[pos[f]] = 1; w[pos[g]] = -1
            if rank_int(D + [w]) == rD: par[find(f)] = find(g)
        cls = {}
        for f in free: cls.setdefault(find(f), set()).add(f)
        blocks = list(cls.values()) + [{f} for f in fixed]
        return 'I', blocks, [], None
    # type II: vertices = chi_H' - e_i + e_j  with H' = H (side 0) or H (side 1, coordinate e is 1 everywhere)
    Hset = {j for j in range(n) if capH >> j & 1}
    edges = []
    for v in Vs:
        out = [j for j in Hset if v[j] == 0]; inn = [j for j in range(n) if j not in Hset and v[j] == 1]
        assert len(out) == 1 and len(inn) == 1, (out, inn)
        edges.append((out[0], inn[0]))
    VG = set(a for a, b in edges) | set(b for a, b in edges)
    par = {f: f for f in VG}
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, b in edges: par[find(a)] = find(b)
    cls = {}
    for f in VG: cls.setdefault(find(f), set()).add(f)
    blocks = list(cls.values()) + [{f} for f in Eidx if f not in VG]
    u = {f for f in VG if f not in Hset}
    return 'II', blocks, [u], len(cls)
def predicted_index(Eidx, b0, b1, extras):
    # block graph: vertices ('0',k),('1',k); edge per element
    B0 = {f: k for k, S in enumerate(b0) for f in S}; B1 = {f: k for k, S in enumerate(b1) for f in S}
    nodes = [('0', k) for k in range(len(b0))] + [('1', k) for k in range(len(b1))]
    par = {x: x for x in nodes}
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    tree = []; non = []
    adj = {x: [] for x in nodes}
    for f in Eidx:
        a, b = ('0', B0[f]), ('1', B1[f])
        if find(a) != find(b): par[find(a)] = find(b); tree.append(f); adj[a].append((b, f)); adj[b].append((a, f))
        else: non.append(f)
    beta = len(non)
    if beta == 0: return 1, 0
    # fundamental cycle of non-tree edge f: path in tree between its endpoints, signed alternately
    def path(a, b):
        prev = {a: None}; st = [a]
        while st:
            x = st.pop()
            for y, f in adj[x]:
                if y not in prev: prev[y] = (x, f); st.append(y)
        P = []; x = b
        while prev[x] is not None: x0, f = prev[x]; P.append(f); x = x0
        return P[::-1]
    cyc = []
    for f in non:
        a, b = ('0', B0[f]), ('1', B1[f])
        # cycle: f from a to b, then tree path b -> a; orientation sign: edge oriented 0->1 gets +1, 1->0 gets -1
        c = {f: 1}
        P = path(b, a); x = b
        for g in P:
            # traverse g from x to the other end
            other = ('0', B0[g]) if x[0] == '1' else ('1', B1[g])
            c[g] = 1 if x[0] == '0' else -1
            x = other
        cyc.append(c)
    Pm = [[sum(c.get(f, 0) for f in u) for c in cyc] for u in extras]
    if len(Pm) < beta: return 0, beta
    g = 0
    for rows in itertools.combinations(range(len(Pm)), beta):
        M = [Pm[i] for i in rows]
        det = round(np.linalg.det(np.array(M, dtype=float))) if beta > 0 else 1
        g = math.gcd(g, abs(det))
    return g, beta
def analyse(n, M1, CH, M2, log):
    r = popc(M1[0]); C = sorted(set(M1) & set(M2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    X = [H for H in CH if H in set(M2)]
    I = Inst(V, args=('bad', '100000'), doJ=False, ineqs=candidate_ineqs(M1, M2, n))
    stats = {}
    for (e, ix, g0, g1) in I.bad + [(None, None, None, None)]:
        if e is None: break
        Eidx = [f for f in range(n) if f != e]
        t0, b0, x0, c0 = side_rows([V[i] for i in g0], Eidx, X, r, e, 0)
        t1, b1, x1, c1 = side_rows([V[i] for i in g1], Eidx, X, r, e, 1)
        pi, beta = predicted_index(Eidx, b0, b1, x0 + x1)
        key = (t0 + '/' + t1, 'c=%s/%s' % (c0, c1), 'beta=%d' % beta, 'ok' if pi == ix else 'MISMATCH %s vs %s' % (pi, ix))
        stats[str(key)] = stats.get(str(key), 0) + 1
    I.close()
    return stats, len(I.bad), len(V)
if __name__ == '__main__':
    cnt, seed, kind = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); n8, V8, CH8 = cert.vamos()
    # sparse paving SBO extensions of V8 (keep only sparse paving ones) + their CH lists
    pool = []
    for L, E in seeds16.random_extensions(V8, 8, 150, rng, maxgen=3):
        if t_core.mops.sbo(E, 9) and seeds16.is_paving(E, 9) and seeds16.is_paving(mops.dual(E, 9), 9):
            pool.append((E, mops.circuit_hyperplanes(E, 9)))
    print('pool', len(pool), flush=True)
    done = 0; tot = {}
    while done < cnt:
        M1, CH = rng.choice(pool); M2, lab = t_core.rand_M2(rng, 9, 4, kind, [p[0] for p in pool])
        if not M2: continue
        C = set(M1) & set(M2)
        if len(C) < 8 or len(C) > 70 or t_core.dimV(sorted(C), 9) < 5: continue
        if not mops.sbo(M2, 9): continue
        done += 1
        st, nb, nv = analyse(9, M1, CH, M2, None)
        print(json.dumps(dict(kind=lab[:8], nV=nv, nbad=nb, stats=st)), flush=True)
        for k, v in st.items(): tot[k] = tot.get(k, 0) + v
    print('TOTAL', json.dumps(tot, indent=0))
