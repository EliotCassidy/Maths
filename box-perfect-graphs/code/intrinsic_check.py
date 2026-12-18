"""[COMPUTED] Independent tests of intrinsic.py. Python 3.10+, assertions on."""
from collections import Counter
from functools import reduce
from itertools import combinations, product
from operator import and_, or_, xor
from pathlib import Path
from random import Random

import networkx as nx

from conjK_lib import from_edges, g6_decode, g6_encode, is_perfect, to_nx
from intrinsic import Tests, analyze, bits, bitsets
from I_K_exact import det, inspect
from structure_exact import mask, certificate


def direct(t, stats, maximal=True):
    """Use all odd subcliques and brute-force row subsets, no span algorithm."""
    V = t.V
    Q = [u for u in range(1, V+1) if any(u & q == u for q in t.Q)]
    found = {}
    for c in range(1, V+1):
        m = c.bit_count()
        if not 3 <= m <= t.n-3:
            continue
        rows = [q for q in (t.Q if maximal else Q)
                if q & c and not (q & c).bit_count()%2]
        for k in range(3, m+1):
            for R in combinations(rows, k):
                if reduce(or_, R) & c != c or reduce(xor, R) & c:
                    continue
                if sum((q & c).bit_count() for q in R)%4 != 2:
                    continue
                if any(not (reduce(xor, sub) & c) for j in range(1, k)
                       for sub in combinations(R, j)):
                    continue
                stats['tested'] += 1
                T = [s for s in t.S if all(s & q for q in R)]
                D = 0
                for q in Q:
                    if (q & c).bit_count()%2:
                        avoid = [s for s in T if not s & q]
                        if not avoid:
                            break
                        D |= reduce(and_, avoid)
                else:
                    assert D & c == c and not D & ~reduce(or_, R)
                    found[c, R] = D
    return found


def face_supports(t, stats):
    """Enumerate all face supports via tight rows, including coordinate equations."""
    det.cache_clear()
    cuts = [(q, sum(1 << i for i, s in enumerate(t.S) if s & q)) for q in t.Q]
    cuts += [(1 << j, sum(1 << i for i, s in enumerate(t.S) if not s >> j & 1))
             for j in range(t.n)]
    faces = {(1 << len(t.S))-1}
    for _, cut in cuts:
        faces |= {f & cut for f in faces if f & cut}
    stats['faces'] += len(faces)
    bad = set()
    for f in faces:
        rows = [q for q, cut in cuts if f & cut == f]
        r, fail = inspect(rows)
        if fail:
            assert r <= t.n-3
            stats['bad'] += 1
            bad.add(reduce(or_, (t.S[i] for i in bits(f)), 0))
    return bad


def check(n, a, stats, brute=True):
    s = g6_encode(n, a)
    result = analyze(s)
    stats[result['status']] += 1
    t = Tests(n, a)
    assert 'imperfect' not in result
    found = {(c, R): d for c, R, d, _ in t.patterns()}
    assert len(found) == result['patterns']
    stats['patterns'] += len(found)
    if brute:
        assert found == direct(t, stats), s
    bad = face_supports(t, stats)
    essential = reduce(and_, bad, t.V)
    assert result['status'] == ('box-perfect' if not bad else
                                'minimal' if essential == t.V else 'nonminimal'), s
    assert result['dispensable'] == list(bits(t.V ^ essential)), s
    # Compare every W, not just single deletions, with the containment theorem.
    predicted = set()
    for c, R in found:
        T = [x for x in t.S if all(q & x for q in R)]
        odd = [q for q in t.Q if (q & c).bit_count()%2]
        for W in range(t.V+1):
            if c & W != c:
                continue
            usable = [x for x in T if not x & ~W]
            if (reduce(or_, usable, 0) & c == c and
                    all(any(not q & x for x in usable) for q in odd)):
                predicted.add(W)
    assert predicted == {W for W in range(t.V+1) if any(W & u == u for u in bad)}, s
    stats['subsets'] += t.V+1
    return result


