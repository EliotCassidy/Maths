"""construct.py COPIES COUNT SEED: runs the proof of the main theorem as an algorithm.
Both matroids are direct sums of COPIES copies of P7, the second one relabelled at random.
Starting from a random rational point of the common-base polytope, non-gammoid nodes are
replaced by the cells of the hand proof, removing one common base per step. When only gammoids
are left, a direct search finishes. The common bases found are checked from the original data:
positive weights, exact sum, linear independence and index one in {(z,k): z integral, k integral}."""
import sys, random
from fractions import Fraction as Q
from itertools import combinations
from rank3 import cell, rank
L7 = [frozenset(map(int, l)) for l in ('014', '025', '135', '126', '346')]
P7 = frozenset(frozenset(t) for t in combinations(range(7), 3) if frozenset(t) not in L7)
SUB = [frozenset(e for e in range(7) if m >> e & 1) for m in range(1, 128)]
def bounds(B): return {S: rank(B, S) for S in SUB}
RK = {}
def rk(B):
    if B not in RK: RK[B] = bounds(B)
    return RK[B]
def inside(p, t, B): return all(sum(p[e] for e in S) <= r * t for S, r in rk(B).items())
def target(v, q):
    """the cell of the hand proof for the exit point q (total weight one) of the ray from v"""
    for e in range(7):
        if q[e] == 0 and e in v: return frozenset(b for b in P7 if e not in b)
        if q[e] == 1 and e not in v: return frozenset(b for b in P7 if e in b)
    for l in L7:
        if sum(q[e] for e in l) == 2 and len(v & l) < 2:
            if v & l: return frozenset(b for b in P7 if len(b & l) == 2)
            if 1 in l:                         # l = 1cc', classes {a,b}, {a',b'}
                c = {(0 if e in L7[1] else 1): e for e in l if e != 1}
                T1, T2, s = L7[1] - l, L7[4] - l, 1
            else:                              # l = a'b'c', v = 1ab: collapse 1,b,c
                a = min(v - {1}); T1 = {a}; T2 = set(range(7)) - l - {a}
                s = next(e for m in L7 for e in m if m >= {1, a} and e not in (1, a))
            G = frozenset(cell(7, P7, l, T1, T2, s))
            assert G <= P7 and rank(G, v) >= 2
            return G
    assert False
def det(M):
    M = [list(map(Q, r)) for r in M]; d = Q(1)
    for c in range(len(M)):
        p = next((i for i in range(c, len(M)) if M[i][c]), None)
        if p is None: return Q(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, len(M)):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d
def common(A, B, n):
    """common bases of two direct sums, given as (positions, base set) blocks"""
    out = [frozenset()]
    where = {e: (j, i) for j, (pos, _) in enumerate(B) for i, e in enumerate(pos)}
    ind = [set(frozenset(s) for b in B[j][1] for k in range(4) for s in combinations(sorted(b), k)) for j in range(len(B))]
    for pos, F in A:
        new = []
        for b in F:
            g = frozenset(pos[e] for e in b)
            for o in out:
                u = o | g; ok = True
                for j in range(len(B)):
                    if frozenset(where[e][1] for e in u if where[e][0] == j) not in ind[j]: ok = False; break
                if ok: new.append(u)
        out = new
    return out
def finish(x, V, blocks, n, budget):
    """search for gammoid nodes: remove bases at height one"""
    rows = [[(pos, S, r) for S, r in rk(B).items()] for pos, B in blocks]
    H = {v: [r - sum(pos[e] in v for e in S) for R in rows for pos, S, r in R] for v in V}
    keep = [i for i in range(len(next(iter(H.values())))) if any(H[v][i] == 0 for v in V) and any(H[v][i] for v in V)]
    H = {v: [h[i] for i in keep] for v, h in H.items()}
    flat = [t for R in rows for t in R]; flat = [flat[i] for i in keep]
    s0 = [r - sum(x[pos[e]] for e in S) for pos, S, r in flat]
    def rec(p, t, V):
        if budget[0] <= 0: return None
        budget[0] -= 1
        z = [i for i, a in enumerate(p) if a == 0]
        V = [v for v in V if all(H[v][i] == 0 for i in z)]
        if len(V) == 1: return [(V[0], t)] if all(a == t * b for a, b in zip(p, H[V[0]])) else None
        o = V[:]; random.shuffle(o)
        for v in o[:12]:
            h = H[v]; lam = min((a / b for a, b in zip(p, h) if b), default=t)
            if not 0 < lam < t: continue
            if min(b for a, b in zip(p, h) if b and a == lam * b) != 1: continue
            r = rec([a - lam * b for a, b in zip(p, h)], t - lam, V)
            if r is not None: return [(v, lam)] + r
        return None
    return rec(s0, Q(1), V)
