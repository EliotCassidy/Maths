"""Recheck the chordal extension census with exact Ghouila-Houri tests.

Regenerate connected chordal graphs by adjoining a simplicial vertex.
No counts or labels from the stored lists enter candidate generation.
"""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import networkx as nx

DATA = Path(__file__).resolve().parents[2] / "data"

# Each of the ten columns has a five-bit lane. Signed sums range from
# -10 to 10, so adding 16, then adding 1 or subtracting 2, stays in-lane.
ONE = sum(1 << (5*j) for j in range(10))
HIGH = 16*ONE
PACK = [sum(1 << (5*j) for j in range(10) if m & (1 << j))
        for m in range(1024)]


def extend(sums, new_row):
    """Given subset sums for a TU family, check adding one more row."""
    # For each subset containing the new row, give that row sign +.
    # Enumerate submasks of the other rows to receive sign -.
    for mask, total in enumerate(sums):
        if mask.bit_count() < 2:
            continue
        z = HIGH + new_row + total
        neg = mask
        while True:
            w = z - 2*sums[neg]
            if ((w + ONE) & HIGH) == HIGH and ((w - 2*ONE) & HIGH) == 0:
                break
            if not neg:
                return False
            neg = (neg-1) & mask
    return True


@lru_cache(maxsize=32768)
def tu_sums(rows):
    assert len(rows) <= 10
    sums = [0]
    for row in rows:
        weight = PACK[row]
        if not extend(sums, weight):
            return None
        sums += [z + weight for z in sums]
    return sums


def deletion_is_tu(rows, vertex):
    # Maximal cliques after deletion are the maximal nonempty traces.
    traces = {r & ~(1 << vertex) for r in rows} - {0}
    maximal = tuple(sorted(r for r in traces if
                           not any(r != t and r & t == r for t in traces)))
    return tu_sums(maximal) is not None


def profile(g):
    # A cheap invariant only. Confirm all identifications by isomorphism.
    return tuple(sorted(tuple(sorted(g.degree(w) for w in g[v])) for v in g))


@lru_cache(maxsize=None)
def parents(n):
    if n == 1:
        return [nx.empty_graph(1)]
    buckets = defaultdict(list)
    for g in parents(n-1):
        for clique in nx.enumerate_all_cliques(g):
            h = g.copy()
            h.add_edges_from((v, n-1) for v in clique)
            group = buckets[profile(h)]
            if not any(nx.is_isomorphic(h, t) for t in group):
                group.append(h)
    graphs = [h for group in buckets.values() for h in group]
    if n in (8, 9):
        archived = read(f"chordal_conn_{n}")
        assert len(archived) == len(graphs)
        for h in archived:
            group = buckets[profile(h)]
            t, = (t for t in group if nx.is_isomorphic(h, t))
            group.remove(t)
    return graphs


def read(name):
    return [nx.from_graph6_bytes(s) for s in (DATA / (name+'.txt')).read_bytes().split()]


def census(n):
    all_parents = parents(n-1)
    count = 0
    results = []
    for g in all_parents:
        assert set(g) == set(range(n-1))
        rows = tuple(sorted(sum(1 << v for v in c) for c in nx.find_cliques(g)))
        sums = tu_sums(rows)
        if sums is None:
            continue
        count += 1
        tried = set(rows)
        for r in rows:
            q = (r-1) & r
            while q:
                if q not in tried:
                    tried.add(q)
                    # Expansion at the simplicial column reduces the TU
                    # test to adjoining the neighbourhood row on the parent.
                    if not extend(sums, PACK[q]):
                        enlarged = rows + (q | (1 << (n-1)),)
                        if all(deletion_is_tu(enlarged, v) for v in g):
                            h = g.copy()
                            h.add_edges_from((v, n-1) for v in g if q & (1 << v))
                            if not any(nx.is_isomorphic(h, t) for t in results):
                                results.append(h)
                q = (q-1) & r
    print(n, len(all_parents), count, len(results), flush=True)
    if n >= 9:
        expected = read(f"minimal_nonTU_chordal_{n}")
        assert len(expected) == len(results)
        assert all(any(nx.is_isomorphic(h, t) for t in expected) for h in results)
    return len(results)


if __name__ == '__main__':
    print("order parents TU-parents minimal-classes")
    counts = [census(n) for n in range(6, 11)]
    assert counts == [1, 1, 1, 3, 7]
