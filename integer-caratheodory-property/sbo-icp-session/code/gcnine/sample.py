"""sample.py CELLS COUNT SEED: SAMPLING check of the cell-pair theorem, sharing no code with it.
For random cell pairs, relative labellings and rational points of the common-base polytope
(all bounds x(S) <= min(r1,r2)(S), no facet reduction) it searches for nine common bases with
positive weights summing to the point and determinant +-4, that is index one in x(E)=4.
Search: remove a common base until a bound at lattice height one is met, then recurse."""
import sys, random
from fractions import Fraction as Q
N = 9; T = [x for x in range(512) if x.bit_count() == 4]
def ranks(B): return [max((b & s).bit_count() for b in B) for s in range(512)]
def det(M):
    M = [list(map(Q, r)) for r in M]; d = Q(1)
    for c in range(len(M)):
        p = next((i for i in range(c, len(M)) if M[i][c]), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, len(M)):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d
def search(p, m, V, H, budget):
    """p: integer slacks of a point of total weight m, H[v]: slacks of v; weights are returned
    with total m, everything up to a common positive factor removed by the caller"""
    if budget[0] <= 0: return None
    budget[0] -= 1
    if len(V) == 1: return [(V[0], Q(m))] if all(x == m * y for x, y in zip(p, H[V[0]])) else None
    order = V[:]; random.shuffle(order)
    for v in order:
        h = H[v]; a, b = m, 1                      # weight a/b removed from v
        for x, y in zip(p, h):
            if y and x * b < a * y: a, b = x, y
        if a <= 0: continue
        hit = [i for i, y in enumerate(h) if y and p[i] * b == a * y]
        if not hit or min(h[i] for i in hit) != 1: continue
        q = [b * x - a * y for x, y in zip(p, h)]
        W = [u for u in V if all(H[u][i] == 0 for i in hit)]
        rest = search(q, m * b - a, W, H, budget)
        if rest is not None: return [(v, Q(a, b))] + [(u, c / b) for u, c in rest]
    return None
def main(path, count, seed):
    random.seed(seed); cells = [{x for x, c in zip(T, l) if c == '1'} for l in open(path).read().split()]
    R = [ranks(B) for B in cells]; done = thin = limit = 0
    while done < count:
        i, j = random.randrange(len(cells)), random.randrange(len(cells)); g = random.sample(range(N), N)
        im = [sum(1 << g[e] for e in range(N) if s >> e & 1) for s in range(512)]
        r2 = [0] * 512
        for s in range(512): r2[im[s]] = R[j][s]
        V = sorted(cells[i] & {im[b] for b in cells[j]})
        if not V: thin += 1; continue
        r = [min(a, b) for a, b in zip(R[i], r2)]
        mean = [Q(sum(1 for b in V if b >> e & 1), len(V)) for e in range(N)]
        if any(sum(mean[e] for e in range(N) if s >> e & 1) == r[s] for s in range(1, 511)): thin += 1; continue
        c = [random.randint(1, 10**4) ** random.choice((1, 2, 3)) for _ in V]; tot = sum(c)
        p = [Q(sum(x for x, b in zip(c, V) if b >> e & 1), tot) for e in range(N)]
        H = [[r[s] - (v & s).bit_count() for s in range(1, 511)] for v in V]
        # a facet holds at least eight common bases; the result is checked explicitly below
        keep = [k for k in range(510) if sum(h[k] == 0 for h in H) >= 8]
        H = {v: [h[k] for k in keep] for v, h in zip(V, H)}
        slack = [sum(x * H[v][k] for x, v in zip(c, V)) for k in range(len(keep))]
        for _ in range(20):
            S = search(slack, tot, V, H, [400])
            if S: S = [(v, x / tot) for v, x in S]; break
        if not S: limit += 1; done += 1; print('LIMIT', i, j, g, p); continue
        assert len(S) == 9 and sum(c for _, c in S) == 1 and all(c > 0 for _, c in S)
        assert all(sum(c for v, c in S if v >> e & 1) == p[e] for e in range(N))
        assert all(v in cells[i] and v in {im[b] for b in cells[j]} for v, _ in S)
        assert abs(det([[v >> e & 1 for e in range(N)] for v, _ in S])) == 4
        done += 1
    print('points', done, 'explicit index-one simplices', done - limit, 'search limit', limit, 'low-dimensional labellings skipped', thin)
main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
