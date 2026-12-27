"""Small exact checks for the three-line proof, including both slack contradictions."""

import sys
from pathlib import Path
from itertools import combinations as choose, permutations
import z3 as z

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "multi"))
from marked import crosscheck
from local import LINES

if not __debug__:
    raise RuntimeError("Enable assertions")


def unsat(label, rules):
    s = z.SolverFor("QF_LRA")
    s.add(*rules)
    assert s.check() == z.unsat
    crosscheck(rules, label)


# One gap forces k >= 13/3 even before using the arm-sum estimates.
k = z.Real("k")
unsat("first", [k <= 4, 3 * k >= 1 + 2 + 2 * (1 + 2 * 2)])
# When all three are gaps, check the inequalities prior to summing.
Z, T, I, J, P, Q = [list(z.RealVector(c, 3)) for c in "ztijpq"]
rules = [k < 5, k >= 3]
for b in range(3):
    a, c = (b + 1) % 3, (b + 2) % 3
    rules.extend(
        [
            Z[b] >= 1,
            T[b] >= 2,
            I[b] + J[b] + Z[b] + T[b] == 3 * k,
            P[b] >= 2,
            Q[b] >= 2,
            P[b] + Q[b] >= k + 2 - Z[b],
            I[b] >= 5,
            J[b] >= 5,
            I[b] + J[b] >= 2 + P[a] + Q[a] + P[c] + Q[c],
        ]
    )
unsat("three", rules)


# Check the triangle and two parallel classes in the smallest nonremovable core.
# For each ordered line triangle use all choices of nonempty subsets of the
# off-intersection points on its arms as the alternative representatives.
def subsets(S):
    for i in range(1, len(S) + 1):
        for v in choose(S, i):
            yield set(v)


lines = list(map(set, LINES))
n = 0
for H, L, R in permutations(lines, 3):
    if not H & L or not H & R or not L & R or H & L & R:
        continue
    (a,) = H & L
    (b,) = H & R
    (p,) = L & R
    for A in subsets(R - {p, b}):
        for B in subsets(L - {p, a}):
            I = A | {a}
            J = B | {b}
            assert len(set(range(7)) - I - J - {p}) >= 2
            assert len(set(range(7)) - L - R) >= 2
            candidates = [{p, i, j} for i in I for j in J]
            joint = [s for s in candidates if s not in lines]
            assert {len(H & s) for s in joint} == {0, 2}
            for i in A:
                for j in B:
                    # An ordering for the two different bases cannot
                    # permit either of the two forbidden mixed triples.
                    bij = [
                        (x, y)
                        for x, y in permutations((a, b))
                        if {p, x, j} not in lines and {p, y, i} not in lines
                    ]
                    assert bij == [(b, a)]
                    assert {p, a, i} not in lines and {p, b, j} not in lines
                    assert {p, a, j} == L and {p, b, i} == R
            n += 1
print(n, "ordered triangles checked")
