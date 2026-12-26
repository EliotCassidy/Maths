"""Extend Theorem O to simple rank-three SBO summands with arbitrary lines.

Use QF_LRA and finite separation of valid clauses. Only UNSAT proves a case.
See long_REPORT.md for the abstraction, including why rejected profiles are sound.
"""
from functools import cache
from itertools import combinations, permutations, product
import sys
import os
import z3 as z
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"oct"))
from local import LINES

C = range(6)
CASES = ('ssl','dsl','dsr','ddl','pdl','pdr','psl','psr')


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
    left = case[2]=='l'  # the lightest element f is on the left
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
        add(z.Sum([z.If(v>0,1,0) for v in d])>=3)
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

    witnesses=[]
    # Columns retain total mass only, never an implicit cardinality bound.
    def grouped(name, kind, force, first):
        single = kind == 's'
        n = 2 if single else 5
        # single types H, outside. double types centre, x, y, A', B'.
        W = [z.RealVector(name+str(i),6) for i in range(n)]
        groups = range(n)
        F = [z.Bool(name+'light'+str(i)) for i in groups]
        if force:
            add(z.Or(F),*distinct(F))
        for i in groups:
            for j in C:
                y=W[i][j]
                columns[j].append(y)
                add(z.Or(y==0,y>=1))
            if force:
                add(z.Implies(F[i],z.Or(W[i][0]==1,W[i][0]>=2)))
        w=list(map(z.Sum,W))
        add(z.Sum(w)==3*k)
        if first:
            code=[z.Sum([z.If(W[i][j]>0,2**(n-i),0) for i in groups]) for j in C]
            for j in range(1,5):add(code[j]>=code[j+1])
        if single:
            d=[2-2*k+w[0]]
            add(d[0]>0,d[0]<2)
        else:
            for i in range(3):
                add(w[i]>=1,w[i]<=k-1,*distinct([x>0 for x in W[i]]))
            add(w[1]+w[2]<3,w[0]>k-2)
            d=[2-2*k+w[0]+w[i] for i in (3,4)]
            add(d[0]>0,d[1]>0,z.Sum(d)<=1)
        table={}
        blocked={}
        for J in combinations(C,3):
            if force != (0 in J): continue
            for typ in product(groups,repeat=3):
                if single:
                    row=(typ.count(0),)
                else:
                    row=tuple(typ.count(0)+typ.count(i) for i in (3,4))
                    if any(typ.count(i)>1 for i in range(3)):continue
                if max(row)>2:continue
                choices=[F[i] if j==0 else W[i][j]>0 for i,j in zip(typ,J)]
                exists=z.And(choices)
                if max(row)<2:
                    bad=z.Bool(f'{name}bad{typ}{J}')
                    key=frozenset(zip(typ,J))
                    blocked[key]=bad
                    total=z.Sum([W[i][j] if j!=0 else z.RealVal(1) for i,j in key])
                    add(z.Implies(bad,z.And(exists,total<=2*k-2)))
                    for i,j in key:
                        if j==0: continue
                        if not single or i==0:
                            add(z.Implies(bad,W[i][j]<=k-1))
                    exists=z.And(exists,z.Not(bad))
                table.setdefault((J,row),[]).append(exists)
        witnesses.append((W,blocked,single))
        if not single:
            for i in (1,2):
                add(*distinct([b for key,b in blocked.items() if {a for a,j in key}=={3,4,i}]))

        return {key:z.Or(v) for key,v in table.items()},d

    def side(index):
        name='ab'[index]
        kind=case[index]
        force=(index==0)==left
        if kind=='p':return seven(name,force,index)
        return grouped(name,kind,force,index==0)
    A,da=side(0)
    B,db=side(1)
    for col in columns:
        add(z.Sum(col) == k)
    demands = da+db
    profiles = {a+b for _,a in A for _,b in B}

    @cache
    def available(row):
        h,g = row[:len(da)],row[len(da):]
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

        changed=False
        for W,blocked,single in witnesses:
            if not single: continue
            selected=[key for key,flag in blocked.items() if true(flag)]
            for a,b in combinations(selected,2):
                if len(a&b)<2:continue
                union=a|b
                if sum(i==0 for i,j in union)>1:
                    limit=z.BoolVal(False)
                else:
                    limit=z.Sum([W[i][j] if j else z.RealVal(1) for i,j in union])<=2*k-2
                if not true(limit):
                    add(z.Implies(z.And(blocked[a],blocked[b]),limit))
                    changed=True
        if changed:continue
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
            print('BAD',case,rows,model.eval(k),[str(model.eval(v)) for v in demands],flush=True)
            print([(str(key),str(model[key])) for key in model if not str(key).startswith('av') and str(model[key]) not in ('0','False')],flush=True)
            raise RuntimeError(case)


if __name__ == '__main__':
    for job in sys.argv[1:] or CASES:
        solve(job)
