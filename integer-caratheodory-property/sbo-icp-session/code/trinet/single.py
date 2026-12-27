"""Exact three-line test. See trinet_REPORT.md for the weighted inequality."""

from itertools import combinations as comb, product, permutations
import z3 as z
from math import gcd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "multi"))
from marked import crosscheck


def dot(x, y):
    return sum(u * v for u, v in zip(x, y))


def triangles(rows, n):
    for r, q, t in comb(rows, 3):
        x = [i - j for i, j in zip(r, t)]
        y = [i - j for i, j in zip(q, t)]
        for i, j in comb(range(n), 2):
            det = x[i] * y[j] - x[j] * y[i]
            if abs(det) == 1:
                yield (r, q, t, i, j, x, y, det)


def run():
    s = z.SolverFor("QF_LRA")
    axioms = []

    def add(*rules):
        axioms.extend(rules)
        s.add(*rules)

    D = list(z.RealVector("d", 3))
    add(2 > D[0], D[0] >= D[1], D[1] >= D[2], D[2] > 0)
    V = {r: z.Bool("r" + "".join(map(str, r))) for r in product(range(3), repeat=3)}

    def anyr(pred):
        terms = [y for r, y in V.items() if pred(r)]
        return z.Or(terms) if terms else z.BoolVal(False)

    add(z.Or(list(V.values())))
    n = 3
    # Test the negation of the claimed necessary conditions.
    add(
        z.Or(
            z.And(
                *[
                    z.Or(anyr(lambda r: r[i] == 1), z.Not(anyr(lambda r: r[i] == 0)))
                    for i in range(3)
                ]
            ),
            *[z.Not(V[r]) for r in set(permutations((0, 2, 2)))],
            anyr(lambda r: sum(r) > 4),
            sum(D) > 2,
        )
    )
    for r, y in V.items():
        add(z.Implies(y, z.Or([d > v for d, v in zip(D, r)])))
    steps = 0
    while s.check() == z.sat:
        steps += 1
        m = s.model()

        def ok(t):
            return z.is_true(m.eval(t, model_completion=True))

        rows = [r for r, y in V.items() if ok(y)]
        d = [m.eval(v).as_fraction() for v in D]
        changed = False
        # A two-row removal tight in one count with unit change.
        for r, q in permutations(rows, 2):
            for i in range(n):
                if r[i] - q[i] != 1:
                    continue
                u = D[i] - q[i]
                test = z.And(
                    [u > 0, u < 1]
                    + [x + (y - x) * u >= g for x, y, g in zip(q, r, D) if x != 2 or y != 2]
                )
                if ok(test):
                    add(z.Not(z.And(V[r], V[q], test)))
                    changed = True
        if changed:
            continue
        # A three-row removal tight in two counts with unit determinant.
        for r, q, t, i, j, x, y, det in triangles(rows, n):

            def mix(d):
                return ((d[i] - t[i]) * y[j] - (d[j] - t[j]) * y[i]) * det, (
                    (d[j] - t[j]) * x[i] - (d[i] - t[i]) * x[j]
                ) * det

            u, v = mix(d)
            if (
                u > 0
                and v > 0
                and u + v < 1
                and all(e + u * l + v * h >= g for e, l, h, g in zip(t, x, y, d))
            ):
                u, v = mix(D)
                add(
                    z.Not(
                        z.And(
                            [V[r], V[q], V[t], u > 0, v > 0, u + v < 1]
                            + [e + u * l + v * h >= g for e, l, h, g in zip(t, x, y, D)]
                        )
                    )
                )
                changed = True
        if changed:
            continue
        # Separate valid inequalities at exposed count rows.
        for c in sorted(product(range(5), repeat=3), key=sum):
            if gcd(*c) != 1:
                continue
            hi = max(dot(c, r) for r in rows)
            delta = 2 * sum(c) - hi
            obj = dot(c, d)
            if obj > hi:
                add(z.Or(anyr(lambda r: dot(c, r) > hi), dot(c, D) <= hi))
                changed = True
                break
            if not delta:
                continue
            opt = [r for r in rows if dot(c, r) == hi]
            cost = max(sum(x for x, y in zip(c, r) if y == 0) for r in opt)
            if hi - obj < 2 * cost:
                for r in opt:
                    bound = 2 * sum(x for x, y in zip(c, r) if y == 0)
                    if hi - obj < bound:
                        add(
                            z.Or(
                                anyr(lambda r: dot(c, r) > hi), dot(c, D) <= hi - bound, z.Not(V[r])
                            )
                        )
                changed = True
                break
        if changed:
            continue
        print("bad", steps, list(map(str, d)), rows, flush=True)
        raise RuntimeError("unexcluded table")
    if s.check() != z.unsat:
        raise RuntimeError("inconclusive")
    print("sss", "unsat", steps, flush=True)
    crosscheck(axioms, "sss")


run()
