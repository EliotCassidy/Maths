"""Exact small Hilbert-basis search and sparse paving certificates. Run without -O."""
from collections import Counter
from itertools import combinations, permutations, product, combinations_with_replacement
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def pairings(items):
    if not items:
        yield []
    for j in range(1, len(items)):
        for rest in pairings(items[1:j]+items[j+1:]):
            yield [(items[0], items[j]), *rest]


def k4_search():
    # Order edges 01 02 03 12 13 23. Enumerate degree-2 Hilbert elements.
    E = list(combinations(range(4), 2))
    triangles = [[i for i, e in enumerate(E) if u not in e] for u in range(4)]
    def total(w, subset):
        return sum(w[i] for i in subset)
    def feasible(w, k, pairs):
        # Box bounds implicit in enumeration. K4 forests need triangle and size bounds.
        return (sum(w) <= 3*k and all(total(w, T) <= 2*k for T in triangles)
                and all(total(w, C) <= k for C in pairs))
    for base in [False, True]:
        checks, holes = 0, []
        for pairs in pairings(list(range(6))):
            points = [[w for w in product(range(k+1), repeat=6)
                       if (not base or sum(w)==3*k) and feasible(w, k, pairs)]
                      for k in (1, 2)]
            sums = {tuple(map(sum, zip(x, y)))
                    for x, y in combinations_with_replacement(points[0], 2)}
            checks += len(points[1])
            holes += [(pairs, w) for w in points[1] if w not in sums]
        assert holes == [([(0,5),(1,4),(2,3)], (1,)*6)]
        print("K4", "base" if base else "independence", "degree-2 points", checks,
              "holes", holes)


def triangulation(heights):
    # Work in the lattice after dropping the last coordinate. Homogenize.
    vertices = list(heights)
    A = [[1]*len(vertices)] + [[(v >> k)&1 for v in vertices] for k in range(6)]
    costs = list(heights.values())
    def pivot(rows, i, j):
        assert abs(rows[i][j]) == 1
        norm = [rows[i][j]*x for x in rows[i]]
        return [norm if h == i else [x-row[j]*y for x,y in zip(row,norm)]
                for h,row in enumerate(rows)]
    # Reduce the initial 7 columns to identity by integer row operations.
    for j in range(7):
        i = next(i for i in range(j,7) if abs(A[i][j]) == 1)
        A[i], A[j] = A[j], A[i]
        A = pivot(A,j,j)
    initial = tuple(range(7))
    seen = {frozenset(initial)}
    todo = [(initial,A)]
    while todo:
        B, rows = todo.pop()
        # Strict lower supporting plane at B, residuals positive elsewhere.
        d = costs.copy()
        for b,row in zip(B,rows):
            d = [x-costs[b]*y for x,y in zip(d,row)]
        assert all(x == 0 if j in B else x > 0 for j,x in enumerate(d))
        for i,row in enumerate(rows):
            # The ridge is on the outside boundary iff there is no negative entry.
            opposite = [j for j,t in enumerate(row) if t < 0]
            if not opposite:
                continue
            # Minimize d[j] / (-row[j]) using exact cross products.
            p = opposite[0]
            for j in opposite[1:]:
                if d[j]*row[p] > d[p]*row[j]:
                    p = j
            assert row[p] == -1
            assert all(j==p or d[j]*row[p] < d[p]*row[j] for j in opposite)
            C = B[:i]+(p,)+B[i+1:]
            key = frozenset(C)
            if key not in seen:
                seen.add(key)
                todo.append((C,pivot(rows,i,p)))
    return len(seen)


def sparse_paving():
    triples = [sum(1<<j for j in t) for t in combinations(range(7),3)]
    def families(tail):
        yield ()
        for i,t in enumerate(tail):
            for smaller in families([s for s in tail[i+1:] if (s&t).bit_count()<=1]):
                yield (t,)+smaller
    labelled = list(families(triples))
    perms = [{t:sum(1<<p[i] for i in range(7) if (t>>i)&1) for t in triples}
             for p in permutations(range(7))]
    def orbit(f):
        return {frozenset(p[t] for t in f) for p in perms}
    reps, seen = [], set()
    for f in labelled:
        if frozenset(f) not in seen:
            reps.append(f)
            seen.update(orbit(f))
    assert len(seen)==len(labelled)==5596 and len(reps)==14
    # Match the otherwise exceptional families to verified regular subdivisions.
    certs, sizes = {}, Counter()
    for i,line in enumerate(Path(__file__).with_name("heights.txt").read_text().splitlines()):
        weights = dict(tuple(map(int,pair.split(':'))) for pair in line.split(','))
        assert weights.keys() <= set(triples)
        absent = frozenset(triples).difference(weights)
        assert absent not in certs
        certs.update(dict.fromkeys(orbit(absent),i))
        sizes[triangulation(weights)] += 1
    allowed = {t:{v for v in triples if v != t and v&t} for t in triples}
    used, exceptional = set(), 0
    for a in reps:
        for b in labelled:
            f = frozenset(a+b)
            if not set(triples).intersection(*(allowed[t] for t in f)):
                used.add(certs[f])
                exceptional += 1
    assert used==set(range(36))
    print("rank 3 on 7, families",len(labelled),"orbits",len(reps),
          "pairs checked",len(reps)*len(labelled),"no apex",exceptional,
          "exceptional unions up to isomorphism",len(used))
    print("unimodular simplices per exceptional representative (size, frequency)",
          sorted(sizes.items()),"total",sum(k*v for k,v in sizes.items()))


if __name__ == "__main__":
    k4_search()
    sparse_paving()
