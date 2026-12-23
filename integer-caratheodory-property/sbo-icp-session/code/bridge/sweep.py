"""Target B sweep: pairs (M, pi(M')) from the non-gammoid SBO pool, short hill-climbs over pi (transpositions) on the exact
objective (#split groups failing somewhere [z3] + bad-join fraction), full Lemma-SS z3 query (all groups at one point)
whenever >= 2 groups fail. usage: sweep.py seed minutes [dmax]"""
import sys, json, random, time, pickle
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import *
import ev, zfast
seed, minutes = int(sys.argv[1]), float(sys.argv[2]); dmax = int(sys.argv[3]) if len(sys.argv) > 3 else 8
rng = random.Random(seed); P = pickle.load(open('pool.pkl', 'rb')); keys = [k for k in P if k[0] >= 8]
OUT = open('out/sweep_%d.jsonl' % seed, 'a')
def dimV(n, B1, B2):
    C = sorted(set(B1) & set(B2))
    if len(C) < 8 or len(C) > 60: return None, len(C)
    import numpy as np
    V = np.array([[(x >> j) & 1 for j in range(n)] for x in C]); return int(np.linalg.matrix_rank(V[1:] - V[0])), len(C)
def full_ss(n, B1, B2, tmo=900):
    C = sorted(set(B1) & set(B2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    from famlib import candidate_ineqs
    Q, fac, E, PYJ, stats = zfast.zdump(V, candidate_ineqs(B1, B2, n))
    G = ev.groups_of(V, n); joins = [H for g in G for H, ph in E[g[0]]]
    r, y = zfast.query(Q, fac, joins, tmo=tmo)
    return r, ([str(c) for c in Q.ch.from_chart(y)] if y else None)
def obj(r):
    if r.get('status') != 'ok': return -1
    return r['nfail'] + r['badjoins'] / max(1, r['joins'])
t0 = time.time(); trial = 0
while time.time() - t0 < minutes * 60:
    trial += 1
    k = rng.choice(keys); n, rr = k
    (n1, M), (n2, Mp) = rng.choice(P[k]), rng.choice(P[k])
    perm = list(range(n)); rng.shuffle(perm)
    X2 = relabel(Mp, perm)
    d, nv = dimV(n, M, X2)
    if d is None or not (6 <= d <= dmax): continue
    r = ev.evaluate(n, M, X2, tmo=60, maxV=60, full=False, rng=rng); s = obj(r); cur = (perm, X2, r, s)
    for step in range(8):
        a, b = rng.sample(range(n), 2); p2 = cur[0][:]; p2[a], p2[b] = p2[b], p2[a]
        Y2 = relabel(Mp, p2); d2, nv2 = dimV(n, M, Y2)
        if d2 is None or not (6 <= d2 <= dmax): continue
        r2 = ev.evaluate(n, M, Y2, tmo=60, maxV=60, full=False, rng=rng); s2 = obj(r2)
        if s2 >= cur[3]: cur = (p2, Y2, r2, s2)
    perm, X2, r, s = cur
    rec = dict(trial=trial, M1=n1, M2=n2, n=n, perm=perm, d=r.get('d'), nV=r.get('nV'), nfail=r.get('nfail'), ngroups=r.get('ngroups'), badjoins=r.get('badjoins'), joins=r.get('joins'), per_group=r.get('per_group'))
    if r.get('nfail', 0) >= 2:
        ss, w = full_ss(n, M, X2); rec['fullSS'] = ss; rec['fullSS_w'] = w
        if ss == 'sat':
            open('esc/SSFAIL_sweep_%d_%d.json' % (seed, trial), 'w').write(json.dumps(dict(rec, B1=M, B2=X2)))
    OUT.write(json.dumps(rec) + '\n'); OUT.flush()
    print(trial, n1, n2, rec['d'], rec['nV'], rec['nfail'], rec['ngroups'], rec.get('fullSS'), round(time.time() - t0), flush=True)
