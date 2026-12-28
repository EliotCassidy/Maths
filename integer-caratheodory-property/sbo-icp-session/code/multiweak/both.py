"""Exact test of Theorem 6 of multiweak_REPORT.md on small pairs, by complete enumeration.  Shares no code with lemma.cpp.

  python3 both.py SEED SECONDS

Each side is one rank-three node plus rank-one nodes, on 10 or 11 elements, or two nodes on one side against
blocks (up to 16 elements).  Nodes and one line in each are random, labels are random.  For every coordinate
functional g with no good base let J be a minimal set of critical nodes that no common base with g = 1 meets
completely, and E(w) = sum over J of 2 - |w & l|.  The program checks that no common base has E = 0, or that for
EVERY node j in J some pair K of points off l_j satisfies |w & (T_j - K)| <= E(w) - g(w) for all common bases w.
"""
import random, sys, time
from itertools import combinations, product
from collections import Counter

def load():
    out = []
    for row in open('weak.types'):
        f = row.split(); n = int(f[0]); m = [int(z) for z in f[-int(f[1]):]] if int(f[1]) == len(f) - 2 else None
        assert m, row
        L = [frozenset(i for i in range(n) if z >> i & 1) for z in m]
        assert all(len(a & b) <= 1 for a, b in combinations(L, 2))
        ok = [l for l in L if n - len(l) >= 5 and all(len(k - l) <= 2 for k in L if k != l and k & l)]
        if ok: out.append((n, L, ok))
    return out

def node(rng, types, pts):
    n, L, ok = rng.choice([t for t in types if t[0] <= len(pts)])
    p = rng.sample(pts, n); f = lambda s: frozenset(p[i] for i in s)
    B = [f(c) for c in combinations(range(n), 3) if not any(set(c) <= l for l in L)]
    return frozenset(p), B, f(rng.choice(ok))

def blocks(rng, pts, k):
    pts = pts[:]; rng.shuffle(pts); b = [[z] for z in pts[:k]]
    for z in pts[k:]: rng.choice(b).append(z)
    return b

def side_bases(nodes, bl):
    for c in product(*[B for _, B, _ in nodes], *bl):
        s = set()
        for z in c: s |= z if isinstance(z, frozenset) else {z}
        yield frozenset(s)

def main(seed, sec):
    rng = random.Random(seed); types = load(); stat = Counter(); end = time.time() + sec
    while time.time() < end:
        if rng.random() < .7:                                    # one node on each side
            n = rng.choice([10, 11]); r = 5 if n == 11 and rng.random() < .5 else 4; E = list(range(n)); S = []
            for _ in range(2):
                nd = node(rng, types, E); rest = [z for z in E if z not in nd[0]]
                if len(rest) < r - 3: break
                S.append(([nd], blocks(rng, rest, r - 3)))
            if len(S) < 2: continue
            nodes = S[0][0] + S[1][0]; W = set(side_bases(*S[0])) & set(side_bases(*S[1])); kind = 'both sides'
        else:                                                    # two nodes against blocks
            E = list(range(16)); a = node(rng, [t for t in types if t[0] == 8], E)
            b = node(rng, [t for t in types if t[0] == 8], [z for z in E if z not in a[0]])
            bl = blocks(rng, E, 6); W = []; nodes = [a, b]; kind = 'one side'
            where = {z: i for i, c in enumerate(bl) for z in c}
            B = [[(w, sum(1 << where[z] for z in w)) for w in nd[1] if len({where[z] for z in w}) == 3] for nd in nodes]
            by = {}
            for w, m in B[1]: by.setdefault(m, []).append(w)
            W = [w | y for w, m in B[0] for y in by.get(63 ^ m, [])]
        W = list(W)
        for e, side in product(E, (0, 1)):
            g = [int((e in w) == bool(side)) for w in W]
            if not 0 < sum(g) < len(W): continue
            miss = [{i for i, nd in enumerate(nodes) if not w & nd[2]} for w, q in zip(W, g) if q]
            J = next((set(c) for k in range(1, len(nodes) + 1) for c in combinations(range(len(nodes)), k)
                      if all(m & set(c) for m in miss)), None)
            if J is None: continue
            ex = [sum(2 - len(w & nodes[i][2]) for i in J) for w in W]
            if min(ex) > 0: stat[kind, len(J), 'no tight base'] += 1; continue
            for j in J:
                P, _, l = nodes[j]
                assert any(all(len(w & U) <= z - q for w, z, q in zip(W, ex, g))
                           for K in combinations(sorted(P - l), 2) for U in [P - l - set(K)]), ('VIOLATED', nodes, e, side)
            stat[kind, len(J), 'pair K found for every j'] += 1
    for k in sorted(stat): print(k[0], '| nodes in J:', k[1], '|', k[2], ':', stat[k])

main(int(sys.argv[1]), float(sys.argv[2]))
