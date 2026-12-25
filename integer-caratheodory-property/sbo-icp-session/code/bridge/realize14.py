"""Is V ⊆ {0,1}^k the rainbow-base set of a strictly SBO matroid N of rank k on {a_i = i, b_i = k+i}?
z3 SAT for basis exchange (all pairs), lazy SBO constraints (CEGAR) from the strict two-sided ./sbo check. EXACT/complete
(unsat = no such SBO matroid)."""
import sys, itertools, z3, time, json
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import sbo, is_matroid
import subprocess, os
def sbo_fail(B, n):
    out = subprocess.run(['./sbo'], input='%d %d %s\n' % (n, len(B), ' '.join(map(str, B))), capture_output=True, text=True).stdout.split()
    if out[0] == 'SBO': return None
    if out[0] == 'NOTMATROID': raise RuntimeError('not matroid')
    return int(out[1]), int(out[2])
def realize(V, k, maxit=3000, timeout=1200):
    n = 2 * k; V = set(map(tuple, V))
    subs = [sum(1 << i for i in S) for S in itertools.combinations(range(n), k)]
    b = {S: z3.Bool('b%d' % S) for S in subs}
    s = z3.Solver(); s.set('timeout', timeout * 1000)
    for x in itertools.product((0, 1), repeat=k):
        S = sum(1 << (i if x[i] else k + i) for i in range(k)); s.add(b[S] if x in V else z3.Not(b[S]))
    for S in subs:
        for T in subs:
            if S == T: continue
            D = S & ~T; E = T & ~S
            for x in range(n):
                if D >> x & 1:
                    s.add(z3.Implies(z3.And(b[S], b[T]), z3.Or([b[(S & ~(1 << x)) | (1 << y)] for y in range(n) if E >> y & 1])))
    for it in range(maxit):
        r = s.check()
        if r != z3.sat: return str(r), None, it
        m = s.model(); B = [S for S in subs if z3.is_true(m.eval(b[S], model_completion=True))]
        f = sbo_fail(B, n)
        if f is None: return 'sat', B, it
        S, T = f; A = [x for x in range(n) if (S & ~T) >> x & 1]; C = [x for x in range(n) if (T & ~S) >> x & 1]
        opts = []
        for perm in itertools.permutations(C):
            conds = []
            for msk in range(1, (1 << len(A))):
                X = sum(1 << A[i] for i in range(len(A)) if msk >> i & 1); Y = sum(1 << perm[i] for i in range(len(A)) if msk >> i & 1)
                conds += [b[(S & ~X) | Y], b[(T & ~Y) | X]]
            opts.append(z3.And(conds))
        s.add(z3.Implies(z3.And(b[S], b[T]), z3.Or(opts)))
    return 'maxit', None, maxit
if __name__ == '__main__':
    k = int(sys.argv[1])
    for m in map(int, sys.argv[2:]):
        V = [tuple((x >> j) & 1 for j in range(k)) for x in range(1 << k) if m >> x & 1]
        t = time.time(); r, B, it = realize(V, k)
        print(json.dumps(dict(mask=m, k=k, nV=len(V), result=r, iters=it, time=round(time.time() - t, 1), bases=B)), flush=True)
