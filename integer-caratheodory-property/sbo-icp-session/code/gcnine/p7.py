"""EXACT checks for Theorem P7. (1) Sets of five triples on seven points meeting pairwise in at
most one point: two isomorphism types, one of which has M(K4) as a deletion. (2) All loopless
rank-three matroids N with bases(N) inside bases(P7); those containing (3/7,...,3/7) violate
the gammoid count sum(|L|-2) <= c-3 on their c parallel classes."""
from itertools import combinations, permutations
P7 = [frozenset(map(int, l)) for l in ('014', '025', '135', '126', '346')]
tri = [frozenset(t) for t in combinations(range(7), 3)]
def five(i, cur):
    if len(cur) == 5: yield frozenset(cur); return
    for j in range(i, 35):
        if all(len(tri[j] & l) < 2 for l in cur): yield from five(j + 1, cur + [tri[j]])
left = set(five(0, [])); types = []
while left:
    s = next(iter(left)); orb = {frozenset(frozenset(p[e] for e in l) for l in s) for p in permutations(range(7))}
    # M(K4): six points, four of the triples, every point on two of them
    k4 = any(sum(e not in l for l in s) == 4 for e in range(7) if all(sum(f in l and e not in l for l in s) == 2 for f in range(7) if f != e))
    types.append((len(orb), k4, frozenset(P7) in orb)); left -= orb
print('five-line types (labelled copies, M(K4) deletion, is P7):', sorted(types))
assert len(types) == 2 and sorted(t[1:] for t in types) == [(False, True), (True, False)]

def partitions(l):
    if not l: yield []; return
    for p in partitions(l[1:]):
        yield [[l[0]]] + p
        for i in range(len(p)): yield p[:i] + [[l[0]] + p[i]] + p[i+1:]
def systems(c):
    cand = [frozenset(x) for k in range(3, c) for x in combinations(range(c), k)]
    def rec(i, cur):
        yield list(cur)
        for j in range(i, len(cand)):
            if all(len(cand[j] & l) < 2 for l in cur): yield from rec(j + 1, cur + [cand[j]])
    return list(rec(0, []))
S = {c: systems(c) for c in range(3, 8)}; total = 0; hit = []
for p in partitions(list(range(7))):
    c = len(p)
    if c < 3: continue
    cl = {e: i for i, q in enumerate(p) for e in q}
    need = [x for x in (frozenset(cl[e] for e in l) for l in P7) if len(x) == 3]
    for s in S[c]:
        if not all(any(x <= l for l in s) for x in need): continue
        total += 1
        size = lambda l: sum(len(p[i]) for i in l)
        if all(3 * len(q) <= 7 for q in p) and all(3 * size(l) <= 14 for l in s) and all(3 * (len(p[i]) + len(p[j])) <= 14 for i, j in combinations(range(c), 2)):
            hit.append((sum(len(l) - 2 for l in s), c - 3))
print('loopless submatroids', total, 'containing the point', len(hit), '(count, bound)', hit)
assert total == 121 and len(hit) == 4 and all(a > b for a, b in hit)
