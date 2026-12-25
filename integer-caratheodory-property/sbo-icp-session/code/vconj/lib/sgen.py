"""Instance generators for the SS-conn falsification search (caps class).
M1: sparse paving, strictly SBO (C++ sbo).  'v8': single-element extensions of Vamos V8 (n=9, certified non-gammoid);
'v8x': iterated extensions of V8 (n=10..12) that stay sparse paving (certified non-gammoid);
'rsp': random sparse paving (n, r), CH family grown with a bias to pairs at distance 2 (|H&H'| = r-2).
M2: SBO.  part/lam/gam/trans (gammoids), 'vam' = relabelled V8-type matroid (non-gammoid), 'rsp' relabelled random
sparse paving SBO, 'dsum' = V8 (+) small uniform (non-gammoid, not paving), and duals of gammoids."""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cert, mops, seeds16, mats
def popc(x): return bin(x).count('1')
def is_sparse_paving(B, n):
    return seeds16.is_paving(B, n) and seeds16.is_paving(mops.dual(B, n), n)
def sparse_from_CH(n, r, CH):
    S = set(CH); return [sum(1 << i for i in c) for c in itertools.combinations(range(n), r) if sum(1 << i for i in c) not in S]
def random_sparse_CH(rng, n, r, k, near=0.7):
    CH = []; allr = [sum(1 << i for i in c) for c in itertools.combinations(range(n), r)]
    tries = 0
    while len(CH) < k and tries < 4000:
        tries += 1
        if CH and rng.random() < near:
            H = rng.choice(CH); els = [i for i in range(n) if H >> i & 1]; out = [i for i in range(n) if not H >> i & 1]
            a = rng.sample(els, 2); b = rng.sample(out, 2); C = H & ~(1 << a[0]) & ~(1 << a[1]) | (1 << b[0]) | (1 << b[1])
        else: C = rng.choice(allr)
        if C in CH: continue
        if all(popc(C & D) <= r - 2 for D in CH): CH.append(C)
    return CH
_V8 = None
def v8():
    global _V8
    if _V8 is None: _V8 = cert.vamos()
    return _V8
def M1_v8(rng):
    n, B, _ = v8()
    for _ in range(200):
        L, E = seeds16.random_extensions(B, n, 1, rng, maxgen=4)[0]
        if is_sparse_paving(E, 9) and mops.sbo(E, 9): return 9, E
    return None
def M1_v8x(rng, n_target):
    n, B, _ = v8()
    for _ in range(100):
        cur = B; m = n; ok = True
        while m < n_target:
            L, E = seeds16.random_extensions(cur, m, 1, rng, maxgen=rng.randint(1, 5))[0]
            if not is_sparse_paving(E, m + 1): ok = False; break
            cur = E; m += 1
        if ok and mops.sbo(cur, m, timeout=300): return m, cur
    return None
def M1_rsp(rng, n, r, k=None):
    for _ in range(50):
        kk = k or rng.randint(3, 12)
        CH = random_sparse_CH(rng, n, r, kk)
        B = sparse_from_CH(n, r, CH)
        if mops.sbo(B, n, timeout=300): return n, B
    return None
def rand_perm(rng, n): p = list(range(n)); rng.shuffle(p); return p
def M2_of(rng, n, r, kind, M1pool=None):
    if kind == 'part':
        k = rng.randint(2, min(5, r)); perm = rand_perm(rng, n); cuts = sorted(rng.sample(range(1, n), k - 1)); bl = []; prev = 0
        for c in cuts + [n]: bl.append(perm[prev:c]); prev = c
        caps = [0] * k
        for _ in range(r):
            js = [i for i in range(k) if caps[i] < len(bl[i])]; caps[rng.choice(js)] += 1
        return mats.partition(bl, caps, n)
    if kind == 'lam':
        for _ in range(50):
            B = mats.laminar(mats.random_laminar(rng, n), n)
            if B and popc(B[0]) == r: return B
        return None
    if kind == 'gam':
        for _ in range(50):
            B = mats.gammoid(rng, n, r, rng.randint(0, 3), rng.uniform(0.25, 0.6))
            if B and popc(B[0]) == r: return B
        return None
    if kind == 'cogam':
        for _ in range(50):
            B = mats.gammoid(rng, n, n - r, rng.randint(0, 3), rng.uniform(0.25, 0.6))
            if B and popc(B[0]) == n - r: return mops.dual(B, n)
        return None
    if kind == 'trans':
        for _ in range(50):
            sets = [sum(1 << e for e in range(n) if rng.random() < rng.uniform(0.3, 0.7)) | (1 << rng.randrange(n)) for _ in range(r)]
            B = mats.transversal(sets, n)
            if B and popc(B[0]) == r: return B
        return None
    if kind == 'vam' and n == 9 and r == 4:
        x = M1_v8(rng)
        return mops.relabel(x[1], rand_perm(rng, 9)) if x else None
    if kind == 'dsum':   # V8 (+) U(a, b) with 8 + b = n, 4 + a = r : certified non-gammoid, not paving
        b = n - 8; a = r - 4
        if b < 0 or a < 0 or a > b: return None
        n8, B8, _ = v8(); U = [sum(1 << i for i in c) for c in itertools.combinations(range(b), a)] if b else [0]
        B = mats.direct_sum(B8, 8, U, b) if b else B8
        return mops.relabel(B, rand_perm(rng, n))
    if kind == 'rsp':
        x = M1_rsp(rng, n, r)
        return mops.relabel(x[1], rand_perm(rng, n)) if x else None
    return None
def face(rng, B2, n):
    w = [rng.randint(0, 2) for _ in range(n)]
    val = lambda b: sum(w[j] for j in range(n) if b >> j & 1)
    best = max(val(b) for b in B2); return [b for b in B2 if val(b) == best]
