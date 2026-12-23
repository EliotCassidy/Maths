"""Anatomy at a witness point: for each fractional element, all full-dim split joins containing p, with dims and index."""
import sys, json
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from fractions import Fraction as Fr
from exactchk import Exact, contains
fn, step = sys.argv[1], int(sys.argv[2])
rec = [json.loads(L) for L in open(fn) if json.loads(L)['step'] == step][0]; r = rec['r']; n = r['n']
C = sorted(set(rec['B1']) & set(rec['B2'])); V = [tuple((c >> j) & 1 for j in range(n)) for c in C]
X = Exact(V); x = [Fr(s) for s in r['maxsim_x']]; y = X.Q.ch.to_chart(x)
print('V', [''.join(map(str, v)) for v in V])
print('x', r['maxsim_x'])
for e in range(n):
    if not (0 < x[e] < 1) or e >= n // 2: continue
    L = []
    for G0, G1 in X.split_pairs(e):
        ix = X.index(G0, G1)
        if ix and contains(X.Q, X.T, G0, G1, y): L.append((X.fl[G0], X.fl[G1], ix, sorted(G0), sorted(G1)))
    print('e', e, 'joins containing p:', len(L), 'index hist', {i: sum(1 for l in L if l[2] == i) for i in set(l[2] for l in L)})
    for l in L[:6]: print('   dims', l[0], l[1], 'idx', l[2], 'G0', [''.join(map(str, V[i])) for i in l[3]], 'G1', [''.join(map(str, V[i])) for i in l[4]])
print('PY apexes', X.py(y))
