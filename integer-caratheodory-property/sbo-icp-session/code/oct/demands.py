"""Refute an unpeelable point with multiple critical triples in one summand.

Use QF_LRA and finite separation of valid clauses. Only UNSAT proves a case.
See oct_REPORT.md for the abstraction, including why rejected profiles are sound.
"""
from functools import cache
from itertools import combinations, permutations
import sys
import os
import z3 as z
from local import LINES

C = range(6)
CASES = ('left', 'right', '00', '02', '20', '22')


def distinct(flags):
    return [z.Or(z.Not(a), z.Not(b)) for a,b in combinations(flags, 2)]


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
    print(case, 'cvc5', verdict, flush=True)


def solve(case):
    if case not in CASES:
        raise ValueError(case)
    two = len(case) == 2
    left = case != 'right'  # the lightest element f is on the left
    k = z.Real('k')
    s = z.SolverFor('QF_LRA')
    axioms = []
    def add(*rules):
        axioms.extend(rules)
        s.add(*rules)
    add(k >= 3)
    columns = [[] for _ in C]

    def assign(name, n, force):
        w = z.RealVector(name+'w', n)
        x = [[z.Bool(f'{name}{i}{j}') for j in C] for i in range(n)]
        for i, row in enumerate(x):
            add(w[i] >= 1, w[i] <= k-1, z.Or(row), *distinct(row))
            for j in C:
                columns[j].append(z.If(row[j], w[i], 0))
        flags = []
        if force:
            flags = [z.Bool(f'{name}f{i}') for i in range(n)]
            add(*distinct(flags))
            if n == 7:
                add(z.Or(flags))
            for i, flag in enumerate(flags):
                add(z.Implies(flag, z.And(w[i] == 1, x[i][0])))
        return x, w, flags

    def seven(name, force, index):
        x,w,flags = assign(name, 7, force)
        add(z.Sum(w) == 3*k)
        if index == 0:
            # Number nonzero blocks by first occurrence, unused blocks last.
            for i in range(7):
                for j in range(2, 6):
                    add(z.Implies(x[i][j], z.Or([x[h][j-1] for h in range(i)]) if i else False))
        d = [2-2*k+z.Sum([w[i] for i in line]) for line in LINES]
        for v in d:
            add(v < 2)
        for a,b in combinations(d, 2):
            add(z.Implies(z.And(a>0,b>0), a+b<=1))
        if two:
            # Representatives for a spoke with another spoke or a transversal.
            add(d[1]>0, d[int(case[index])]>0)
        else:
            add(z.Or([z.And(a>0,b>0) for a,b in combinations(d, 2)]))
        table = {}
        for T in combinations(range(7), 3):
            if T in LINES:
                continue
            row = tuple(len(set(T)&set(h)) for h in LINES)
            uses = [z.Or([x[i][j] for i in T]) for j in C]
            include = [z.Or([flags[i] for i in T])] if force else []
            for J in combinations(C, 3):
                if force != (0 in J):
                    continue
                good = z.And([uses[j] for j in J] + include)
                # Several bases can have the same counts. Retain the union.
                table[J,row] = z.Or(table.get((J,row), False), good)
        return table, d

    def single():
        # Arbitrary size. Name the three elements on the critical line.
        x,w,flags = assign('b', 3, not left)
        for i in range(2):
            for j in C:
                add(z.Implies(x[i][j], z.Or(x[i+1][j:])))
        u = z.RealVector('u', 6)  # mass off the line in each block
        for j in C:
            add(z.Or(u[j]==0, u[j]>=1))
            columns[j].append(u[j])
        add(z.Sum(u)+z.Sum(w)==3*k)
        # At least four off-line elements. Overcounting is safe.
        add(z.Sum([z.If(y>=3,4,z.If(y>=2,2,z.If(y>0,1,0))) for y in u])>=4)
        d = 2-2*k+z.Sum(w)
        add(d>0, d<2)
        mark = [z.Or([x[i][j] for i in range(3)]) for j in C]
        off = [y>0 for y in u]
        if not left:
            mark[0] = z.Or(flags)
            off[0] = z.Not(mark[0])
            add(z.Implies(off[0], z.Or(u[0]==1,u[0]>=2)))
        table, blocked = {}, {}
        for J in combinations(C, 3):
            if left == (0 in J):
                continue
            for r in range(3):
                options = []
                for H in combinations(J, r):
                    K = tuple(j for j in J if j not in H)
                    exists = z.And([mark[j] for j in H]+[off[j] for j in K])
                    if r < 2:
                        bad = z.Bool(f'bad{H}{K}')
                        add(z.Implies(bad, exists))
                        # Blocked groups must be singletons (slot 0 may be fixed).
                        for j in H:
                            if left or j != 0:
                                for rule in distinct([x[i][j] for i in range(3)]):
                                    add(z.Implies(bad, rule))
                        for j in K:
                            if left or j != 0:
                                add(z.Implies(bad, u[j]<=k-1))
                        key = frozenset(H) | frozenset(6+j for j in K)
                        for other, flag in blocked.items():
                            if len(key & other)>=2:
                                add(z.Or(z.Not(bad), z.Not(flag)))
                        blocked[key] = bad
                        exists = z.And(exists,z.Not(bad))
                    options.append(exists)
                table[J,(r,)] = z.Or(options)
        return table, [d]

    A, da = seven('a', left, 0)
    B, db = seven('b', False, 1) if two else single()
    for col in columns:
        add(z.Sum(col) == k)
    demands = da+db
    profiles = {a+b for _,a in A for _,b in B}

    @cache
    def available(row):
        h,g = row[:5],row[5:]
        bit = z.Bool('av'+str(row))
        add(bit == z.Or([z.And(a, B[tuple(j for j in C if j not in J),g])
                           for (J,h1),a in A.items() if h1 == h]))
        return bit

    steps = 0
    while True:
        result = s.check()
        if result == z.unsat:
            if os.environ.get('OCT_CVC5'):
                crosscheck(axioms, case)
            if not steps:
                raise RuntimeError("Empty initial model")
            print(case, result, steps, 'refinements', flush=True)
            return
        if result != z.sat:
            raise RuntimeError(result)
        steps += 1
        model = s.model()

        def true(formula):
            return z.is_true(model.eval(formula, model_completion=True))

        def present(table):
            out = {}
            for (J,h),flag in table.items():
                if true(flag):
                    out.setdefault(J, []).append(h)
            return out

        a,b = present(A),present(B)
        rows = {h+g for J in a for h in a[J]
                for g in b.get(tuple(j for j in C if j not in J), [])}
        active = [i for i,d in enumerate(demands) if true(d>0)]
        changed = False
        for i in active:
            bound = max((r[i] for r in rows), default=0)
            if true(demands[i]>bound):
                # Fractional feasibility implies this necessary condition.
                add(z.Implies(demands[i]>bound,
                                z.Or([available(r) for r in sorted(profiles) if r[i]>bound])))
                changed = True
                break
        if changed:
            continue
        for r in rows:
            if all(true(demands[i]<=r[i]) for i in active):
                add(z.Implies(available(r), z.Or([v>x for x,v in zip(r,demands)])))
                changed = True
        if changed:
            continue
        for r,q in permutations(rows, 2):
            for i in active:
                if r[i]-q[i] != 1:
                    continue
                lam = demands[i]-q[i]
                feasible = z.And([lam>0,lam<1]+[y+(x-y)*lam>=v
                                                for x,y,v in zip(r,q,demands)])
                if true(feasible):
                    add(z.Not(z.And(available(r),available(q),feasible)))
                    changed = True
        if not changed:
            raise RuntimeError(('Unresolved abstraction', rows, model))


if __name__ == '__main__':
    for job in sys.argv[1:] or CASES:
        solve(job)
