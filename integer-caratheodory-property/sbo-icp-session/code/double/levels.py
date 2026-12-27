"""Finite check of the step comparisons in the 022, 220, 200 exclusion."""

from itertools import product
import sys
from pathlib import Path
import z3 as z

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "multi"))
from marked import crosscheck


def jump(top, length=1):
    return {i: 1 for i in range(top - length + 1, top + 1)}


def total(*terms):
    out = {}
    for c, group in terms:
        for i in group:
            out[i] = out.get(i, 0) + c
    return {i: v for i, v in out.items() if v}


def check():
    # A critical crossing copy on the first group, in the change 022 -> 220.
    # The second orientation exchanges the two endpoints.
    for q, t in product((1, 2), range(-2, 5)):
        # p gains one, so the count on K-p loses one.
        if not total((2, jump(0)), (-2, jump(t)), (1, jump(q, q)), (-1, jump(q - 1, q))):
            raise RuntimeError("crossing parity")
    # At the middle group, a single long-line term would have to
    # drop by two along with H. Both counts lose their intersection.
    if not total((-2, jump(0)), (1, jump(0)), (1, jump(1))):
        raise RuntimeError("middle line")
    # Normalize the upper f level to 0. Only equality with 0 or -1
    # matters for the two remaining count levels, so 1 suffices for others.
    k, slack = z.Reals("k slack")
    cases = []
    for middle, pair in product((-1, 0, 1), repeat=2):
        level = 0 if middle != 0 else -1
        # The two cost units both change at the middle level.
        # At the remaining level the pair contributes either 0 or 2
        # to the reference deficit. The corresponding scaled slack
        # would have to equal 1-k or 1+k with k >= 3.
        hit = int(pair == level)
        cases.append(hit * slack == 1 + k * (2 * hit - 1))
    rules = [k >= 3, slack > 0, slack < 4, z.Or(cases)]
    solver = z.SolverFor("QF_LRA")
    solver.add(*rules)
    if solver.check() != z.unsat:
        raise RuntimeError("level costs")
    crosscheck(rules, "levels")
    print("All step comparisons passed")


if __name__ == "__main__":
    check()
