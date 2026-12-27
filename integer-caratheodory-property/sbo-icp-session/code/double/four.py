"""Three active summands and four critical lines. See double_REPORT.md."""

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

    D = list(z.RealVector("d", 4))
    add(D[0] >= D[1], D[1] > 0, D[0] + D[1] <= 1, 2 > D[2], D[2] >= D[3], D[3] > 0)
    V = {
        r: z.Bool("r" + "".join(map(str, r)))
        for r in product(range(3), repeat=4)
        if r[0] + r[1] > 0
    }

    def anyr(pred):
        terms = [y for r, y in V.items() if pred(r)]
        return z.Or(terms) if terms else z.BoolVal(False)

    add(z.Or(list(V.values())))
    n = 4
    # Crossed double hits can be mixed by a path flip.
    for r, q in permutations(V, 2):
        for i, j in [(0, 1), (1, 0)]:
            if r[i] == 0 and r[j] == 2 and q[i] == 2 and q[j] == 0:

                def valid(w):
                    return (
                        w[i] == 1
                        and w[j] > 0
                        and all(
                            min(r[h], q[h]) <= w[h] <= 2 for h in (2, 3) if max(r[h], q[h]) == 2
                        )
                        and all(w[h] == 0 for h in (2, 3) if max(r[h], q[h]) == 0)
                    )

                add(z.Implies(z.And(V[r], V[q]), anyr(valid)))
    # If a missed line never attains two, a cheaper slack is needed.
    for i in range(4):
        for r, y in V.items():
            if r[i] == 0:
                add(
                    z.Or(
                        z.Not(y),
                        anyr(lambda q: q[i] == 2),
                        *[D[j] >= 1 + D[i] for j in (2, 3) if r[j] == 1],
                    )
                )
    add(D[2] + D[3] >= 2)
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
        for c in sorted(product(range(4), repeat=n), key=sum):
            if gcd(*c) != 1:
                continue
            hi = max(dot(c, r) for r in rows)
            obj = dot(c, d)
            if obj > hi:
                add(z.Or(anyr(lambda r: dot(c, r) > hi), dot(c, D) <= hi))
                changed = True
                break
            opt = [r for r in rows if dot(c, r) == hi]
            # Bound variation across eligible rows when only bits can occur.
            lo = min(dot(c, r) for r in rows)
            if hi > lo and hi - obj < hi - lo:
                tight = [i for i in range(4) if all(r[i] == 2 for r in opt)]
                if hi - obj < 2:
                    if all(hi - obj < 2 - d[i] for i in tight):
                        add(
                            z.Or(
                                anyr(lambda r: dot(c, r) > hi),
                                z.Not(anyr(lambda r: dot(c, r) <= lo)),
                                dot(c, D) <= lo,
                                hi - dot(c, D) >= 2,
                                *[
                                    z.Not(anyr(lambda r: dot(c, r) == hi and r[i] < 2))
                                    for i in range(n)
                                    if i not in tight
                                ],
                                *[hi - dot(c, D) >= 2 - D[i] for i in tight],
                            )
                        )
                        changed = True
                        break
            # Only one distinguished flat per summand for the level comparison.
            if c[0] and c[1]:
                continue
            cost = max(sum(x for x, y in zip(c, r) if y == 0) for r in opt)
            if not cost:
                continue
            other = 1 if c[0] else 0
            split = (c[0] + c[1]) and all(r[other] == 2 for r in opt)
            if split and hi - obj < min(2 * cost, 2 + (cost - 1) * (2 - d[other])):
                h = 1 - other

                # Test the top level of the other line's negative copies.
                def can(P):
                    scores = [sum(r[i] for i in P) for r in opt]
                    return max(a + int(r[h] == 2) for a, r in zip(scores, opt)) <= min(
                        a + int(r[h] > 0) for a, r in zip(scores, opt)
                    )

                if not any(can(P) for P in [(), (2,), (3,), (2, 3)] if all(c[i] for i in P)):
                    add(
                        z.Or(
                            anyr(lambda r: dot(c, r) > hi),
                            *[z.Not(V[r]) for r in opt],
                            dot(c, D) <= hi - 2 * cost,
                            dot(c, D) <= hi - 2 - (cost - 1) * (2 - D[other]),
                        )
                    )
                    changed = True
                    break
            bound = cost * (2 - d[other] if split else 2)
            if hi - obj < bound:
                special = (
                    [z.Not(anyr(lambda r: dot(c, r) == hi and r[other] < 2))]
                    if c[0] + c[1] and not split
                    else []
                )
                add(
                    z.Or(
                        anyr(lambda r: dot(c, r) > hi),
                        z.Not(
                            anyr(
                                lambda r: (
                                    dot(c, r) == hi
                                    and sum(x for x, y in zip(c, r) if not y) >= cost
                                )
                            )
                        ),
                        dot(c, D) <= hi - cost * (2 - D[other] if split else 2),
                        *special,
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
    print("dss", "unsat", steps, flush=True)
    crosscheck(axioms, "dss")


run()
