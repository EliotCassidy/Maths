"""targeted sampling: points inside bad full-dim joins (where a coordinate can fail)"""
import numpy as np, subprocess
from fast import JN
def bits(m):
    i = 0
    while m:
        if m & 1: yield i
        m >>= 1; i += 1
def bad_joins(inp):
    out = subprocess.run([JN, 'list'], input=inp, capture_output=True, text=True).stdout.split('\n')
    bad = {}; e = None
    for l in out:
        w = l.split()
        if not w: continue
        if w[0] == 'e': e = int(w[1]); bad[e] = []
        elif w[0] == 'bad': bad[e].append((int(w[2]), int(w[4]), int(w[6])))
    return bad
def targeted_points(V, inp, rng, per=20, cap=60):
    d = len(V[0]); bad = bad_joins(inp); P = []
    for e, L in bad.items():
        if not L: continue
        S0 = [v for v in V if v[e] == 0]; S1 = [v for v in V if v[e] == 1]
        idx = rng.permutation(len(L))[:cap]
        for j in idx:
            _, m0, m1 = L[j]
            G = np.array([S0[i] for i in bits(m0)] + [S1[i] for i in bits(m1)], float)
            W = rng.dirichlet([1.0] * len(G), size=per); P.append(W @ G)
    nb = [len(bad.get(e, [])) for e in range(d)]
    return (np.vstack(P) if P else np.zeros((0, d))), nb
