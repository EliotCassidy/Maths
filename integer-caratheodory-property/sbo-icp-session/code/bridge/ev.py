"""Exact evaluation of a matroid pair for Target B (EXACT: integer joins, z3 over Q).
evaluate(n,B1,B2) -> dict: d, nV, groups (elements with the same split up to x->1-x), failing groups (z3 per group),
maxsim (largest set of groups failing simultaneously, greedy search seeded by z3 witnesses + fam status),
SSfail witness if all groups fail at one point."""
import sys, time, json, random
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
import zfast, z3
from famlib import Inst, candidate_ineqs
from fractions import Fraction as Fr
def groups_of(V, n):
    cols = {}
    G = []
    for e in range(n):
        c = tuple(v[e] for v in V)
        if len(set(c)) == 1: continue
        cc = tuple(1 - a for a in c)
        key = min(c, cc)
        if key not in cols: cols[key] = len(G); G.append([e])
        else: G[cols[key]].append(e)
    return G
def evaluate(n, B1, B2, tmo=120, maxV=140, full=True, rng=None, log=None):
    rng = rng or random.Random(0)
    C = sorted(set(B1) & set(B2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    res = dict(n=n, nV=len(V))
    if len(V) < 3 or len(V) > maxV: res['status'] = 'skip'; return res
    t0 = time.time()
    ineqs = candidate_ineqs(B1, B2, n)
    Q, fac, E, PYJ, stats = zdump_safe(V, ineqs)
    if Q is None: res['status'] = 'zdump_fail'; return res
    res['d'] = Q.d; res['facets'] = len(fac)
    G = groups_of(V, n); res['groups'] = G
    nb = {gi: stats.get(g[0], (0, 0))[1] for gi, g in enumerate(G)}
    ng = {gi: stats.get(g[0], (0, 0))[0] for gi, g in enumerate(G)}
    res['badjoins'] = sum(nb.values()); res['joins'] = sum(nb.values()) + sum(ng.values())
    joins = {gi: [H for H, ph in E.get(g[0], [])] for gi, g in enumerate(G)}
    I = Inst(V, args=(), ineqs=ineqs, doJ=False)
    def status_at(y):
        x = Q.ch.from_chart(y); fr = I.test_yx([([float(c) for c in y], [float(c) for c in x])])[0]
        if fr is None: return None, x
        st = fr['st']; fails = [gi for gi, g in enumerate(G) if st[g[0]] in 'B0']
        return fails, x
    fail = {}; wit = {}
    for gi in range(len(G)):
        if nb[gi] == 0: fail[gi] = 'nobad'; continue
        r, y = zfast.query(Q, fac, joins[gi], tmo=tmo); fail[gi] = r
        if y: wit[gi] = y
    res['per_group'] = {str(k): v for k, v in fail.items()}
    F = [gi for gi in fail if fail[gi] == 'sat']; res['nfail'] = len(F); res['ngroups'] = len(G)
    best = []; bestx = None
    for gi, y in wit.items():
        f, x = status_at(y)
        if f and len(f) > len(best): best = f; bestx = x
    if full and len(F) >= 2:
        # greedy growth from each failing group, using z3 joint queries
        tried = set()
        order = F[:]
        for start in order:
            S = [start]; ycur = wit[start]
            cand = [g for g in F if g != start]; rng.shuffle(cand)
            for g in cand:
                T = tuple(sorted(S + [g]))
                if T in tried: continue
                tried.add(T)
                r, y = zfast.query(Q, fac, sum((joins[h] for h in T), []), tmo=tmo)
                if r == 'sat':
                    S = list(T); ycur = y
            f, x = status_at(ycur)
            f = sorted(set(f or []) | set(S))
            if len(f) > len(best): best = f; bestx = x
            if len(best) == len(G): break
    res['maxsim'] = len(best); res['maxsim_set'] = best
    res['maxsim_x'] = [str(c) for c in bestx] if bestx is not None else None
    if len(G) and len(best) == len(G):
        res['SSFAIL'] = True
    I.close(); res['time'] = round(time.time() - t0, 1); res['status'] = 'ok'
    return res
def zdump_safe(V, ineqs):
    try: return zfast.zdump(V, ineqs)
    except Exception as ex:
        return None, None, None, None, None
if __name__ == '__main__':
    import ex
    for k in sys.argv[1:]:
        n, B1, B2 = ex.ALL[k](); r = evaluate(n, B1, B2); print(k, json.dumps(r), flush=True)
