"""Search for a gammoid certificate: M = T/Z with T transversal on E+Z (|Z|=z), presentation A_1..A_{r+z}.
(Gammoids are exactly the contractions of transversal matroids: Ingleton-Piff 1973.)
sat  -> explicit presentation; we re-verify it exactly by brute-force bipartite matching (no z3).
unsat for all z<=zmax -> inconclusive (only says: not a contraction of a transversal matroid with |Z|<=zmax).
usage: gammoid_search.py tag zmax tmo"""
import sys, itertools, json, time
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import z3, mops, ex, cert
def popc(x): return bin(x).count('1')
def has_pm(sets, X):
    """does X (list of vertices) have a perfect matching into the sets (index list) -- simple augmenting paths"""
    match = {}
    def aug(v, seen):
        for i, A in enumerate(sets):
            if v in A and i not in seen:
                seen.add(i)
                if i not in match or aug(match[i], seen): match[i] = v; return True
        return False
    for v in X:
        if not aug(v, set()): return False
    return True
def verify(B, n, r, z, pres):
    Bs = set(B); Zv = list(range(n, n + z))
    if len(pres) != r + z: return False
    for c in itertools.combinations(range(n), r):
        m = sum(1 << i for i in c)
        if has_pm(pres, list(c) + Zv) != (m in Bs): return False
    return True
def search(B, n, z, tmo=600):
    r = popc(B[0]); k = r + z; V = list(range(n + z)); Zv = list(range(n, n + z)); Bs = set(B)
    s = z3.Solver(); s.set('timeout', tmo * 1000)
    x = [[z3.Bool('x_%d_%d' % (i, v)) for v in V] for i in range(k)]
    # symmetry breaking: presentation sets lexicographically ordered is hard; skip
    for c in itertools.combinations(range(n), r):
        m = sum(1 << i for i in c); X = list(c) + Zv
        if m in Bs:
            mv = {(v, i): z3.Bool('m_%d_%d_%d' % (m, v, i)) for v in X for i in range(k)}
            for (v, i), b in mv.items(): s.add(z3.Implies(b, x[i][v]))
            for v in X: s.add(z3.PbEq([(mv[v, i], 1) for i in range(k)], 1))
            for i in range(k): s.add(z3.PbLe([(mv[v, i], 1) for v in X], 1))
        else:
            sv = {v: z3.Bool('s_%d_%d' % (m, v)) for v in X}
            tv = [z3.Bool('t_%d_%d' % (m, i)) for i in range(k)]
            for i in range(k):
                s.add(tv[i] == z3.Or([z3.And(sv[v], x[i][v]) for v in X]))
            s.add(z3.Sum([z3.If(sv[v], 1, 0) for v in X]) > z3.Sum([z3.If(t, 1, 0) for t in tv]))
    res = s.check()
    if res == z3.sat:
        mdl = s.model()
        pres = [set(v for v in V if z3.is_true(mdl.eval(x[i][v]))) for i in range(k)]
        return 'sat', pres
    return str(res), None
def get(tag):
    if tag == 'V8': n, B, _ = cert.vamos(); return n, B
    if tag.startswith('best'):
        L = [json.loads(l) for l in open('/private/tmp/claude-501/s/818939804822/scratchpad/w16/out/annd_prism-2025231_7.jsonl')]
        rr = [x for x in L if x['step'] == 23][0]; return 12, rr['B1'] if tag.endswith('N') else rr['B2']
    k, side = tag.split('.')
    n, B1, B2 = ex.ALL[k](); return n, (B1 if side == 'M1' else B2)
if __name__ == '__main__':
    tag = sys.argv[1]; zmax = int(sys.argv[2]); tmo = int(sys.argv[3])
    n, B = get(tag)
    for dual in (False, True):
        BB = mops.dual(B, n) if dual else B
        for z in range(zmax + 1):
            t0 = time.time(); res, pres = search(BB, n, z, tmo)
            ok = verify(BB, n, popc(BB[0]), z, pres) if pres else None
            print(json.dumps(dict(tag=tag, dual=dual, z=z, res=res, verified=ok, pres=[sorted(p) for p in pres] if pres else None, t=round(time.time() - t0, 1))), flush=True)
            if ok: sys.exit(0)
