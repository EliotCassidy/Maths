"""SBO-matroid realizability of a rainbow set V ⊆ {0,1}^k, optionally imposing a symmetry group on the
ground set {a_i=i, b_i=k+i} (given by generators as permutations of range(2k)). CEGAR on SBO."""
import sys, itertools, z3, time
from mat import sbo_check
def realize(V, k, gens=(), maxit=500, timeout=0, verbose=True, fix=None):
    n = 2 * k; V = set(map(tuple, V))
    subs = [sum(1 << i for i in S) for S in itertools.combinations(range(n), k)]
    def img(g, S): return sum(1 << g[i] for i in range(n) if S >> i & 1)
    rep = {}
    for S in subs:
        if S in rep: continue
        orb = {S}; st = [S]
        while st:
            X = st.pop()
            for g in gens:
                Y = img(g, X)
                if Y not in orb: orb.add(Y); st.append(Y)
        for X in orb: rep[X] = S
    reps = sorted(set(rep.values()))
    var = {S: z3.Bool('b%d' % S) for S in reps}
    b = lambda S: var[rep[S]]
    s = z3.Solver()
    if timeout: s.set('timeout', timeout)
    for x in itertools.product((0, 1), repeat=k):
        S = sum(1 << (i if x[i] else k + i) for i in range(k))
        s.add(b(S) if x in V else z3.Not(b(S)))
    if fix:
        for S, val in fix.items(): s.add(b(S) if val else z3.Not(b(S)))
    ncl = 0
    for S in reps:                 # exchange for pairs (S,T) with S a representative suffices by symmetry
        for T in subs:
            if S == T: continue
            D = S & ~T; E = T & ~S
            for x in range(n):
                if D >> x & 1:
                    s.add(z3.Implies(z3.And(b(S), b(T)), z3.Or([b((S & ~(1 << x)) | (1 << y)) for y in range(n) if E >> y & 1]))); ncl += 1
    if verbose: print('orbit vars', len(reps), 'exchange clauses', ncl, flush=True)
    for it in range(maxit):
        r = s.check()
        if r != z3.sat: return str(r), None, it
        m = s.model(); bases = [S for S in subs if z3.is_true(m.eval(b(S), model_completion=True))]
        ok, sb, out = sbo_check(n, bases)
        assert ok, 'not a matroid?'
        if sb: return 'sat', bases, it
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
                    conds.append(b(X))
                opts.append(z3.And(conds))
            s.add(z3.Implies(z3.And(b(S), b(T)), z3.Or(opts)))
        if verbose: print('  iter', it, '#bases', len(bases), 'SBO-failing pairs (<=200 shown)', len(fails), flush=True)
    return 'maxit', None, maxit
if __name__ == '__main__':
    k = int(sys.argv[1]); m = int(sys.argv[2]); sym = sys.argv[3] if len(sys.argv) > 3 else ''
    V = [tuple((x >> j) & 1 for j in range(k)) for x in range(1 << k) if m >> x & 1]
    gens = []
    if 'cyc' in sym: gens.append(tuple([(i + 1) % k for i in range(k)] + [k + (i + 1) % k for i in range(k)]))
    t = time.time(); r = realize(V, k, gens); print(r[0], 'iters', r[2], 'time %.1f' % (time.time() - t))
    if r[1]: 
        print('bases', len(r[1])); open('realized_%d.txt' % m, 'w').write('\n'.join(map(str, r[1])) + '\n')
