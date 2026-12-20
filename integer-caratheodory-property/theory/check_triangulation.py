"""Enumerate lower faces of the decision-tree lifting for the four-vertex example."""
from itertools import combinations, product
from collections import Counter

V = frozenset(range(4))
arcs = [(u, v) for v in range(1, 4) for u in range(4) if u != v]
trees = []
for t in product(*(arcs[i:i+3] for i in (0, 3, 6))):
    reached = {0}
    for _ in range(3):
        reached |= {v for u, v in t if u in reached}
    if reached == V:
        trees.append(frozenset(t))
assert len(trees) == 16

objectives = []
def visit(roots, tested, ids):
    if roots == V or not ids:
        return
    a = next(a for a in arcs if a[0] in roots and a[1] not in roots and a not in tested)
    yes = {i for i in ids if a in trees[i]}
    objectives.append(yes)
    visit(roots | {a[1]}, tested | {a}, yes)
    visit(roots, tested | {a}, ids - yes)

visit({0}, set(), set(range(len(trees))))
# Omit one coordinate per head. The omitted coordinate equals total mass minus
# the sum of the two remaining coordinates for that head.
points = [[1]+[int(a in t) for a in arcs if a[0]] for t in trees]
N = len(points[0])
# In an 8 x 8 augmented determinant each objective contributes a signed
# 0-1 determinant of absolute value <= 8! by the Leibniz formula.
# This base ensures the first nonzero coefficient dominates all later ones.
base = 100000
costs = [sum(base**j for j,s in enumerate(reversed(objectives)) if i in s)
         for i in range(len(trees))]

def test_basis(ids):
    # Solve points[ids] * z = costs[ids] by fraction-free Gauss-Jordan.
    rows = [points[i]+[costs[i]] for i in ids]
    prev = 1
    for j in range(N):
        p = next((p for p in range(j, N) if rows[p][j]), None)
        if p is None:
            return 0
        rows[p], rows[j] = rows[j], rows[p]
        pivot = rows[j][j]
        for k in range(N):
            if k != j:
                c = rows[k][j]
                rows[k] = [(pivot*a - c*b)//prev for a,b in zip(rows[k], rows[j])]
        prev = pivot
    numerators = [r[-1] for r in rows]
    slacks = [(sum(a*b for a,b in zip(x,numerators))-prev*h)*prev
              for x,h in zip(points,costs)]
    assert all(slacks[i] == 0 for i in ids)
    if min(slacks) < 0:
        return -1
    assert slacks.count(0) == N, 'a nonsimplicial lower face'
    return abs(prev)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    counts = Counter(test_basis(s) for s in combinations(range(len(points)), N))
    print('Singular subsets:',counts.pop(0))
    print('Bases outside lower hull:',counts.pop(-1))
    print('Lower facets by normalized volume:',dict(counts))
    assert set(counts) == {1}
