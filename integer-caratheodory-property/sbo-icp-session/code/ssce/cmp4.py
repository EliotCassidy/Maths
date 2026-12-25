import itertools
from chart import pm1_closed
from gx import Poly
from idp import is_idp
d = 4; N = 16
pts = [tuple((x >> j) & 1 for j in range(d)) for x in range(N)]
G = []
for perm in itertools.permutations(range(d)):
    for f in range(N):
        G.append([sum(((x >> perm[j]) & 1) << j for j in range(d)) ^ f for x in range(N)])
def canon(m):
    return min(sum(1 << g[x] for x in range(N) if m >> x & 1) for g in G)
reps = set()
for m in range(1 << N):
    if bin(m).count('1') <= d: continue
    reps.add(canon(m))
print('classes', len(reps))
idp4 = set(canon(int(l)) for l in open('idp4.txt'))
cnt = {'full': 0, 'idp': 0, 'cut_idp': 0, 'cut_idp_missing': 0, 'cut': 0}
for m in sorted(reps):
    V = [pts[x] for x in range(N) if m >> x & 1]
    try: Q = Poly(V)
    except Exception: continue
    if Q.k < d: continue
    cnt['full'] += 1
    cut = pm1_closed(V)[0]; cnt['cut'] += cut
    ok = is_idp(V, Q=Q)[0]
    if ok:
        cnt['idp'] += 1
        if cut:
            cnt['cut_idp'] += 1
            if m not in idp4: cnt['cut_idp_missing'] += 1; print('missing', m, len(V))
    elif m in idp4: print('in idp4 but not IDP?', m)
print(cnt, 'idp4 size', len(idp4))
