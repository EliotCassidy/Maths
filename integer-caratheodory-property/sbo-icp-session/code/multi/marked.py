"""Two rank-three SBO summands, with arbitrary lines and parallel classes.

Use QF_LRA and finite separation of valid clauses. Only UNSAT proves a case.
See multi_REPORT.md for the abstraction, including why rejected profiles are sound.
"""

from functools import cache
from itertools import combinations, permutations, product
import sys
import os
import z3 as z
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "oct"))
from local import LINES

C = range(6)
CASES = [
    kind + side + bit
    for kind in ("ss", "ds", "dd", "pd", "ps", "pp")
    for side in ("l" if kind[0] == kind[1] else "lr")
    for bit in "io"
]


def distinct(flags):
    return [z.Or(z.Not(a), z.Not(b)) for a, b in combinations(flags, 2)]


def crosscheck(axioms, case):
    # Export the actual input clauses, without any learned solver facts.
    import cvc5

    raw = z.Solver()
    raw.add(*axioms)
    solver = cvc5.Solver(cvc5.TermManager())
    solver.setLogic("QF_LRA")
    solver.setOption("incremental", "false")
    parser = cvc5.InputParser(solver)
    parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, raw.sexpr(), "oct")
    while True:
        cmd = parser.nextCommand()
        if cmd.isNull():
            break
        if cmd.getCommandName() not in ("declare-fun", "assert", "declare-const"):
            raise RuntimeError(str(cmd))
        result = cmd.invoke(solver, parser.getSymbolManager())
        if result.strip():
            raise RuntimeError(result)
    verdict = solver.checkSat()
    if not verdict.isUnsat():
        raise RuntimeError(str(verdict))
    print(case, "cvc5", verdict, flush=True)


