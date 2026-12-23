"""Exact annealing over SBO pairs; objective = simultaneous failing split groups (z3).
usage: anneal14.py seedname seed minutes"""
import sys, json, random, time, math
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import *
import ex, ev
name, seed, minutes = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
n, B1, B2 = ex.ALL[name]()
OUT = open('out/ann_%s_%d.jsonl' % (name, seed), 'a')
def score(r):
    if r.get('status') != 'ok' or not (6 <= r.get('d', 0) <= 9) or r.get('ngroups', 0) == 0: return -1e9
    g = r['ngroups']; return 10.0 * r['maxsim'] / g + 3.0 * r['nfail'] / g + r['badjoins'] / max(1, r['joins'])
def move(n, B1, B2):
    Ms = [B1, B2]; i = rng.randrange(2); B = Ms[i]; k = rng.random()
    if k < 0.45:
        a, b = rng.sample(range(n), 2); perm = list(range(n)); perm[a], perm[b] = b, a
        Ms[i] = relabel(B, perm); return n, Ms[0], Ms[1], 'tr%d' % i
    if k < 0.85:
        e = rng.randrange(n); r = popc(B[0])
        D = delete(B, n, e)
        if popc(D[0]) != r: return None   # e coloop
        R = closure_rank_table(D, n - 1); Fl = [F for F in flats(D, n - 1, R) if 0 < R[F] < r]
        F = rng.choice(Fl + [(1 << (n - 1)) - 1])
        X = principal_ext(D, n - 1, F, R)
        # new element is index n-1; move it back to position e
        perm = [j if j < e else j + 1 for j in range(n - 1)] + [e]
        X = relabel(X, perm)
        if not sbo(X, n): return None
        Ms[i] = X; return n, Ms[0], Ms[1], 'ext%d' % i
    CH = circuit_hyperplanes(B, n)
    if not CH: return None
    X = relax(B, rng.choice(CH))
    if not sbo(X, n): return None
    Ms[i] = X; return n, Ms[0], Ms[1], 'rlx%d' % i
cur = (n, B1, B2); rcur = ev.evaluate(n, B1, B2, tmo=60, maxV=70, rng=rng); scur = score(rcur); best = scur
OUT.write(json.dumps(dict(step=0, mv='seed', score=scur, r=rcur, B1=B1, B2=B2)) + '\n'); OUT.flush()
T = 0.6; t0 = time.time(); step = 0
while time.time() - t0 < minutes * 60:
    step += 1
    m = move(*cur)
    if m is None: continue
    nn, X1, X2, mv = m
    if set(X1) & set(X2) == set(): continue
    r = ev.evaluate(nn, X1, X2, tmo=60, maxV=70, rng=rng); s = score(r)
    rec = dict(step=step, mv=mv, score=s, r=r, B1=X1, B2=X2); OUT.write(json.dumps(rec) + '\n'); OUT.flush()
    if r.get('SSFAIL'):
        open('esc/SSFAIL_%s_%d_%d.json' % (name, seed, step), 'w').write(json.dumps(rec))
    if s > -1e8 and (s >= scur or rng.random() < math.exp((s - scur) / T)):
        cur = (nn, X1, X2); scur = s
    best = max(best, s)
    T = max(0.05, T * 0.995)
    print(step, mv, round(s, 3), r.get('d'), r.get('nV'), r.get('nfail'), r.get('maxsim'), r.get('ngroups'), 'cur', round(scur, 3), 'best', round(best, 3), flush=True)
