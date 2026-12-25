"""Target B: glued copies. Pieces = SBO pairs (A, B, realised dim-5 rainbow pairs, faces of D/cf). Glue two pieces by
parallel connection P(M1,M1'), P(M2,M2') at basepoints p, p' (same in both matroids), optionally 2-sum (delete the
basepoint) or contract it; keep 6 <= dim <= 8, <= 60 common bases; strict SBO check; exact per-group + maxsim."""
import sys, json, random, time, itertools
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import *
import ex, ev, seeds, maxsim as MS
import numpy as np
rng = random.Random(int(sys.argv[1])); minutes = float(sys.argv[2])
pieces = [('A',) + ex.exA(), ('B',) + ex.exB(), ('rb2025231',) + seeds.rainbow(2025231), ('rb438483',) + seeds.rainbow(438483)]
for nm in ['D', 'cf11', 'cf13a']:
    n, B1, B2 = ex.ALL[nm]()
    for e in range(n):
        for op in ('del', 'con'):
            f = delete if op == 'del' else contract
            X1, X2 = f(B1, n, e), f(B2, n, e)
            if popc(X1[0]) == popc(X2[0]) and len(set(X1) & set(X2)) >= 6: pieces.append(('%s%s%d' % (nm, op, e), n - 1, X1, X2))
OUT = open('out/glue_%s.jsonl' % sys.argv[1], 'a'); t0 = time.time()
def dim(n, B1, B2):
    C = sorted(set(B1) & set(B2))
    if len(C) < 8 or len(C) > 60: return None
    V = np.array([[(x >> j) & 1 for j in range(n)] for x in C]); return int(np.linalg.matrix_rank(V[1:] - V[0]))
while time.time() - t0 < minutes * 60:
    (a, n1, P1, P2), (b, n2, R1, R2) = rng.choice(pieces), rng.choice(pieces)
    if n1 + n2 - 1 > 15: continue
    p, q = rng.randrange(n1), rng.randrange(n2)
    G1, n = parallel_connection(P1, n1, p, R1, n2, q); G2, _ = parallel_connection(P2, n1, p, R2, n2, q)
    op = rng.choice(['P', '2sum', 'con'])
    if op == '2sum': G1, G2 = delete(G1, n, p), delete(G2, n, p); n -= 1
    elif op == 'con': G1, G2 = contract(G1, n, p), contract(G2, n, p); n -= 1
    if not G1 or not G2 or popc(G1[0]) != popc(G2[0]): continue
    d = dim(n, G1, G2)
    if d is None or not (6 <= d <= 8): continue
    s1, s2 = sbo(G1, n, timeout=300), sbo(G2, n, timeout=300)
    rec = dict(a=a, b=b, p=p, q=q, op=op, n=n, d=d, sbo=[s1, s2])
    if s1 and s2:
        r = ev.evaluate(n, G1, G2, tmo=90, maxV=60, full=False, rng=rng)
        rec.update({k: r.get(k) for k in ('nV', 'nfail', 'ngroups', 'badjoins', 'joins', 'per_group')})
        if r.get('nfail', 0) >= 1:
            m = MS.maxsim(n, G1, G2, tmo=600); rec['maxsim'] = m.get('maxsim'); rec['maxsim_x'] = m.get('x')
            if rec['maxsim'] == r['ngroups']: open('esc/SSFAIL_glue_%d.json' % int(time.time()), 'w').write(json.dumps(dict(rec, B1=G1, B2=G2)))
        rec['B1'] = G1; rec['B2'] = G2
    OUT.write(json.dumps(rec) + '\n'); OUT.flush()
    print(a, b, op, n, d, rec.get('sbo'), rec.get('nV'), rec.get('nfail'), rec.get('ngroups'), rec.get('maxsim'), round(time.time() - t0), flush=True)
