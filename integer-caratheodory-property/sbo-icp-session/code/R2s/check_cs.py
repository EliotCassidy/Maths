"""Check Theorem CS (crossed squares) on (paving M1, partition M2) pairs: for EVERY full-dimensional split join
(G0,G1) at every e (= every split vertex at generic p), with W = Frac(G0) cap Frac(G1):
  (i)  the M1 face partitions on W have <= 2 blocks on each side; M2 blocks on W agree on both sides;
  (ii) sum over M2-blocks of (|S_k cap W| - 1) <= 2;
  (iii) index in {1,2}; index 2 iff exactly two M2-blocks meet W in 2 elements {f1,g1},{f2,g2} and the
        side-0 and side-1 M1 two-block partitions restricted to these 4 elements are the two other perfect matchings.
SBO is NOT assumed (the local theorem holds for every paving M1).  Also run on Examples A, B."""
import sys, random
from lib9 import *
from anat import tight_sets, components
from allbad import ss_joins
from examples import ALL

def frac(G, n): return [f for f in range(n) if len({(g >> f) & 1 for g in G}) == 2]

def check_pair(n, B1, B2, blocksets, label):
    C, V = common(B1, B2, n)
    if len(V) < 3: return None
    Q = Poly(V); Q.face_lattice(); r1 = rank_fn(B1, n); r2 = rank_fn(B2, n)
    stats = {'joins': 0, 'bad': 0, 'viol': 0}
    for e in range(n):
        if len({v[e] for v in V}) < 2: continue
        for G0, G1, ix in ss_joins(Q, e):
            stats['joins'] += 1
            g0 = [C[i] for i in G0]; g1 = [C[i] for i in G1]
            W = set(frac(g0, n)) & set(frac(g1, n))
            P = {}
            for side, G in ((0, g0), (1, g1)):
                for j, (Bj, rj) in enumerate(((B1, r1), (B2, r2))):
                    comps = components(tight_sets(Bj, G, n, e, side, rj), n, e)
                    P[(side, j)] = sorted((frozenset(c) & W for c in comps if set(c) & W), key=lambda b: tuple(sorted(b)))
            ok = len(P[(0, 0)]) <= 2 and len(P[(1, 0)]) <= 2 and P[(0, 1)] == P[(1, 1)]
            sizes = [len(b) for b in P[(0, 1)]]
            ok = ok and sum(s - 1 for s in sizes) <= 2
            two = [b for b in P[(0, 1)] if len(b) == 2]
            cs = False
            if len(two) == 2 and sum(s - 1 for s in sizes) == 2:
                Y = two[0] | two[1]
                m2 = {frozenset(b) for b in two}
                def match(part):
                    bl = [b & Y for b in part if b & Y]
                    if len(bl) != 2 or any(len(b) != 2 for b in bl): return None
                    return {frozenset(b) for b in bl}
                m0 = match(P[(0, 0)]); m1 = match(P[(1, 0)])
                # side matchings given by block membership: each M1 block of size 2 on Y ... but a block is a 'colour class';
                # the induced pairing is by equal membership; perfect matchings of Y: m2, m0, m1 must be pairwise distinct
                cs = m0 is not None and m1 is not None and len({frozenset(m2), frozenset(m0), frozenset(m1)}) == 3
            if ix > 1: stats['bad'] += 1
            if not ok or ix > 2 or (ix == 2) != cs:
                stats['viol'] += 1
                print('VIOLATION', label, 'e', e, 'ix', ix, 'W', sorted(W), P, flush=True)
    print(label, 'dim', Q.d, stats, flush=True)
    return stats

if __name__ == '__main__':
    for ex in ('A', 'B'):
        n, B1, B2, names = ALL[ex]()
        check_pair(n, B1, B2, None, 'Example' + ex)
    seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed); done = 0
    while done < N:
        n = rng.randint(7, 9); r = rng.randint(3, min(5, n - 3))
        hyps = random_paving(n, r, rng, tries=rng.randint(4, 40), sparse=rng.random() < 0.3)
        if not hyps: continue
        part = random_partition(n, r, rng)
        if part is None: continue
        blocks, caps = part
        B1 = paving_bases(n, r, hyps); B2 = partition_bases(blocks, caps, n)
        C, V = common(B1, B2, n)
        if len(V) < 6 or len(V) > 26: continue
        d = Chart(V).d
        if d < 3 or d > 5: continue
        done += 1
        check_pair(n, B1, B2, blocks, 'n=%d r=%d hyps=%s blocks=%s caps=%s' % (n, r, hyps, blocks, caps))
