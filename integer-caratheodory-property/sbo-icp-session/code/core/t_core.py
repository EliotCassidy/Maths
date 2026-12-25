"""Exact Lemma-SS evaluation (bridge ev.evaluate: z3 per split group + greedy maxsim) on pairs (M1, M2) where M1 is a
CERTIFIED non-gammoid SBO matroid (contains V8 as a minor) and M2 is SBO of various types.
usage: t_core.py count seed dmin dmax vmax kind   kind in {part, lam, gam, vam, mix}"""
import sys, random, json, time, signal, os, itertools, subprocess
import numpy as np
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, ev, mats
def popc(x): return bin(x).count('1')
def dimV(C, n):
    V = np.array([[(x >> j) & 1 for j in range(n)] for x in C]); return int(np.linalg.matrix_rank(V[1:] - V[0]))
class TO(Exception): pass
def handler(s, f): raise TO()
signal.signal(signal.SIGALRM, handler)
def pool9(rng, k=120):
    n, B, CH = cert.vamos()
    return [E for L, E in seeds16.random_extensions(B, n, k, rng, maxgen=3) if mops.sbo(E, 9)]
def rand_partition(rng, n, r):
    while True:
        k = rng.randint(2, 4); perm = list(range(n)); rng.shuffle(perm)
        cuts = sorted(rng.sample(range(1, n), k - 1)); blocks = []; prev = 0
        for c in cuts + [n]: blocks.append(perm[prev:c]); prev = c
        # random capacities summing to r
        caps = [0] * k
        for _ in range(r):
            j = rng.choice([i for i in range(k) if caps[i] < len(blocks[i])]); caps[j] += 1
        return mats.partition(blocks, caps, n), (blocks, caps)
def rand_M2(rng, n, r, kind, P):
    if kind == 'mix': kind = rng.choice(['part', 'lam', 'gam', 'vam'])
    if kind == 'part': B, info = rand_partition(rng, n, r); return B, 'part%s' % (info,)
    if kind == 'lam':
        for _ in range(50):
            fam = mats.random_laminar(rng, n); B = mats.laminar(fam, n)
            if B and popc(B[0]) == r: return B, 'lam'
        return None, None
    if kind == 'gam':
        for _ in range(50):
            B = mats.gammoid(rng, n, r, rng.randint(0, 3), rng.uniform(0.2, 0.5))
            if B and popc(B[0]) == r: return B, 'gam'
        return None, None
    if kind == 'vam':
        E = rng.choice(P); perm = list(range(n)); rng.shuffle(perm); return mops.relabel(E, perm), 'vam'
if __name__ == '__main__':
    cnt, seed, dmin, dmax, vmax, kind = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    tmo_inst = int(sys.argv[7]) if len(sys.argv) > 7 else 900
    rng = random.Random(seed); P = pool9(rng); n = 9; done = 0; tries = 0
    while done < cnt and tries < 200000:
        tries += 1
        M1 = rng.choice(P); r = popc(M1[0])
        M2, lab = rand_M2(rng, n, r, kind, P)
        if not M2: continue
        C = sorted(set(M1) & set(M2))
        if len(C) < 8 or len(C) > vmax: continue
        d = dimV(C, n)
        if d < dmin or d > dmax: continue
        if not mops.sbo(M2, n): continue
        done += 1
        t0 = time.time(); signal.alarm(tmo_inst)
        try:
            res = ev.evaluate(n, M1, M2, tmo=120)
            signal.alarm(0)
        except TO:
            subprocess.run(['pkill', '-P', str(os.getpid())]); res = dict(status='timeout')
        out = {k: res.get(k) for k in ('nV', 'd', 'ngroups', 'nfail', 'maxsim', 'maxsim_x', 'badjoins', 'joins', 'time', 'status', 'SSFAIL')}
        out.update(kind=lab, B1=M1, B2=M2, dV=d)
        print(json.dumps(out), flush=True)
