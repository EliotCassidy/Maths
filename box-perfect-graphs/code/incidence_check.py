"""[COMPUTED] Incidence graph and fixed-pair tests. Brute MWSS only for testing."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
from random import Random

from incidence import nx, incidence, realize, verify_pair, saturated_binary_basis, forced_vertices
from intrinsic import Tests, circuits, g6_decode, is_perfect
from conjK_lib import from_edges, to_nx


def literal(k, columns):
    rows = [sum(1 << i for i, x in enumerate(columns) if x >> j & 1) for j in range(k)]
    if not all(c > 0 and not c.bit_count()%2 for c in columns):
        return False
    if not all(r > 0 and not r.bit_count()%2 for r in rows):
        return False
    if sum(r.bit_count() for r in rows)%4 != 2:
        return False
    return all(any((c & mask).bit_count()%2 for c in columns)
               for mask in range(1, (1 << k)-1))


def oracle(t, stats):
    def mwss(w):
        stats['queries'] += 1
        return max(t.S, key=lambda x: sum(a for i, a in enumerate(w) if x >> i & 1))
    return mwss


def check_graph(n, a, stats):
    G = to_nx(n, a)
    t = Tests(n, a)
    stats['graphs'] += 1
    for c in range(1, 1 << n):
        if not 3 <= c.bit_count() <= n-3:
            continue
        rows = [(i, q & c) for i, q in enumerate(t.Q) if q & c and not (q & c).bit_count()%2]
        for I in circuits(rows, c.bit_count()):
            R = [t.Q[i] for i in I]
            if any(not any(q >> i & 1 for q in R) for i in range(n) if c >> i & 1):
                continue
            answer = t.evaluate(c, I)
            before = stats['queries']
            actual = forced_vertices(G, c, R, oracle(t, stats))
            assert actual == (None if answer is None else answer[0])
            rounds = 1 if actual is None else n-c.bit_count()+1
            assert stats['queries']-before <= (2*n+1)*rounds
            stats['admissible' if actual is not None else 'rejected'] += 1


def run():
    assert __debug__
    for k in range(3, 7):
        stats = Counter()
        evens = [x for x in range(1, 1 << k) if x.bit_count()%2 == 0]
        for m in range(k, 8 if k < 6 else 7):
            for cols in combinations_with_replacement(evens, m):
                stats['tested'] += 1
                ok = incidence(k, cols)
                assert ok == literal(k, cols)
                if ok:
                    stats['valid'] += 1
                    if k < 5 or stats['valid'] <= 25:
                        H, c, R = realize(k, cols)
                        n, a = from_edges(len(H), H.edges)
                        t = Tests(n, a)
                        assert is_perfect(n, a) and t.evaluate(c, [t.Q.index(r) for r in R])
                        assert verify_pair(H, c, R, oracle(t, stats))
                        stats['realized'] += 1
        print(k, stats, flush=True)
    stats = Counter()
    for G in nx.graph_atlas_g():
        n, a = from_edges(len(G), G.edges)
        if is_perfect(n, a):
            check_graph(n, a, stats)
    print('atlas', stats, flush=True)
    data = Path(__file__).resolve().parents[1]/'data'
    names = ['cens9_small_obs', 'cens9_minimal9', 'k4f_minimal_10', 'minimal_nonTU_chordal_10']
    graphs = [g6_decode(line.split()[0]) for name in names
              for line in (data/(name+'.txt')).read_text().splitlines() if line.strip()]
    stats = Counter()
    for n, a in graphs:
        check_graph(n, a, stats)
    print('census', stats, flush=True)
    stats = Counter()
    rng = Random(102243)
    while stats['graphs'] < 100:
        n, a = rng.choice(graphs[:11])
        x = rng.randrange(1 << n)
        ext = [u | ((x >> i & 1) << n) for i, u in enumerate(a)] + [x]
        if is_perfect(n+1, ext):
            check_graph(n+1, ext, stats)
    print('random', stats, flush=True)
    # A full real basis with even determinant can lose rank upon reduction.
    for n in range(3, 16):
        basis = [[int(i == j) for j in range(n)] for i in range(n)]
        for _ in range(5*n):
            i, j = rng.sample(range(n), 2)
            basis[i] = [a+b for a,b in zip(basis[i], basis[j])]
            if rng.randrange(2):
                basis[i] = [2*x for x in basis[i]]
        assert len(saturated_binary_basis(basis)) == n


if __name__ == '__main__':
    run()
