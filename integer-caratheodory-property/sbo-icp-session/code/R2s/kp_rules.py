"""Class K' (capacity-1 blocks of sizes s_k, transversal circuit-hyperplanes X = distance>=2 code): exact apex rules.
Coordinates: a vertex is a tuple v = (v_1..v_m), v_k in range(s_k); p = list of probability vectors p[k][i].
  s_x = sum_k (1 - p[k][x_k]) - 1 ; m_v = min_k p[k][v_k] ; x captures v iff d(v,x)>=3 and s_x < (d-1) m_v
(box-sense capture; 'not captured' implies a good pyramid apex, see report §4).  Also an exact first-exit check."""
import sys, random, itertools
from fractions import Fraction as Fr

def dist(u, v): return sum(1 for a, b in zip(u, v) if a != b)
def slack(p, x): return sum(1 - p[k][x[k]] for k in range(len(x))) - 1
def mv(p, v): return min(p[k][v[k]] for k in range(len(v)))
def captured(p, v, X):
    m = mv(p, v)
    return any(dist(v, x) >= 3 and slack(p, x) < (dist(v, x) - 1) * m for x in X)

def true_good(p, v, X, sizes):
    """exact first exit over the full H-description (box x_f>=0, x_f<=1 and corner cuts); good iff some D=1 facet ties the min"""
    best = None
    def upd(ratio, D):
        nonlocal best
        if best is None or ratio < best[0]: best = [ratio, {D}]
        elif ratio == best[0]: best[1].add(D)
    for k, s in enumerate(sizes):
        for i in range(s):
            if v[k] == i: upd(p[k][i], 1)          # x_f >= 0, f in v
            elif s == 2: pass                        # x_f<=1 same as other >=0
            else: upd(1 - p[k][i], 1)                # x_f <= 1 (valid, D=1)
    for x in X:
        D = dist(v, x) - 1
        if D >= 1: upd(slack(p, x) / D, D)
    return 1 in best[1]

def random_code(sizes, rng, target):
    T = list(itertools.product(*[range(s) for s in sizes])); rng.shuffle(T); X = []
    for t in T:
        if len(X) >= target: break
        if all(dist(t, x) >= 2 for x in X): X.append(t)
    return X

def rand_p(sizes, rng, mode):
    p = []
    for s in sizes:
        if mode == 'u': w = [Fr(rng.randint(1, 100)) for _ in range(s)]
        elif mode == 'c': w = [Fr(rng.randint(90, 110)) for _ in range(s)]
        else: w = [Fr(rng.choice([1, 2, 3, 50, 100, 200])) for _ in range(s)]
        t = sum(w); p.append([a / t for a in w])
    return p

def interior(p, X): return all(slack(p, x) > 0 for x in X)
