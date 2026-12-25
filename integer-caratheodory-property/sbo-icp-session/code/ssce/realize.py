"""Is V ⊆ {0,1}^k the rainbow-base set of an SBO matroid M1 of rank k on {a_i = i, b_i = k+i}?
SAT (z3) for the matroid basis-exchange axiom with lazy SBO constraints (CEGAR), SBO checked by brute force (sbo binary)."""
import sys, itertools, z3, time
from mat import sbo_check
def realize(V, k, maxit=2000, extra_fixed=None, verbose=True, timeout=600000):
    n = 2 * k; V = set(map(tuple, V))
    subs = [sum(1 << i for i in S) for S in itertools.combinations(range(n), k)]
    b = {S: z3.Bool('b%d' % S) for S in subs}
    s = z3.Solver(); s.set('timeout', timeout)
    for x in itertools.product((0, 1), repeat=k):
        S = sum(1 << (i if x[i] else k + i) for i in range(k))
        s.add(b[S] if x in V else z3.Not(b[S]))
    if extra_fixed:
        for S, val in extra_fixed.items(): s.add(b[S] if val else z3.Not(b[S]))
    for S in subs:
        for T in subs:
            if S == T: continue
            D = S & ~T; E = T & ~S
            for x in range(n):
                if D >> x & 1:
                    s.add(z3.Implies(z3.And(b[S], b[T]), z3.Or([b[(S & ~(1 << x)) | (1 << y)] for y in range(n) if E >> y & 1])))
    aux = 0
    for it in range(maxit):
        r = s.check()
        if r != z3.sat: return str(r), None, it
        m = s.model(); bases = [S for S in subs if z3.is_true(m.eval(b[S], model_completion=True))]
        ok, sb, out = sbo_check(n, bases)
        assert ok
        if sb: return 'sat', bases, it
        # add SBO constraints for all failing pairs reported (first one printed); recompute all failing pairs in python-light way
        fails = [tuple(map(int, l.split()[1:3])) for l in out.split('\n') if l.startswith('fail')]
        for (S, T) in fails:
            A = [x for x in range(n) if (S & ~T) >> x & 1]; C = [x for x in range(n) if (T & ~S) >> x & 1]
            opts = []
            for perm in itertools.permutations(C):
                conds = []
                for msk in range(1, (1 << len(A)) - 1):
                    X = S
                    for i in range(len(A)):
                        if msk >> i & 1: X = (X & ~(1 << A[i])) | (1 << perm[i])
                    conds.append(b[X])
                opts.append(z3.And(conds))
            s.add(z3.Implies(z3.And(b[S], b[T]), z3.Or(opts)))
        if verbose and it % 20 == 0: print('  iter', it, 'added', len(fails), flush=True)
    return 'maxit', None, maxit
