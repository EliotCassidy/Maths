"""EXACT z3 follow-up for faces left open by cert.py: SS coverage (and R2s per facet region, PY) of each open face.
usage: zopen.py cert_jsonl source_jsonl [menus] -- source_jsonl lines are matched by (fam, seed, n, nV) order"""
import sys, json
from famlib import candidate_ineqs
from zfast import analyse
cert = [json.loads(L) for L in open(sys.argv[1])]
menus = tuple(sys.argv[3].split(',')) if len(sys.argv) > 3 else ('SS', 'R2s')
src = []
for fn in sys.argv[2].split(','):
    for L in open(fn):
        r = json.loads(L)
        if r.get('status') == 'ok' and r.get('B1'): src.append(r)
# cert.py processed the source records in order; align by position within the same sources
assert len(src) >= len(cert)
for c, r in zip(cert, src):
    assert c['n'] == r['n'] and c['nV'] == len(set(r['B1']) & set(r['B2']))
    if not c['open']: continue
    n = r['n']; C = sorted(set(r['B1']) & set(r['B2'])); V = [tuple((b >> j) & 1 for j in range(n)) for b in C]
    ine = candidate_ineqs(r['B1'], r['B2'], n)
    for o in [o for o in c["open"] if o[0] <= 7 and o[1] <= 45]:
        W = V if len(o) == 2 else [V[i] for i in o[2]]
        res = analyse(W, ine, all_e=False, r2s=("R2s" in menus), py=("PY" in menus), tmo=600, label='%s %s seed %s face dim %d nV %d' % (c['fam'], 'P' if len(o) == 2 else 'face', c['seed'], o[0], o[1]))
        print(json.dumps(res), flush=True)