def template():
    R = list(map(mask, '015 126 237 34 40'.split()))
    S = list(map(mask, '4567 036 147 245'.split()))
    c = mask('01234')
    certificate(R, S, c, 8)
    pairs = lambda F: {e for q in F for e in combinations(bits(q), 2)}
    free = sorted(set(combinations(range(8), 2)) - pairs(R+S))
    assert free == [(0, 2), (0, 7), (1, 3), (3, 5)]
    stats = Counter()
    for choice in product([0, 1], repeat=4):
        p, q, r, s = choice
        edges = pairs(R) | {e for e, b in zip(free, choice) if b}
        n, a = from_edges(8, edges)
        t = Tests(n, a)
        assert set(S) == {x for x in t.S if all(x & u for u in R)}
        assert t.evaluate(c, [t.Q.index(u) for u in R])[0] == 255
        assert is_perfect(n, a) == bool(p or r)
        if not p and not r:
            stats['imperfect'] += 1
            continue
        result = check(n, a, stats)
        assert (result['status'] == 'minimal') == (not (p*q or r*s))
        # Free-pair rule with all candidate rows, including nonmaximal.
        all_pairs = direct(t, Counter(), False)
        assert reduce(and_, all_pairs.values(), 255) == 255 ^ bitsets(result['dispensable'])
    print('template', dict(stats), flush=True)


def atlas():
    stats = Counter()
    # Independent perfection check by colour partitions for every induced graph.
    for G in nx.graph_atlas_g():
        n, a = from_edges(len(G), G.edges)
        t = Tests(n, a)
        chi = [0]
        failures = []
        for W in range(1, 1 << n):
            chi.append(1+min(chi[W ^ x] for x in t.S if x and x & W == x))
            if chi[-1] > max((q & W).bit_count() for q in t.Q):
                failures.append(W)
        assert is_perfect(n, a) == (not failures)
        if failures:
            status = analyze(g6_encode(n, a))['status']
            assert (status == 'minimal') == (failures == [t.V])
            stats['imperfect '+status] += 1
        else:
            check(n, a, stats)
    print('atlas', dict(stats), flush=True)


def run():
    assert __debug__
    atlas()
    template()
    stats = Counter()
    n, a = g6_decode('FxVD?')
    assert check(n, a, stats)['status'] == 'box-perfect'
    g = nx.contracted_nodes(to_nx(n, a), 4, 3, self_loops=False)
    assert nx.is_isomorphic(g, to_nx(*g6_decode('EyuG')))
    assert check(*g6_decode('EyuG'), stats)['status'] == 'minimal'
    assert check(*g6_decode('Ilu]@_Wz_'), stats)['status'] == 'minimal'
    print('contraction and J', dict(stats), flush=True)
    names = ['cens9_small_obs', 'cens9_minimal9', 'k4f_minimal_10',
             'minimal_nonTU_chordal_10']
    data = Path(__file__).resolve().parents[1] / 'data'
    graphs = [g6_decode(line.split()[0]) for name in names
              for line in (data / (name+'.txt')).read_text().splitlines() if line.strip()]
    rng = Random(9517)
    stats = Counter()
    for _ in range(100):
        while True:
            n, a = rng.choice(graphs[:11])
            x = rng.randrange(1 << n)
            ext = [u | ((x >> i & 1) << n) for i, u in enumerate(a)] + [x]
            if is_perfect(n+1, ext):
                break
        check(n+1, ext, stats)
    print('random', dict(stats), flush=True)
    stats = Counter()
    for n, a in graphs:
        result = check(n, a, stats)
        assert result['status'] == 'minimal'
        if result['patterns'] > 1:
            print(g6_encode(n, a), [(len(R), c.bit_count())
                                   for c, R, _, _ in Tests(n, a).patterns()], flush=True)
    print('pooled lists', dict(stats), flush=True)


if __name__ == '__main__':
    run()
