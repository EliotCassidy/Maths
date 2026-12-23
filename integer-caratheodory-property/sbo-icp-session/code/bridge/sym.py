"""Symmetric search (EXACT). Permutation symmetries g of the vertex set V (g(V)=V) map splits to splits preserving
indices. At a point fixed by a group H, element e fails iff g(e) fails. symquery: z3 for p in the H-fixed part of int Q,
uncovered (margin eps, an open set of aff Q) by all good split joins of all split groups."""
import sys, itertools, json, random, time
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
import z3, zfast, ev
from fractions import Fraction as Fr
from famlib import candidate_ineqs, Inst
def autgroup(V, n, limit=200000):
    Vs = set(V); cols = [tuple(v[e] for v in V) for e in range(n)]
    # refine by column weight and pair-profile
    sig = [sum(c) for c in cols]
    gens = []; out = []
    def ext(perm, used):
        k = len(perm)
        if k == n:
            out.append(tuple(perm)); return len(out) < limit
        for j in range(n):
            if j in used or sig[j] != sig[k]: continue
            # partial check: projection onto first k+1 coordinates must map V-projection to itself
            perm.append(j); used.add(j)
            proj = set(tuple(v[i] for i in range(k + 1)) for v in V)
            img = set(tuple(v[perm[i]] for i in range(k + 1)) for v in V)
            ok = proj == img
            if ok and not ext(perm, used): return False
            perm.pop(); used.discard(j)
        return True
    ext([], set())
    G = [g for g in out if set(tuple(v[g[i]] for i in range(n)) for v in V) == Vs]
    return G
def symquery(Q, fac, joins, H, tmo=600):
    """H: list of permutations g with (x_g(i))_i = x on fixed points: impose x_i = x_{g(i)}"""
    d = Q.d; Yv = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps'); s = z3.Solver(); s.set('timeout', int(tmo * 1000))
    lin = lambda a: z3.Sum([a[i] * Yv[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    s.add(eps > 0)
    for F, (a, b) in fac: s.add(lin(a) <= b - eps)
    # original coords x = v0 + sum_k y_k B[k]
    ch = Q.ch; n = len(ch.v0)
    X = [z3.Sum([z3.RealVal(ch.v0[e])] + [ch.B[k][e] * Yv[k] for k in range(d) if ch.B[k][e]]) for e in range(n)]
    for g in H:
        for i in range(n):
            if g[i] != i: s.add(X[i] == X[g[i]])
    for J in joins: s.add(z3.Or([lin(a) >= b + eps for a, b in J]))
    r = s.check()
    if r == z3.sat:
        m = s.model(); y = [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Yv]; return 'sat', y
    return str(r), None
def analyse_sym(n, B1, B2, tmo=600, maxV=60, H=None):
    C = sorted(set(B1) & set(B2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    res = dict(n=n, nV=len(V))
    if len(V) < 4 or len(V) > maxV: res['status'] = 'skip'; return res
    ineqs = candidate_ineqs(B1, B2, n); Q, fac, E, PYJ, stats = zfast.zdump(V, ineqs); res['d'] = Q.d
    G = ev.groups_of(V, n); res['ngroups'] = len(G)
    Aut = autgroup(V, n) if H is None else H; res['aut'] = len(Aut)
    # orbits of split groups under Aut
    gid = {e: gi for gi, g in enumerate(G) for e in g}
    orb = {}; 
    for gi, g in enumerate(G):
        o = frozenset(gid[a[g[0]]] for a in Aut if a[g[0]] in gid)
        orb[o] = 1
    res['orbits'] = [sorted(o) for o in orb]
    res['badjoins'] = sum(stats[e][1] for e in stats)
    reps = [min(o) for o in orb]
    joins = [H_ for gi in reps for H_, ph in E[G[gi][0]]]
    if any(stats[G[gi][0]][1] == 0 for gi in reps): res['symSS'] = 'trivial(no bad joins at some orbit)'; res['status'] = 'ok'; return res
    t = time.time(); r, y = symquery(Q, fac, joins, [a for a in Aut], tmo=tmo); res['symSS'] = r; res['tq'] = round(time.time() - t, 1)
    if y: res['witness'] = [str(c) for c in Q.ch.from_chart(y)]
    res['status'] = 'ok'; return res
if __name__ == '__main__':
    import ex
    for k in sys.argv[1:]:
        n, B1, B2 = ex.ALL[k](); print(k, json.dumps(analyse_sym(n, B1, B2)), flush=True)
