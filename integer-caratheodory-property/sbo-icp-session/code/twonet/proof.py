"""Two rank-three summands in an arbitrary matching graph. See twonet_REPORT.md."""

import os
from pathlib import Path
from itertools import combinations as comb, product, permutations
from functools import cache
import z3 as z
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "multi"))
from marked import crosscheck

P = [{0, 1, 2}, {0, 3, 6}, {1, 5, 6}, {2, 4, 6}, {3, 4, 5}]


JOBS = (
    "dd",
    "dt",
    "dp",
    "dx",
    "pt",
    "pp",
    "tt",
    "xp",
    "xt",
    "xxss",
    "xxst",
    "xxsl",
    "xxtt",
    "xxtl",
    "xxll",
)


def run(job):
    if job not in JOBS:
        raise ValueError(job)
    case = job[:2]
    s = z.SolverFor("QF_LRA")
    axioms = []

    def add(*rules):
        axioms.extend(rules)
        s.add(*rules)

    def side(t, l):
        if t == "d":
            d = z.RealVector(l, 2)
            add(*[v > 0 for v in d], z.Sum(d) <= 1, d[0] >= d[1])
            return list(product(range(3), repeat=2))[1:], list(d)
        idx = {"t": [1, 2, 0], "p": [1, 2, 3], "x": [1, 2, 3, 0]}[t]
        # One representative of each orbit of critical sets on P.
        d = {i: z.Real(f"{l}{i}") for i in idx}
        add(*[v > 0 for v in d.values()], z.Sum(list(d.values())) <= 1)
        add(d[1] >= d[2])
        if t != "t":
            add(d[2] >= d[3])
        return sorted(
            set(
                tuple(len(P[i] & set(b)) for i in idx) for b in comb(range(7), 3) if set(b) not in P
            )
        ), [d[i] for i in idx]

    A, a = side(case[0], "a")
    B, b = side(case[1], "b")
    D = a + b
    n = len(D)
    if case == "xx":
        for tag, d in zip(job[2:], (a, b)):
            if tag == "s":
                add(2 * d[0] >= 1)
            elif tag == "t":
                add(2 * d[3] >= 1)
            elif tag == "l":
                add(2 * d[0] <= 1, 2 * d[3] <= 1)
            else:
                raise ValueError(tag)
    V = {u + v: z.Bool("r" + "".join(map(str, u + v))) for u in A for v in B if min(u + v) == 0}
    I = range(len(a))
    J = range(len(a), n)

    def anyr(pred):
        terms = [y for r, y in V.items() if pred(r)]
        return z.Or(terms) if terms else z.BoolVal(False)

    profiles = list(V)
    bits = {
        (i, v): sum(1 << p for p, w in enumerate(profiles) if w[i] == v)
        for i in range(n)
        for v in range(3)
    }
    masks = {}
    full = (1 << len(V)) - 1

    @cache
    def box(low, high):
        m = full
        for j, c in low:
            if c >= 1:
                m &= ~bits[j, 0]
            if c == 2:
                m &= bits[j, 2]
        for j, c in high:
            if c <= 1:
                m &= ~bits[j, 2]
            if c == 0:
                m &= bits[j, 0]
        if not m:
            return z.BoolVal(False)
        if m in masks:
            return masks[m]
        y = z.Bool("box" + str(len(masks)))
        add(y == z.Or([V[w] for p, w in enumerate(profiles) if (m >> p) & 1]))
        # Impose monotonicity on the nearest masks in inclusion order.
        bigger = []
        smaller = []
        for old in masks:
            if old & m == m:
                bigger.append(old)
            if old & m == old:
                smaller.append(old)
        up = []
        for old in sorted(bigger, key=int.bit_count):
            if all(x & old != x for x in up):
                up.append(old)
                add(z.Implies(y, masks[old]))
        down = []
        for old in sorted(smaller, key=int.bit_count, reverse=True):
            if all(x & old != old for x in down):
                down.append(old)
                add(z.Implies(masks[old], y))
        masks[m] = y
        return y

    def entry(low, high):
        return box(tuple(sorted(low.items())), tuple(sorted(high.items())))

    # Every critical line attains two and every pair across sides attains sum at least three.
    for i in range(n):
        add(entry({i: 2}, {}), entry({}, {i: 0}))
    for i, j in product(I, J):
        add(z.Or(entry({i: 2, j: 1}, {}), entry({i: 1, j: 2}, {})))
    for L, R in ((I, J), (J, I)):
        for i, j in comb(L, 2):
            add(anyr(lambda r: r[i] * r[j] > 0))
        for i, j in permutations(L, 2):
            # A row missing j hits i at least once. If twice, invoke the path flip.
            add(z.Implies(entry({j: 2}, {i: 0}), entry({i: 1}, {i: 1})))
            # The same dichotomy applies keeping an opposite count positive
            # when all j-missing rows in the test also have that count positive.
            for h in R:
                add(
                    z.Implies(
                        z.Or(
                            z.And(entry({j: 2, h: 2}, {i: 0}), entry({h: 1}, {j: 0})),
                            z.And(entry({j: 2, h: 1}, {i: 0}), entry({h: 2}, {j: 0})),
                        ),
                        entry({i: 1, h: 1}, {i: 1}),
                    )
                )
            for req in [()] + [(h,) for h in R]:

                def face(r):
                    return all(r[h] == 2 for h in req)

                add(
                    z.Implies(
                        z.And(
                            anyr(lambda r: face(r) and r[i] == 0 and r[j] == 2),
                            anyr(lambda r: face(r) and r[j] == 0 and r[i] == 2),
                        ),
                        anyr(lambda r: face(r) and r[i] == 1 and r[j] >= 1),
                    )
                )
    if case == "xx":
        # A spoke and the transversal, with crossed double hits.
        from localpaths import paths

        for x, y, S in paths("x"):
            for i, j in permutations(range(4), 2):
                if 3 in (i, j) and x[i] == 0 and x[j] == 2 and y[i] == 2 and y[j] == 0:
                    if not any(w[i] == 1 and min(w) > 0 for w in S):
                        raise RuntimeError("local flip failed")
        for L, R in ((I, J), (J, I)):
            for i, j in permutations(L, 2):
                if L[-1] not in (i, j):
                    continue
                for h in R:
                    add(
                        z.Implies(
                            z.Or(
                                z.And(entry({j: 2, h: 2}, {i: 0}), entry({i: 2, h: 1}, {j: 0})),
                                z.And(entry({j: 2, h: 1}, {i: 0}), entry({i: 2, h: 2}, {j: 0})),
                            ),
                            entry({**{k: 1 for k in L}, h: 1}, {i: 1}),
                        )
                    )
                add(
                    z.Implies(
                        z.And(entry({j: 2}, {i: 0}), entry({i: 2}, {j: 0})),
                        entry({k: 1 for k in L}, {i: 1}),
                    )
                )
    # Zero positions are the only possible failures of domination.
    Z = {r: tuple(i for i in range(n) if r[i] == 0) for r in V}

    # For q missing i choose r hitting i once, with weight D[i].
    # A different line on i's side has demand at most 1-D[i].
    # Only the other side can impose any additional requirements.
    for L, R in ((I, J), (J, I)):
        for i in L:
            for j in [None] + list(R):
                # q misses j on R, or has no misses there.
                qbounds = {h: 1 for h in R if h != j}
                for c in [0] if j is None else [1, 2]:
                    rlower = {i: 1}
                    if j is not None:
                        rlower[j] = c
                    req = [] if j is None else [D[j] <= c * D[i]]
                    for l in [None] + [h for h in R if h != j]:
                        rmin = {**rlower, **{h: rlower.get(h, 1) for h in R if h != l}}
                        rflag = entry(rmin, {i: 1})
                        for b in [0] if l is None else [1, 2]:
                            lower = dict(qbounds)
                            if l is not None:
                                lower[l] = b
                            qflag = entry(lower, {i: 0})
                            price = [] if l is None else [D[l] <= b * (1 - D[i])]
                            add(z.Not(z.And([qflag, rflag] + req + price)))
                    add(
                        z.Not(
                            z.And(
                                [entry(qbounds, {i: 0}), entry(rlower, {i: 1})]
                                + req
                                + [D[h] <= 1 - D[i] for h in R if h != j]
                            )
                        )
                    )
    print(job, "start", len(V), flush=True)
    steps = 0
    while s.check() == z.sat:
        steps += 1
        if steps % 25 == 0:
            print(job, steps, flush=True)
        m = s.model()
        rows = [r for r, y in V.items() if z.is_true(m[y])]

        d = [m.eval(v, model_completion=True).as_fraction() for v in D]
        changed = False
        # A path flip preserves the indicated counts on the opposite side.
        for r, q in permutations(rows, 2):
            for i in Z[r]:
                for j in Z[q]:
                    if (i in I) != (j in I) or r[j] != 2 or q[i] != 2:
                        continue
                    R = J if i in I else I

                    limits = {
                        h: min(r[h], q[h])
                        for h in R
                        if max(r[h], q[h]) == 2 and min(r[h], q[h]) > 0
                    }
                    if not any(
                        w[i] == 1 and w[j] >= 1 and all(w[h] >= v for h, v in limits.items())
                        for w in rows
                    ):
                        first = {j: 2}
                        second = {i: 2}
                        for h in limits:
                            first[h] = r[h]
                            second[h] = q[h]
                        add(
                            z.Implies(
                                z.And(entry(first, {i: 0}), entry(second, {j: 0})),
                                entry({i: 1, j: 1, **limits}, {i: 1}),
                            )
                        )
                        changed = True
        if changed:
            continue
        # Three rows. A unit determinant determines two barycentric weights.
        for r, q, t in comb(rows, 3):
            if changed:
                break
            if any(r[i] == q[i] == t[i] == 0 for i in Z[r]):
                continue
            x = [i - j for i, j in zip(r, t)]
            y = [i - j for i, j in zip(q, t)]
            L = sorted(set(Z[r] + Z[q] + Z[t]))
            for i, j in comb(L, 2):
                det = x[i] * y[j] - x[j] * y[i]
                if abs(det) != 1:
                    continue

                def mix(d):
                    return ((d[i] - t[i]) * y[j] - (d[j] - t[j]) * y[i]) * det, (
                        (d[j] - t[j]) * x[i] - (d[i] - t[i]) * x[j]
                    ) * det

                u, v = mix(d)
                if (
                    u > 0
                    and v > 0
                    and u + v < 1
                    and all(t[h] + u * x[h] + v * y[h] >= d[h] for h in L)
                ):
                    # Keep only the lower bounds needed for this particular triangle.
                    support = [r, q, t]
                    weights = [u, v, 1 - u - v]
                    low = [{i: g[i], j: g[j]} for g in support]
                    high = [dict(g) for g in low]
                    for h in range(n):
                        if h in (i, j):
                            continue
                        need = [g[h] for g in support]
                        for step in (2, 1):
                            for p in range(3):
                                if (
                                    need[p] == step
                                    and sum(c * w for c, w in zip(need, weights)) - weights[p]
                                    >= d[h]
                                ):
                                    need[p] -= 1
                        for p, c in enumerate(need):
                            if c:
                                low[p][h] = c
                    u, v = mix(D)
                    coeff = [u, v, 1 - u - v]
                    add(
                        z.Not(
                            z.And(
                                [entry(g, b) for g, b in zip(low, high)]
                                + [u > 0, v > 0, u + v < 1]
                                + [
                                    z.Sum([coeff[p] * low[p].get(h, 0) for p in range(3)]) >= D[h]
                                    for h in range(n)
                                    if h not in (i, j) and not all(h in g for g in low)
                                ]
                            )
                        )
                    )
                    changed = True
                    break
        if changed:
            continue
        print(job, "bad", steps, [str(m.eval(v)) for v in D], rows, flush=True)
        raise RuntimeError(case)
    if s.check() != z.unsat:
        raise RuntimeError("inconclusive")
    print(job, "unsat", steps, flush=True)
    if os.environ.get("CHECK_CVC5"):
        crosscheck(axioms, job)


if __name__ == "__main__":
    for job in sys.argv[1:] or JOBS:
        run(job)