def event(v, x, blocks, todo):
    """first event on the ray from v through x: (replaced a node for free, (time, node, cell)).
    Edges and P7 walls have height one by the proof. Walls of nodes that are already gammoids
    are included; if only a higher wall is met first, v is refused (the proof avoids this by
    lifting to the graph)."""
    best = None
    for e in v:
        if best is None or x[e] < best[0]: best = (x[e], None, None)
    for i in todo:
        pos = blocks[i][0]; p = [x[e] for e in pos]; vi = frozenset(k for k, e in enumerate(pos) if e in v)
        # exit from B(P7)
        lam = min([p[k] for k in vi] + [(r - sum(p[e] for e in S)) / (r - len(vi & S)) for S, r in rk(P7).items() if r > len(vi & S)])
        if lam == 1: continue
        q_ = [(a - (lam if k in vi else 0)) / (1 - lam) for k, a in enumerate(p)]
        G = target(vi, q_); assert inside(q_, 1, G)
        if inside(p, 1, G): blocks[i] = (pos, G); return True, None
        t = max((r - sum(p[e] for e in S)) / (r - len(vi & S)) for S, r in rk(G).items() if r < len(vi & S))
        for S, r in rk(G).items():
            if r < len(vi & S): assert r - len(vi & S) == -1
        assert 0 < t <= lam
        if t < best[0]: best = (t, i, G)
    first, unit = best[0], True
    for i, (pos, B) in enumerate(blocks):
        if i in todo: continue
        for S, r in rk(B).items():
            h = r - sum(pos[e] in v for e in S)
            if h <= 0: continue
            t = (r - sum(x[pos[e]] for e in S)) / h
            if t < first: first, unit, best = t, h == 1, (t, None, None)
            elif t == first and h == 1: unit = True
    return False, best if unit and 0 < first < 1 else None
def attempt(x, blocks, c, n, stats):
    """one randomized pass of the proof; None if a gammoid part offers no height-one step"""
    mass = Q(1); out = []; blocks = blocks[:]
    while True:
        # nodes already in one of the cells for some base are replaced without a step
        todo = [i for i, (pos, B) in enumerate(blocks) if B == P7]
        V = common(blocks[:c], blocks[c:], n)
        tight = [(pos, S, r) for pos, B in blocks for S, r in rk(B).items() if sum(x[pos[e]] for e in S) == r]
        V = [v for v in V if all(sum(pos[e] in v for e in S) == r for pos, S, r in tight)]
        assert V
        if not todo or len(V) == 1: break
        random.shuffle(V); done = False; best = None
        for v in V[:20]:
            done, best = event(v, x, blocks, todo)
            if done or best: break
        if done: stats['free'] += 1; continue
        if not best: return None
        lam, i, G = best
        x = [(a - (lam if e in v else 0)) / (1 - lam) for e, a in enumerate(x)]
        out.append((v, mass * lam)); mass *= 1 - lam; stats['step'] += 1
        if i is not None: blocks[i] = (blocks[i][0], G); stats['wall'] += 1
    if len(V) == 1:
        assert all(x[e] == (e in V[0]) for e in range(n)); S = [(V[0], Q(1))]
    else:
        S = None
        for _ in range(20):
            S = finish(x, V, blocks, n, [300])
            if S: break
        if not S: return None
    return out + [(v, mass * a) for v, a in S]
def saturated(vs, n):
    """independent, and every integral (z,k) in the span is an integral combination:
    the columns of the matrix with rows (v,1) generate Z^m"""
    m = len(vs); T = [[int(e in v) for v in vs] for e in range(n)] + [[1] * m]
    for j in range(m):
        while True:
            nz = [i for i in range(j, len(T)) if T[i][j]]
            if not nz: return False
            k = min(nz, key=lambda i: abs(T[i][j])); T[j], T[k] = T[k], T[j]
            for i in range(j + 1, len(T)):
                f = T[i][j] // T[j][j]
                if f: T[i] = [a - f * b for a, b in zip(T[i], T[j])]
            if not any(r[j] for r in T[j + 1:]): break
        if abs(T[j][j]) != 1: return False
    return True
def controls():
    F = lambda *a: [frozenset(map(int, x)) for x in a]
    assert saturated(F('01', '12', '23'), 4)
    assert saturated(F('01', '12', '02'), 3)                # index one because the level counts
    assert not saturated(F('01', '23', '02', '13'), 4)      # dependent
    # half the sum of these four is integral at level two: index two
    assert not saturated(F('012', '034', '135', '245'), 6)
def run(c, stats):
    n = 7 * c; g = random.sample(range(n), n)
    M1 = [(tuple(range(7 * i, 7 * i + 7)), P7) for i in range(c)]
    M2 = [(tuple(g[7 * i:7 * i + 7]), P7) for i in range(c)]
    V0 = common(M1, M2, n)
    if not V0: return False
    m = random.choice((n, 3 * n, len(V0))); W = [random.choice(V0) for _ in range(m)]
    q = [Q(random.randint(1, 1000) ** random.choice((1, 2))) for _ in W]; tot = sum(q)
    x0 = [sum(a for a, v in zip(q, W) if e in v) / tot for e in range(n)]
    for _ in range(30):
        out = attempt(x0, M1 + M2, c, n, stats)
        if out: break
        stats['retry'] += 1
    if not out: stats['search limit'] += 1; return True
    # final check from the original data only
    assert all(a > 0 for _, a in out) and sum(a for _, a in out) == 1
    assert all(sum(a for v, a in out if e in v) == x0[e] for e in range(n))
    for v, _ in out:
        for M in (M1, M2): assert all(frozenset(k for k, e in enumerate(pos) if e in v) in P7 for pos, _ in M)
    assert saturated([v for v, _ in out], n)
    stats['verified'] += 1; stats['largest'] = max(stats['largest'], len(out)); return True
if __name__ == '__main__':
    from collections import Counter
    controls(); c, count, seed = map(int, sys.argv[1:]); random.seed(seed); st = Counter(); k = 0
    while k < count: k += run(c, st)
    print('copies', c, 'points', k, dict(st))
