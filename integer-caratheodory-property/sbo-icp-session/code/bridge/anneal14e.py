"""Exact annealing, objective: 10*maxsim/ngroups (z3 Optimize) + 3*nfail/ngroups (per-group z3) + bad-join fraction.
States: SBO pairs (n,B1,B2), dim 6..DMAX, <= 45 common bases. Moves: label transposition (SBO-preserving),
re-placing an element by a principal extension, relaxing a circuit-hyperplane (both strictly SBO-checked).
usage: anneal14c.py start seed minutes  (start = example name or 'pool:M1name:M2name:perm')"""
import sys, json, random, time, math, pickle
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import *
import ex, ev, maxsim as MS
start, seed, minutes = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); DMAX = 8
rng = random.Random(seed)
if start.startswith('pool:'):
    _, a, b, perm = start.split(':'); P = pickle.load(open('pool.pkl', 'rb'))
    allm = {nm: (k[0], B) for k in P for nm, B in P[k]}; n, B1 = allm[a]; _, Bb = allm[b]; B2 = relabel(Bb, list(map(int, perm.split(','))))
elif start.startswith('prism:'):
    import seeds; n, B1, B2 = seeds.prism_seed(int(start.split(':')[1]))
elif start.startswith('json:'):
    rec = json.load(open(start[5:])); n, B1, B2 = rec['n'], rec['B1'], rec['B2']
elif start.startswith('file:'):
    _, fn, st = start.split(':'); rec = [json.loads(L) for L in open(fn) if json.loads(L)['step'] == int(st)][0]; B1, B2 = rec['B1'], rec['B2']; n = rec['r']['n']
elif start.startswith('rb:'):
    import seeds; n, B1, B2 = seeds.rainbow(int(start.split(':')[1]))
else: n, B1, B2 = ex.ALL[start]()
tag = '%s_%d' % (start.replace(':','-').replace('*','s').replace(',','').replace('/','_')[:40], seed)
OUT = open('out/anne_%s.jsonl' % tag, 'a')
def evaluate(n, X1, X2):
    r = ev.evaluate(n, X1, X2, tmo=60, maxV=70, full=False, rng=rng)
    if r.get('status') != 'ok' or not (6 <= r.get('d', 0) <= DMAX) or r.get('ngroups', 0) == 0: return r, -1e9
    if r['nfail'] >= 1:
        m = MS.maxsim(n, X1, X2, tmo=300); r['maxsim'] = m.get('maxsim', 0); r['maxsim_set'] = m.get('set'); r['maxsim_x'] = m.get('x')
        if r['maxsim'] == r['ngroups']: r['SSFAIL'] = True
    else: r['maxsim'] = 0
    g = r['ngroups']; return r, 10.0 * r['maxsim'] / g + 3.0 * r['nfail'] / g + r['badjoins'] / max(1, r['joins'])
def move(n, B1, B2):
    """moves on M1 only (M2 = pairs partition kept fixed)"""
    B = B1; k = rng.random(); r = popc(B[0])
    if k < 0.15:
        a, b = rng.sample(range(n), 2); perm = list(range(n)); perm[a], perm[b] = b, a
        X = relabel(B, perm); return (n, X, B2, 'tr0')
    if k < 0.65:
        e = rng.randrange(n); D = delete(B, n, e)
        if popc(D[0]) != r: return None
        R = closure_rank_table(D, n - 1); Fl = [F for F in flats(D, n - 1, R) if 0 < R[F] < r]
        F = rng.choice(Fl + [(1 << (n - 1)) - 1]); X = principal_ext(D, n - 1, F, R)
        perm = [j if j < e else j + 1 for j in range(n - 1)] + [e]; X = relabel(X, perm)
        if X == B or not sbo(X, n): return None
        return n, X, B2, 'ext0'
    if k < 0.85:
        CH = circuit_hyperplanes(B, n)
        if not CH: return None
        X = relax(B, rng.choice(CH))
        if not sbo(X, n): return None
        return n, X, B2, 'rlx0'
    # tighten: remove one base (keeps a matroid only for special bases)
    for _ in range(30):
        b = rng.choice(B); X = [x for x in B if x != b]
        if is_matroid(X, n) and sbo(X, n): return n, X, B2, 'tgt0'
    return None
cur = (n, B1, B2); rcur, scur = evaluate(n, B1, B2); best = scur
OUT.write(json.dumps(dict(step=0, mv='seed', score=scur, r=rcur, B1=B1, B2=B2)) + '\n'); OUT.flush()
T = 0.3; t0 = time.time(); step = 0
while time.time() - t0 < minutes * 60:
    step += 1; m = move(*cur)
    if m is None: continue
    nn, X1, X2, mv = m
    if not set(X1) & set(X2): continue
    r, s = evaluate(nn, X1, X2)
    rec = dict(step=step, mv=mv, score=s, r=r, B1=X1, B2=X2); OUT.write(json.dumps(rec) + '\n'); OUT.flush()
    if r.get('SSFAIL'): open('esc/SSFAIL_d_%s_%d.json' % (tag, step), 'w').write(json.dumps(rec))
    if s > -1e8 and (s >= scur or rng.random() < math.exp((s - scur) / T)): cur = (nn, X1, X2); scur = s
    best = max(best, s); T = max(0.05, T * 0.99)
    print(step, mv, round(s, 3), r.get('d'), r.get('nV'), r.get('nfail'), r.get('maxsim'), r.get('ngroups'), 'cur', round(scur, 3), 'best', round(best, 3), round(time.time() - t0), flush=True)
