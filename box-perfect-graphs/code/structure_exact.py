"""Section 9 checks. Python 3.10+, with assertions enabled. All arithmetic exact.
Run from anywhere. Uses only combinatorics for the parity test.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random

import networkx as nx
import sympy as sp

from I_K_exact import det, directions, inspect, matrix
from parity_obstruction import bits, smallest, verify as verify_cover, whole_graph
from I_explore import faces_full
from conjK_lib import is_perfect
from k4f_lib import from_edges, g6_decode, g6_encode, maximal_cliques, stable_masks, to_nx


def mask(s):
    return sum(1 << int(i) for i in s)


def even_cores(rows, n):
    """Enumerate all nonempty subsets meeting each row evenly."""
    basis = {}
    for q in rows:
        while q:
            i = q.bit_length()-1
            if i not in basis:
                basis[i] = q
                break
            q ^= basis[i]
    vectors = [0]
    for j in range(n):
        if j in basis:
            continue
        v = 1 << j
        for i in sorted(basis):
            if (v & basis[i]).bit_count() % 2:
                v |= 1 << i
        vectors += [w ^ v for w in vectors]
    return vectors[1:]


def binary_basis(vectors):
    basis = {}
    chosen = []
    for v in vectors:
        u = v
        while u:
            i = u.bit_length()
            if i not in basis:
                basis[i] = u
                chosen.append(v)
                break
            u ^= basis[i]
    return chosen


def certificate(B, points, core, n):
    """Test the rank-free set conditions directly on a proposed template."""
    assert len(B) == core.bit_count()
    assert len(B) + len(points) == n + 1
    assert all((s & q).bit_count() == 1 for s in points for q in B)
    assert all(any(s >> v & 1 for s in points) for v in range(n))
    for vectors in (B, [2*s+1 for s in points]):
        sums = {0}
        for v in vectors:
            assert v not in sums
            sums |= {u ^ v for u in sums}
    assert all((q & core).bit_count() > 0 and not (q & core).bit_count()%2 for q in B)
    possible = []
    for choice in range(1, 1 << len(B)):
        odd = total = 0
        for i, q in enumerate(B):
            if choice >> i & 1:
                odd ^= q & core
                total += (q & core).bit_count()
        if not odd:
            possible.append(total % 4)
    assert possible == [2]


def parity(rows, core):
    """Solve the even column / odd half-total conditions over GF(2)."""
    pivots = {}
    for q in rows:
        t = q & core
        k = t.bit_count()
        if not k or k % 2:
            return False
        u = 2*t + (k//2 % 2)
        while u:
            i = u.bit_length()
            if i not in pivots:
                pivots[i] = u
                break
            u ^= pivots[i]
    return 1 in pivots


def flag(rows, S):
    # Grow a flag by relaxing the smallest possible number (by inclusion)
    # of tight cliques. Each relaxation is witnessed by a stable set.
    B, witnesses = [], []
    while rows:
        choices = [(tuple(q for q in rows if not q & s), s) for s in S]
        lost, s = min((pair for pair in choices if pair[0]), key=lambda p: len(p[0]))
        B.append(lost[0])
        witnesses.append(s)
        rows = [q for q in rows if q not in lost]
    # The missed-clique matrix is triangular with diagonal one.
    assert all(not q & s for q, s in zip(B, witnesses))
    assert all(q & witnesses[i] for j, q in enumerate(B) for i in range(j))
    return B


def minors(B, n):
    for cols in combinations(range(n), len(B)):
        core = sum(1 << j for j in cols)
        value = abs(det(tuple(q & core for q in B)))
        if value:
            yield value, cols, core


def verify(n, a, stats):
    assert is_perfect(n, a)
    det.cache_clear()
    S, Q = stable_masks(n, a), maximal_cliques(n, a)
    info = {}
    stats['graphs'] += 1
    for f, (T, fs) in faces_full(n, a, S, Q).items():
        if not fs:
            continue
        rows = [Q[i] for i in T]
        r, bad = inspect(rows)
        info[f] = rows, r, bad
        stats['faces'] += 1
        found = any(parity(rows, c) for c in even_cores(rows, n))
        assert not found or bad
        stats['parity'] += found
        stats['bad'] += bad
    result = whole_graph(n, a)
    if result:
        cover, marked, selected = result
        verify_cover(n, a, dict(vertices=list(range(n)), marked=list(bits(marked)),
                                stable_cover=[list(bits(s)) for s in cover],
                                selected_cliques=[list(bits(q)) for q in selected]))
        stats['certified_graphs'] += 1
    assert bool(result) == any(bad for rows, r, bad in info.values())
    for f, (rows, r, bad) in info.items():
        if not bad:
            continue
        B = flag(rows, S)
        vals = list(minors(B, n))
        assert len(B) == r and min(x[0] for x in vals) == 1
        if any(b and k == r-1 and h & f == f for h, (_, k, b) in info.items()):
            continue
        stats['good_covers'] += 1
        assert {x[0] for x in vals} == {1, 2}
        points = [v >> 1 for v in binary_basis(2*s+1 for i, s in enumerate(S) if f >> i & 1)]
        M = matrix(B, n)
        for val, cols, core in vals:
            if val != 2:
                continue
            assert parity(rows, core)
            certificate(B, points, core, n)
            N = M[:, cols].inv() * M
            for j in range(n):
                u = list(map(abs, N[:, j]))
                assert (sum(u) == 0 or sorted(u) == [0]*(r-1)+[1]
                        or set(u) == {sp.Rational(1, 2)})
            stats['max_bases'] += 1
        for d in directions(M):
            scale = min(map(abs, d.values()))
            assert sorted(abs(x)/scale for x in d.values()) == [1]*r + [2]
            stats['circuits'] += 1
        assert any(parity(rows, c) for c in even_cores(rows, n))


def ten():
    # Build from the seven maximal cliques, then enumerate the entire
    # face lattice, including all intersections with coordinate zero faces.
    Q = list(map(mask, '0149 0169 0345 0459 129 237 348'.split()))
    n, a = from_edges(10, set(e for q in Q for e in combinations(
        [i for i in range(10) if q >> i & 1], 2)))
    assert g6_encode(n, a) == 'Ilu]@_Wz_'
    assert set(maximal_cliques(n, a)) == set(Q)
    assert is_perfect(n, a)
    assert max(x.bit_count() for x in a) < 9
    for x in a:
        if x.bit_count() == 2:
            assert all(x & a[i] for i in range(n) if x >> i & 1)
    S = stable_masks(n, a)
    cuts = [(q, sum(1 << i for i, s in enumerate(S) if s & q)) for q in Q]
    cuts += [(1 << j, sum(1 << i for i, s in enumerate(S) if not s >> j & 1))
             for j in range(n)]
    faces = {(1 << len(S))-1}
    for _, cut in cuts:
        faces |= {f & cut for f in faces if f & cut}
    bad = []
    for f in faces:
        rows = [q for q, cut in cuts if f & cut == f]
        r, fail = inspect(rows)
        verts = [s for i, s in enumerate(S) if f >> i & 1]
        # Independent check on the direction space, flipping base coordinates.
        assert inspect([s ^ verts[0] for s in verts[1:]]) == (n-r, fail)
        if fail:
            bad.append((rows, verts))
    (rows, verts), = bad
    assert rows == [Q[i] for i in (1, 3, 4, 5, 6)]
    assert set(verts) == set(map(mask, '789 39 2568 246 1578 028'.split()))
    patterns = [tuple(s >> i & 1 for s in verts) for i in range(n)]
    assert len(set(patterns)) == n and all(any(p) for p in patterns)
    assert sum(sum(q >> i & 1 for q in rows) == 1 for i in range(n)) == 4
    assert {v for v, _, _ in minors(rows, n)} == {1, 2}
    assert parity(rows, mask('01234'))
    certificate(rows, verts, mask('01234'), n)
    # The counterexample does have an unrestricted reverse split.
    keep = [1, 3, 4, 5, 6, 7, 8, 9]
    G = to_nx(n, a)
    H = G.subgraph(keep).copy()
    H.add_edges_from((10, i) for i in set(G[0]) | set(G[2]))
    assert nx.is_chordal(H)
    assert nx.is_isomorphic(H.subgraph([1, 3, 4, 7, 8, 10]),
                            to_nx(*g6_decode('EyuG')))
    assert set(even_cores(rows, n)) == {c for c in range(1, 1 << n)
                                        if all((q & c).bit_count()%2 == 0 for q in rows)}
    assert smallest(n, a)['vertices'] == list(range(n))
    # A *good* face using nonmaximal cliques also has a det-2 block.
    other = list(map(mask, '8 27 016 035 045 059 348'.split()))
    points = list(map(mask, '5678 2568 1578 078'.split()))
    assert all(any(q & u == q for u in Q) for q in other)
    assert all(s in S and all(q & s for q in other) for s in points)
    assert inspect([s ^ points[0] for s in points[1:]]) == (3, False)
    assert inspect(other) == (7, False)
    assert det(tuple(q & mask('0345789') for q in other)) == -2
    assert all(sum(q >> i & 1 for q in other) == 1 for i in [1, 2, 6])
    print('ten vertices', len(S), 'stable sets,', len(faces), 'nonempty faces,',
          len(bad), 'bad', flush=True)
    return n, a


def run(label, graphs):
    stats = Counter()
    for n, a in graphs:
        verify(n, a, stats)
    print(label, dict(stats), flush=True)


if __name__ == '__main__':
    data = Path(__file__).resolve().parents[1] / 'data'
    run('example', [ten()])
    names = ['cens9_small_obs', 'cens9_minimal9', 'k4f_minimal_10',
             'minimal_nonTU_chordal_10']
    graphs = [g6_decode(line.split()[0]) for name in names
              for line in (data / (name+'.txt')).read_text().splitlines() if line.strip()]
    run('census lists', graphs)
    run('atlas', ((len(g), a) for g in nx.graph_atlas_g() if len(g)
                  for _, a in [from_edges(len(g), g.edges)] if is_perfect(len(g), a)))
    rng = Random(91027)
    sample = []
    while len(sample) < 100:
        n, a = rng.choice(graphs[:38])
        x = rng.randrange(1 << n)
        ext = [u | ((x >> i & 1) << n) for i, u in enumerate(a)] + [x]
        if is_perfect(n+1, ext):
            sample.append((n+1, ext))
    run('random', sample)