def solve(case):
    if case not in CASES:
        raise ValueError(case)
    omit = case[3] == "o"
    left = case[2] == "l"  # the prescribed bit is on the left
    k = z.Real("k")
    s = z.SolverFor("QF_LRA")
    axioms = []

    def add(*rules):
        axioms.extend(rules)
        s.add(*rules)

    add(k >= 3)
    columns = [[] for _ in C]

    def seven(name, force, index):
        # The seven-point simplification, with arbitrary class-block incidences.
        W = [z.RealVector(name + str(i), 6) for i in range(7)]
        w = list(map(z.Sum, W))
        F = [z.Bool(name + "light" + str(i)) for i in range(7)] if force else [z.BoolVal(False)] * 7
        if force:
            add(z.Or(F), *distinct(F))
        for i in range(7):
            add(w[i] >= 1, w[i] <= k - 1)
            for j in C:
                add(z.Or(W[i][j] == 0, W[i][j] >= 1))
                columns[j].append(W[i][j])
            if force:
                add(z.Implies(F[i], w[i] == k - 1 if omit else W[i][0] == 1))
        add(z.Sum(w) == 3 * k)
        if index == 0:
            order = [z.Sum([z.If(W[i][j] > 0, 2**i, 0) for i in range(7)]) for j in C]
            for j in range(int(not omit), 5):
                add(order[j] >= order[j + 1])
        d = [2 - 2 * k + z.Sum([w[i] for i in line]) for line in LINES]
        for v in d:
            add(v < 2)
        for a, b in combinations(d, 2):
            add(z.Implies(z.And(a > 0, b > 0), a + b <= 1))
        # Up to the core's relabellings the active triples form a star,
        # a triangle, or a star plus one transversal.
        add(d[1] > 0, d[2] > 0, z.Or(d[0] > 0, d[3] > 0), d[4] <= 0)
        if force and omit:
            add(F[6], d[0] <= 0)
        # Interchange spokes 1 and 2, and order all three for a star.
        add(d[1] >= d[2], z.Implies(d[3] > 0, d[2] >= d[3]))
        for i, j in combinations(range(5), 2):
            on = z.And(d[i] > 0, d[j] > 0)
            for x in set(LINES[i]) & set(LINES[j]):
                add(z.Implies(on, w[x] > k - 2))
            for x in set(range(7)) - set(LINES[i]) - set(LINES[j]):
                add(z.Implies(on, w[x] < 2))
                for rule in distinct([y > 0 for y in W[x]]):
                    add(z.Implies(on, rule))
        add(z.Implies(d[3] > 0, k < 4))
        table = {}
        for T in combinations(range(7), 3):
            if T in LINES:
                continue
            row = tuple(len(set(T) & set(h)) for h in LINES)
            for J in combinations(C, 3):
                if not omit and force != (0 in J):
                    continue
                possible = []
                for seq in permutations(T):
                    possible.append(
                        z.And(
                            [W[i][j] > 0 for i, j in zip(seq, J)]
                            + (
                                [z.Not(F[i]) for i in seq]
                                if omit and force
                                else [F[seq[0]]]
                                if force
                                else []
                            )
                        )
                    )
                table.setdefault((J, row), []).extend(possible)
        return {key: z.Or(v) for key, v in table.items()}, d

    witnesses = []

    # Columns retain total mass only, never an implicit cardinality bound.
    def grouped(name, kind, force, first):
        single = kind == "s"
        n = 2 if single else 5
        W = [z.RealVector(name + str(i), 6) for i in range(n)]
        groups = range(n)
        F = [z.Bool(name + "light" + str(i)) for i in groups] if force else [z.BoolVal(False)] * n
        G = z.RealVector(name + "fixed", 6) if force else [z.RealVal(0)] * 6
        if force:
            add(z.Or(F), *distinct(F))
            for j in C:
                add(z.Or(G[j] == 0, G[j] >= 1))
                columns[j].append(G[j])
            if omit:
                add(z.Sum(G) == k - 1)
            else:
                add(z.Sum(G) <= k - 1, G[0] == 1)
        for i in groups:
            for j in C:
                y = W[i][j]
                columns[j].append(y)
                add(z.Or(y == 0, y >= 1))
            if i < 3 and not single:
                add(z.Implies(F[i], z.Sum(W[i]) == 0))
        w = [z.Sum(W[i]) + z.If(F[i], z.Sum(G), 0) for i in groups]
        add(z.Sum(w) == 3 * k)
        if first:
            code = [
                z.Sum(
                    [z.If(W[i][j] > 0, 2 ** (n - i), 0) for i in groups]
                    + [z.If(G[j] > 0, 2 ** (n + 1), 0)]
                )
                for j in C
            ]
            for j in range(int(not omit), 5):
                add(code[j] >= code[j + 1])
        if single:
            d = [2 - 2 * k + w[0]]
            add(d[0] > 0, d[0] < 2)
        else:
            for i in range(3):
                add(w[i] >= 1, w[i] <= k - 1)
            add(w[1] + w[2] < 3, w[0] > k - 2)
            if force and omit:
                add(F[0])

            add(w[1] <= w[2], w[3] <= w[4])
            d = [2 - 2 * k + w[0] + w[i] for i in (3, 4)]
            add(d[0] > 0, d[1] > 0, z.Sum(d) <= 1)
        # True when two selectable cells both offer only the same port.
        conflict = {}
        for i in groups:
            if not single and i < 3:
                continue
            for j, l in combinations(range(int(not omit), 6), 2):
                v = z.Bool(f"{name}col{i}{j}{l}")
                conflict[i, j, l] = v
                add(z.Implies(v, z.And(W[i][j] > 0, W[i][l] > 0, W[i][j] + W[i][l] <= k - 1)))
        for i in groups:
            if not single and i < 3:
                continue
            for j in range(int(not omit), 6):
                near = [(h, v) for (a, l, h), v in conflict.items() if a == i and l == j] + [
                    (l, v) for (a, l, h), v in conflict.items() if a == i and h == j
                ]
                for (g, v), (h, u) in combinations(sorted(near), 2):
                    add(z.Implies(z.And(v, u), conflict[i, g, h]))
                add(
                    W[i][j] + z.Sum([z.If(v, W[i][h], 0) for h, v in near])
                    <= z.If(z.Or([v for h, v in near]), k - 1, k)
                )
        table = {}
        blocked = {}
        if not single:
            # At most one transversal through x, another through y, and
            # one long line through x,y meeting the two arms in at most one point.
            marks = {}
            center = z.Bool(name + "center")
            for t in (0, 1, 2):
                for i in (3, 4):
                    for j in C:
                        v = z.Bool(f"{name}mark{t}{i}{j}")
                        marks[t, i, j] = v
                        add(z.Implies(v, W[i][j] <= k - 1 if j or omit else F[i]))
                    for j, l in combinations(C, 2):
                        v, u = marks[t, i, j], marks[t, i, l]
                        eq = conflict.get((i, j, l), z.BoolVal(False))
                        add(z.Implies(z.And(v, u), eq), z.Implies(eq, v == u))
            add(*distinct([center] + [z.Or([marks[0, i, j] for j in C]) for i in (3, 4)]))
            for i in (3, 4):
                for j in C:
                    add(z.Implies(marks[0, i, j], z.Not(z.Or(marks[1, i, j], marks[2, i, j]))))
            # Distinct cross lines cannot have the same pair of endpoints.
            for j, l in product(C, repeat=2):
                add(z.Not(z.And(marks[1, 3, j], marks[2, 3, j], marks[1, 4, l], marks[2, 4, l])))
            for t in (0, 1, 2):
                mass = z.Sum(
                    [
                        z.If(marks[t, i, j], W[i][j] if j or omit else z.Sum(G), 0)
                        for i in (3, 4)
                        for j in C
                    ]
                )
                extra = w[t] if t else w[1] + w[2] + z.If(center, w[0], 0)
                add(mass + extra <= 2 * k - 2)
        for J in combinations(C, 3):
            if not omit and force != (0 in J):
                continue
            for typ in product(groups, repeat=3):
                if single:
                    row = (typ.count(0),)
                else:
                    row = tuple(typ.count(0) + typ.count(i) for i in (3, 4))
                    if any(typ.count(i) > 1 for i in range(3)):
                        continue
                if max(row) > 2:
                    continue
                choices = [F[i] if j == 0 and not omit else W[i][j] > 0 for i, j in zip(typ, J)]
                for (i, j), (h, l) in combinations(zip(typ, J), 2):
                    if h == i and (i, j, l) in conflict:
                        choices.append(z.Not(conflict[i, j, l]))
                exists = z.And(choices)
                if not single and max(row) < 2:
                    # Three distinct types. Decide collinearity on the three extra lines.
                    if 0 in typ:
                        collinear = center
                    else:
                        t = 0 if 1 in typ and 2 in typ else 1 if 1 in typ else 2
                        collinear = z.And([marks[t, i, j] for i, j in zip(typ, J) if i >= 3])
                    exists = z.And(exists, z.Not(collinear))
                elif single and max(row) < 2:
                    bad = z.Bool(f"{name}bad{typ}{J}")
                    key = frozenset(zip(typ, J))
                    blocked[key] = bad
                    total = z.Sum([W[i][j] if j != 0 or omit else z.Sum(G) for i, j in key])
                    add(z.Implies(bad, z.And(exists, total <= 2 * k - 2)))
                    for i, j in key:
                        if j == 0 and not omit:
                            continue
                        if i == 0:
                            add(z.Implies(bad, W[i][j] <= k - 1))
                    exists = z.And(exists, z.Not(bad))
                table.setdefault((J, row), []).append(exists)
        if single:
            witnesses.append((W, blocked, conflict, G))
        return {key: z.Or(v) for key, v in table.items()}, d

    def side(index):
        name = "ab"[index]
        kind = case[index]
        force = (index == 0) == left
        if kind == "p":
            return seven(name, force, index)
        return grouped(name, kind, force, index == 0)

    A, da = side(0)
    B, db = side(1)
    for col in columns:
        add(z.Sum(col) == k)
    demands = da + db
    profiles = {a + b for _, a in A for _, b in B}

    @cache
    def available(row):
        h, g = row[: len(da)], row[len(da) :]
        bit = z.Bool("av" + str(row))
        add(
            bit
            == z.Or(
                [
                    z.And(a, B[tuple(j for j in C if j not in J), g])
                    for (J, h1), a in A.items()
                    if h1 == h
                ]
            )
        )
        return bit

    if case[:2] == "ss":
        # The only possible obstruction on the 3 by 3 count grid.
        add(available((0, 2)), available((2, 0)))
        for r in sorted(profiles):
            if min(r) > 0:
                add(z.Not(available(r)))
    if case[:2] != "ss":
        # Any pair of locally sufficient triples on complementary slots solves the problem.
        def good(table, dem, J):
            return z.Or(
                [
                    z.And([term] + [v <= x for v, x in zip(dem, h) if x < 2])
                    for (K, h), term in table.items()
                    if K == J
                ]
            )

        for J in sorted(set(j for j, r in A)):
            add(z.Or(z.Not(good(A, da, J)), z.Not(good(B, db, tuple(c for c in C if c not in J)))))
    steps = 0
    while True:
        result = s.check()
        if result == z.unsat:
            print(case, "Z3", result, steps, "refinements", flush=True)
            if os.environ.get("OCT_CVC5"):
                crosscheck(axioms, case)
            return
        if result != z.sat:
            raise RuntimeError(result)
        steps += 1
        if steps % 500 == 0:
            print(case, steps, flush=True)
        model = s.model()

        def true(formula):
            return z.is_true(model.eval(formula, model_completion=True))

        def present(table):
            out = {}
            for (J, h), flag in table.items():
                if true(flag):
                    out.setdefault(J, []).append(h)
            return out

        changed = False
        # Merge blocked S triples that must lie on the same line.
        for W, blocked, conflict, G in witnesses:

            def same(a, b):
                i, j = a
                h, l = b
                if i != h:
                    return z.BoolVal(False)
                if j == l:
                    return z.BoolVal(True)
                return conflict.get((i, min(j, l), max(j, l)), z.BoolVal(False))

            selected = [key for key, flag in blocked.items() if true(flag)]
            pools = [(set(a), [blocked[a]]) for a in selected]

            def identical(g, h):
                return g == h or true(same(g, h))

            while True:
                joined = False
                for pos, q in combinations(range(len(pools)), 2):
                    a, pa = pools[pos]
                    b, pb = pools[q]
                    shared = [(g, h) for g in a for h in b if identical(g, h)]
                    common = [same(g, h) for g, h in shared]
                    if any(not identical(g, h) for (g, _), (h, _) in combinations(shared, 2)):
                        common += [
                            z.Not(same(g, h))
                            for (g, _), (h, _) in combinations(shared, 2)
                            if not identical(g, h)
                        ]
                    else:
                        continue
                    pools[pos] = (a | b, pa + pb + common)
                    pools.pop(q)
                    joined = True
                    break
                if not joined:
                    break
            for line, proof in pools:
                union = set(line)
                for i, j in line:
                    for l in C:
                        if (
                            l != j
                            and (i, l) not in union
                            and (i, min(l, j), max(l, j)) in conflict
                            and identical((i, j), (i, l))
                        ):
                            union.add((i, l))
                            proof.append(same((i, j), (i, l)))
                total = z.Sum([W[i][j] if j or omit else z.Sum(G) for i, j in union]) <= 2 * k - 2
                limits = [total]
                for g, h in combinations(sorted(union), 2):
                    i = g[0]
                    if i == h[0] and i == 0:
                        limits.append(same(g, h))
                for key, flag in blocked.items():
                    if key <= union and not true(flag):
                        limits.append(z.Or([flag] + [same(g, h) for g, h in combinations(key, 2)]))
                limit = z.And(limits)
                if not true(limit):
                    add(z.Implies(z.And(proof), limit))
                    changed = True
        if changed:
            continue
        a, b = present(A), present(B)
        rows = {
            h + g for J in a for h in a[J] for g in b.get(tuple(j for j in C if j not in J), [])
        }
        active = [i for i, d in enumerate(demands) if true(d > 0)]
        changed = False
        for i in active:
            bound = max((r[i] for r in rows), default=0)
            if true(demands[i] > bound):
                # Fractional feasibility implies this necessary condition.
                add(
                    z.Implies(
                        demands[i] > bound,
                        z.Or([available(r) for r in sorted(profiles) if r[i] > bound]),
                    )
                )
                changed = True
                break
        if changed:
            continue
        for r in rows:
            if all(true(demands[i] <= r[i]) for i in active):
                add(z.Implies(available(r), z.Or([v > x for x, v in zip(r, demands)])))
                changed = True
        if changed:
            continue
        for r, q in permutations(rows, 2):
            for i in active:
                if r[i] - q[i] != 1:
                    continue
                lam = demands[i] - q[i]
                feasible = z.And(
                    [lam > 0, lam < 1] + [y + (x - y) * lam >= v for x, y, v in zip(r, q, demands)]
                )
                if true(feasible):
                    add(z.Not(z.And(available(r), available(q), feasible)))
                    changed = True
        if not changed:
            for i, j in combinations(active, 2):
                for x, y in [(1, 1), (2, 1), (1, 2)]:
                    bound = max(x * r[i] + y * r[j] for r in rows)
                    cond = x * demands[i] + y * demands[j] > bound
                    if true(cond):
                        add(
                            z.Implies(
                                cond,
                                z.Or(
                                    [
                                        available(r)
                                        for r in sorted(profiles)
                                        if x * r[i] + y * r[j] > bound
                                    ]
                                ),
                            )
                        )
                        changed = True
            if changed:
                continue
            print(
                "BAD", case, rows, model.eval(k), [str(model.eval(v)) for v in demands], flush=True
            )
            print(
                [
                    (str(key), str(model[key]))
                    for key in model
                    if not str(key).startswith("av") and str(model[key]) not in ("0", "False")
                ],
                flush=True,
            )
            raise RuntimeError(case)


if __name__ == "__main__":
    for job in sys.argv[1:] or CASES:
        solve(job)
