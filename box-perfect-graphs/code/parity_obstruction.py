"""Find a smallest induced obstruction in a small perfect graph (Corollary 9.7).

Example: python3 parity_obstruction.py 'Ilu]@_Wz_'
The search is exponential. The certificate uses the stable-set cover version,
so its verifier checks *all* common maximal cliques. No determinant tests.
"""
import json
from itertools import combinations
from functools import reduce
from operator import or_
import sys

from conjK_lib import g6_decode, is_perfect, maximal_cliques, stable_masks, induced_sub


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def spans(vectors):
    """Gaussian elimination with the original row indices retained."""
    pivots = {}
    relations = []
    for i, v in enumerate(vectors):
        src = 1 << i
        while v:
            k = v.bit_length()-1
            if k not in pivots:
                pivots[k] = (v, src)
                break
            w, t = pivots[k]
            v ^= w
            src ^= t
        if not v:
            relations.append(src)
    return pivots, relations


def cores(B, n):
    # A dependence among the vertex columns meets each clique evenly.
    _, rel = spans(sum(1 << i for i, q in enumerate(B) if q >> j & 1)
                   for j in range(n))
    current = 0
    for i in range(1, 1 << len(rel)):
        current ^= rel[(i & -i).bit_length()-1]
        yield current


def whole_graph(n, a):
    """Look for a stable cover on this vertex set, without deletion."""
    S, Q = stable_masks(n, a), maximal_cliques(n, a)
    hit = [sum(1 << i for i, s in enumerate(S) if q & s) for q in Q]
    stack = list(hit)
    seen = set()
    while stack:
        cover = stack.pop()
        if not cover or cover in seen:
            continue
        seen.add(cover)
        if reduce(or_, (S[i] for i in bits(cover)), 0) != (1 << n)-1:
            continue  # intersections only shrink the union
        common = [q for q, h in zip(Q, hit) if h & cover == cover]
        if len(common) >= 3:
            for c in cores(common, n):
                if not all(q & c for q in common):
                    continue
                # A sum equal to the last unit bit has even column
                # incidences but an odd sum of half the row weights.
                pivots, _ = spans(2*(q & c) + ((q & c).bit_count()//2 % 2)
                                  for q in common)
                if 0 in pivots:
                    rows = [common[i] for i in bits(pivots[0][1])]
                    return [S[i] for i in bits(cover)], c, rows
        stack.extend(cover & h for h in hit if cover & h != cover)
    return None


def verify(n, a, certificate):
    """Independently verify the obstruction, without minimality testing."""
    def as_mask(I):
        assert len(set(I)) == len(I) and all(0 <= i < n for i in I)
        return sum(1 << i for i in I)
    keep = certificate['vertices']
    U = as_mask(keep)
    cover = [as_mask(s) for s in certificate['stable_cover']]
    assert reduce(or_, cover, 0) == U and U
    assert all(not a[v] & s for s in cover for v in bits(s))
    c = as_mask(certificate['marked'])
    assert c and c & U == c
    # Exhaustive subset test independent of the maximal-clique enumerator.
    common = set()
    q = U
    while q:
        if all((q & s).bit_count() == 1 for s in cover):
            if all((a[i] & q) == q ^ (1 << i) for i in bits(q)):
                common.add(q)  # maximal automatically since the cover is spanning
        q = (q-1) & U
    assert all(q & c and (q & c).bit_count() % 2 == 0 for q in common)
    rows = [as_mask(q) for q in certificate['selected_cliques']]
    assert len(set(rows)) == len(rows) and set(rows) <= common
    assert all(sum(q >> i & 1 for q in rows) % 2 == 0 for i in bits(c))
    assert sum((q & c).bit_count() for q in rows) % 4 == 2


def smallest(n, a):
    if not is_perfect(n, a):
        raise ValueError('This test is for perfect graphs only.')
    # A bad face has rank >= 3 and dimension >= 3 (binary determinants
    # in orders one and two, on tight rows and on vertex differences).
    for k in range(6, n+1):
        for keep in combinations(range(n), k):
            found = whole_graph(*induced_sub(n, a, list(keep)))
            if found:
                cover, c, rows = found

                def original(x):
                    return [keep[i] for i in bits(x)]

                report = dict(vertices=list(keep), marked=original(c),
                              stable_cover=list(map(original, cover)),
                              selected_cliques=list(map(original, rows)))
                verify(n, a, report)
                return report
    return None


if __name__ == '__main__':
    for s in sys.argv[1:]:
        n, a = g6_decode(s)
        if n > 62 or not 1 <= n or len(s) != 1 + (n*(n-1)//2+5)//6:
            raise ValueError('Expected a short graph6 string.')
        report = smallest(n, a)
        print(json.dumps(dict(graph6=s, box_perfect=report is None, obstruction=report)))
