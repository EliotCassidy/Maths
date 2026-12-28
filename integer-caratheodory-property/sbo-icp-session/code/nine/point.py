"""Facet distances, two-base recovery, saturation and negative controls."""
from collections import Counter
from fractions import Fraction
from pathlib import Path

from audit import bases, rank_table
from mlib import affdim, relabel, saturated

M = bases((Path(__file__).parent / "small.txt").read_text().split()[7])
N = relabel(M, list(map(int, "013458267")))
V = sorted(set(M) & set(N))
assert len(V) == 67 and affdim(V, 9) == 8
p = [10, 10, 11, 10, 10, 11, 12, 11, 11]
k = 24
assert sum(p) == 4*k
r, t = rank_table(9, M), rank_table(9, N)
R = {a: min(r[a], t[a]) for a in range(1, 511)}
s = {a: k*h-sum(x for i, x in enumerate(p) if a >> i & 1) for a,h in R.items()}
assert min(s.values()) > 0
d = {b: {a: h-(b & a).bit_count() for a,h in R.items()} for b in V}
counts = Counter()
for b in V:
    ratios = {a: Fraction(s[a], h) for a,h in d[b].items() if h}
    m = min(ratios.values())
    tight = [a for a in ratios if ratios[a] == m]
    height = d[b][tight[0]]
    assert 0 < m < k and height in (2,3) and all(d[b][a] == height for a in tight)
    # A lattice point in the first contact face's affine hull congruent to b.
    assert any(all(a >> j & 1 for a in tight) for j in range(9))
    assert any(all(not (a >> j & 1) for a in tight) for j in range(9))
    counts[height, len(tight)] += 1
print("height, multiplicity", sorted(counts.items()))
pieces = [(75,8), (113,2), (166,2), (172,1), (300,1), (356,2), (432,3), (404,5)]
assert all(b in V and x > 0 for b,x in pieces) and sum(x for b,x in pieces) == k
assert [sum(x for b,x in pieces if b >> i & 1) for i in range(9)] == p
assert saturated([b for b,x in pieces], 9) == (True, 1)
for a in (510,420):
    assert all(not d[b][a] for b,x in pieces[2:])
    print(a, s[a], d[75][a], d[113][a])
print("degree 24 support 8 index 1")

# In K4 the all-ones vector at degree two needs complements.
assert not any((63 ^ b) in {14,21,35,56} for b in (14,21,35,56))
# C10P violates a necessary projection property for the D6 step.
C = [0,4,7,9,10,15,18,19,21,25]
assert affdim(C, 5) == 5
normal = [1,1,-2,-1,-2]
def value(b):
    return sum(x for i,x in enumerate(normal) if b >> i & 1)
assert max(map(value,C)) == 0 and affdim([b for b in C if value(b)==0],5) == 4
print("C10P facet", normal)
