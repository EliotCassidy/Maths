"""Exact annealing towards Lemma-SS failure on pairs (M1,M2), M1 CERTIFIED non-gammoid (Ingleton violation inside M1,
re-checked after every M1 move), both strictly SBO (C++ two-sided test after every move).
Objective = 10*maxsim/ngroups + 3*nfail/ngroups + badjoin fraction (exact: z3 / integer joins; bridge ev+maxsim).
usage: anneal16.py startfile line seed minutes"""
import sys, json, random, time, math
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
from mops import *
import ev, maxsim as MS, cert
fn, line, seed, minutes = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); DMIN, DMAX = 6, 7
rng = random.Random(seed)
rec = [json.loads(L) for L in open(fn)][line]; B1, B2 = rec['B1'], rec['B2']; n = 9
tag = 'a16_%s_%d_%d' % (fn.split('/')[-1].split('.')[0], line, seed)
OUT = open('out/%s.jsonl' % tag, 'a')
def certified(B): return cert.ingleton(B, n, maxsize=2, contract=(0,)) is not None
def evaluate(X1, X2):
    r = ev.evaluate(n, X1, X2, tmo=60, maxV=60, full=False, rng=rng)
    if r.get('status') != 'ok' or not (DMIN <= r.get('d', 0) <= DMAX) or r.get('ngroups', 0) == 0: return r, -1e9
    if r['nfail'] >= 1:
        m = MS.maxsim(n, X1, X2, tmo=300); r['maxsim'] = m.get('maxsim', 0); r['maxsim_set'] = m.get('set'); r['maxsim_x'] = m.get('x')
        if r['maxsim'] == r['ngroups']: r['SSFAIL'] = True
    else: r['maxsim'] = 0
    g = r['ngroups']; return r, 10.0 * r['maxsim'] / g + 3.0 * r['nfail'] / g + r['badjoins'] / max(1, r['joins'])
def mv1(B):
    k = rng.random(); r = popc(B[0])
    if k < 0.2:
        a, b = rng.sample(range(n), 2); perm = list(range(n)); perm[a], perm[b] = b, a; return relabel(B, perm), 'tr'
    if k < 0.65:
        e = rng.randrange(n); D = delete(B, n, e)
        if popc(D[0]) != r: return None, None
        R = closure_rank_table(D, n - 1); Fl = [F for F in flats(D, n - 1, R) if 0 < R[F] < r]
        F = rng.choice(Fl + [(1 << (n - 1)) - 1]); X = principal_ext(D, n - 1, F, R)
        perm = [j if j < e else j + 1 for j in range(n - 1)] + [e]; return relabel(X, perm), 'ext'
    if k < 0.85:
        CH = circuit_hyperplanes(B, n)
        if not CH: return None, None
        return relax(B, rng.choice(CH)), 'rlx'
    for _ in range(30):
        b = rng.choice(B); X = [x for x in B if x != b]
        if is_matroid(X, n): return X, 'tgt'
    return None, None
def move(B1, B2):
    side = rng.random() < 0.5
    X, lab = mv1(B1 if side else B2)
    if X is None or X == (B1 if side else B2) or not sbo(X, n): return None
    if side:
        if not certified(X): return None
        return X, B2, '1' + lab
    return B1, X, '2' + lab
assert certified(B1) and sbo(B1, n) and sbo(B2, n)
cur = (B1, B2); rcur, scur = evaluate(B1, B2); best = scur
OUT.write(json.dumps(dict(step=0, mv='seed', score=scur, r=rcur, B1=B1, B2=B2)) + '\n'); OUT.flush()
T = 0.3; t0 = time.time(); step = 0
while time.time() - t0 < minutes * 60:
    step += 1; m = move(*cur)
    if m is None: continue
    X1, X2, mv = m
    if len(set(X1) & set(X2)) < 8: continue
    r, s = evaluate(X1, X2)
    rec = dict(step=step, mv=mv, score=s, r=r, B1=X1, B2=X2); OUT.write(json.dumps(rec) + '\n'); OUT.flush()
    if r.get('SSFAIL'): open('esc16/SSFAIL_%s_%d.json' % (tag, step), 'w').write(json.dumps(rec))
    if s > -1e8 and (s >= scur or rng.random() < math.exp((s - scur) / T)): cur = (X1, X2); scur = s
    best = max(best, s); T = max(0.05, T * 0.99)
    print(step, mv, round(s, 3), r.get('d'), r.get('nV'), r.get('nfail'), r.get('maxsim'), r.get('ngroups'), 'cur', round(scur, 3), 'best', round(best, 3), round(time.time() - t0), flush=True)
