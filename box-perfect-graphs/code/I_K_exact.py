"""Exact graph-side regression for Section 8. Run with Python 3.10+."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
from random import Random

import networkx as nx
import sympy as sp

from conjK_lib import (g6_decode, is_clean, is_k4free, is_perfect, maximal_cliques,
                       random_k4f_perfect_ext, stable_masks)
from I_explore import faces_full
from k4f_lib import from_edges, induced_sub
from k4f_clean import odd_clique_cycles


@cache
def det(rows):
    """Square 0/1 matrix with rows encoded as bit masks; callers keep the
    selected column bits in their original positions. Missing columns give 0.
    """
    if not rows:
        return 1
    cols = 0
    for q in rows:
        cols |= q
    if cols.bit_count() < len(rows):
        return 0
    a, *rest = rows
    value = 0
    while a:
        b = a & -a
        a ^= b
        sign = (-1)**((cols & (b-1)).bit_count())
        value += sign * det(tuple(q & ~b for q in rest))
    return value


def matrix(rows, n):
    return sp.Matrix([[(q >> j) & 1 for j in range(n)] for q in rows])


def inspect(rows):
    """Select a row basis by fraction-free elimination and compare minors."""
    pivots, basis, cols = {}, [], 0
    for q in rows:
        cols |= q
        v = {i: 1 for i in range(q.bit_length()) if q >> i & 1}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                basis.append(q)
                break
            u = pivots[i]
            w = {j: u[i]*v.get(j, 0) - v[i]*u.get(j, 0) for j in u.keys() | v.keys()}
            v = {j: a for j, a in w.items() if a}
    r = len(basis)
    bits = [1 << i for i in range(cols.bit_length()) if cols >> i & 1]
    if r == len(bits):
        return r, False
    first = None
    for sub in combinations(bits, r):
        mask = sum(sub)
        a = abs(det(tuple(q & mask for q in basis)))
        if a:
            if first and a != first:
                return r, True
            first = a
    assert first
    return r, False


def directions(M):
    # Every circuit is fundamental for some column basis. Enumerate the
    # r+1 sets containing a basis and retain even circuits with smaller support.
    r = M.rank()
    seen = set()
    for sub in combinations(range(M.cols), r+1):
        ker = M[:, sub].nullspace()
        if len(ker) == 1:
            d = {i: x for i, x in zip(sub, ker[0]) if x}
            key = tuple(d)
            if key not in seen and len(set(map(abs, d.values()))) > 1:
                seen.add(key)
                yield d


def verify(n, adj, stats, census=False):
    assert is_k4free(n, adj) and is_perfect(n, adj)
    S, Q = stable_masks(n, adj), maximal_cliques(n, adj)
    info = {}
    det.cache_clear()
    for face, (T, full) in faces_full(n, adj, S, Q).items():
        if full:
            info[face] = (T, *inspect([Q[i] for i in T]))
    stats['graphs'] += 1
    stats['faces'] += len(info)
    # Independently enumerate cycles, including on faces carrying zeros.
    for X, C in odd_clique_cycles(n, adj, Q):
        if is_clean(n, adj, X, C, S, Q):
            face = sum(1 << i for i, s in enumerate(S) if all(s & Q[c] for c in C))
            assert face in info and info[face] == (C, len(C), True)
            stats['clean'] += 1
    for face, (T, r, bad) in info.items():
        if not bad:
            continue
        stats['bad'] += 1
        above = [(U, k, b) for f, (U, k, b) in info.items() if f != face and f & face == face]
        if len(T) > r:
            stats['dependent_bad'] += 1
            assert any(k == r-1 and b for U, k, b in above)
        if any(k == r-1 and b for U, k, b in above):
            continue
        stats['good_covers'] += 1
        # The gap consequence for every cycle presentation on these rows.
        for X, C in odd_clique_cycles(n, adj, [Q[j] for j in T]):
            assert len(C) == len(T)
            pairs = {frozenset(i for i in X if Q[j] >> i & 1): Q[j] for j in T}
            order = nx.cycle_basis(nx.Graph([tuple(e) for e in pairs]))[0]
            rows = [pairs[frozenset((order[i-1], v))] for i, v in enumerate(order)]
            for w in set(range(n)) - set(X):
                indices = [i for i, q in enumerate(rows) if q >> w & 1]
                if not indices:
                    assert not census
                    continue
                gaps = [(i - indices[j-1] - 1) % len(T) for j, i in enumerate(indices)]
                if any(g % 2 for g in gaps):
                    assert sorted(gaps) == [0, len(T)-2]
                    stats['duplicate_columns'] += 1
                else:
                    assert len(indices) % 2
                    stats['odd_columns'] += 1
            if census:
                assert n <= 2 * len(T)
            stats['presentations'] += 1
        assert len(T) == r and not any(b for _, _, b in above)
        M = matrix([Q[i] for i in T], n)
        assert M.rank() == r
        bad_d = list(directions(M))
        assert bad_d
        for d in bad_d:
            stats['directions'] += 1
            assert len(d) == r+1 and M[:, list(d)].rank() == r
            scale = min(map(abs, d.values()))
            assert sorted(abs(x)/scale for x in d.values()) == [1]*r + [2]
            X = [i for i in d if abs(d[i]) == scale]
            edges = [tuple(i for i in X if Q[j] >> i & 1) for j in T]
            assert all(len(e) == 2 for e in edges)
            H = nx.Graph(edges)
            assert len(H) == r and nx.is_connected(H) and r % 2
            assert all(k == 2 for _, k in H.degree) and is_clean(n, adj, X, T, S, Q)
            for U, k, _ in above:
                if k == r-1:
                    mask = sum(1 << i for i in d)
                    assert inspect([Q[j] & mask for j in U]) == (k, False)


def atlas():
    stats = Counter()
    for graph in nx.graph_atlas_g():
        n, adj = from_edges(len(graph), graph.edges)
        if not n or not is_k4free(n, adj) or not is_perfect(n, adj):
            continue
        verify(n, adj, stats)
        # Lift every proper full-support face after a vertex deletion,
        # comparing the actual tight rows before and after the embedding.
        S, Q = stable_masks(n, adj), maximal_cliques(n, adj)
        for z in range(n):
            keep = [i for i in range(n) if i != z]
            m, reduced = induced_sub(n, adj, keep)
            A, B = stable_masks(m, reduced), maximal_cliques(m, reduced)
            lifted = [sum(1 << i for j, i in enumerate(keep) if a >> j & 1) for a in A]
            assert set(lifted) == {s for s in S if not s >> z & 1}
            for face, (T, full) in faces_full(m, reduced, A, B).items():
                if not full:
                    continue
                vertices = [s for i, s in enumerate(lifted) if face >> i & 1]
                rows = [q for q in Q if all(s & q for s in vertices)] + [1 << z]
                r, bad = inspect([B[i] for i in T])
                assert inspect(rows) == (r + 1, bad)
                stats['lifts'] += 1
                stats['bad_lifts'] += bad
    print('atlas', dict(stats), flush=True)


if __name__ == '__main__':
    atlas()
    data = Path(__file__).resolve().parents[1] / 'data'
    graphs = [g6_decode(line.split()[0]) for n in (6, 8, 10)
              for line in (data / f'k4f_minimal_{n}.txt').read_text().splitlines()]
    stats = Counter()
    for g in graphs:
        verify(*g, stats, census=True)
    print('census', dict(stats), flush=True)
    stats = Counter()
    rng = Random(239)
    for _ in range(100):
        n, adj = rng.choice(graphs[:7] if rng.random() < 0.6 else graphs)
        g = random_k4f_perfect_ext(n, adj, rng.randint(1, 3 if n < 10 else 2), rng=rng)
        if g:
            verify(*g, stats)
    print('extensions', dict(stats))
