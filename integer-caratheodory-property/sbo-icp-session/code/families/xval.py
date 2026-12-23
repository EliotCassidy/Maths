"""Cross-validation: fam (float containment) vs exactchk (Fractions) at exact rational points of instances with bad
split joins.  usage: xval.py jsonl maxinst npts"""
import sys, json, random
import numpy as np
from fractions import Fraction as Fr
from famlib import Inst, gen_points
from exactchk import Exact, exact_point
fn = sys.argv[1]; MAXI = int(sys.argv[2]); NP = int(sys.argv[3]); rng = random.Random(5)
cnt = dict(inst=0, pts=0, st_mismatch=0, py_mismatch=0, r2_mismatch=0)
for L in open(fn):
    r = json.loads(L)
    if r.get('status') != 'ok' or not r.get('B1'): continue
    if not sum(v for k, v in r['hist'].items() if int(k) > 1) or r['nV'] > 45: continue
    n = r['n']; C = sorted(set(r['B1']) & set(r['B2'])); V = [tuple((b >> i) & 1 for i in range(n)) for b in C]
    I = Inst(V, args=('bad', '500')); E = Exact(V)
    P = gen_points(I, rng, NP, kinds=('inbad', 'dir', 'nearfac'))
    for k, lam in P:
        y, x = exact_point(E.Q, lam, 10**4)
        sl = min(b - sum(a[j] * y[j] for j in range(E.Q.d)) for a, b in E.Q.fac.values())
        if sl <= 0: continue
        rf = I.test_yx([([float(t) for t in y], [float(t) for t in x])])[0]
        st, r2 = E.status(y, x); ste = ''.join(st[e] for e in range(n)); pye = 1 if E.py(y) else 0
        r2any = 1 if any(r2.values()) else 0; r2all = 1 if all(r2.values()) else 0
        cnt['pts'] += 1
        if ste != rf['st']: cnt['st_mismatch'] += 1; print('ST', ste, rf['st'], flush=True)
        if pye != rf['PY']: cnt['py_mismatch'] += 1; print('PY', pye, rf['PY'])
        if (r2any, r2all) != (rf['R2any'], rf['R2all']): cnt['r2_mismatch'] += 1; print('R2', (r2any, r2all), rf)
    I.close(); cnt['inst'] += 1; print(cnt, flush=True)
    if cnt['inst'] >= MAXI: break
print('FINAL', cnt)
