"""Exact sampling check of Theorem AP: random families, random interior points (vertex mixtures, some near a cut);
K0 = argmin slack; for EVERY pair (w,u) [d(w,K0)=1, u antipode of w], check (true first exit over the full
H-description) that w or u is a good apex.  usage: sample_AP.py spec seed nfam npts"""
import sys, random, os
from plib import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); NF = int(sys.argv[3]); NP = int(sys.argv[4])
tot = fail = pairs = 0
for it in range(NF):
    X = random_family(spec, rng, tries=rng.randint(3, 400), bias=(lambda r, s, c: c if r.random() < 0.8 else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    for _ in range(NP):
        # mixture concentrated near the vertices at distance 1 of a random box (small slack)
        K = rng.choice(X); mode = rng.random()
        wts = []
        for v in inst.V:
            if mode < 0.5 and dist(v, K) == 1: wts.append(Fr(rng.randint(50, 100)))
            else: wts.append(Fr(rng.randint(1, 10 if mode < 0.5 else 100)))
        t = sum(wts); p = [sum(wi * (v >> e & 1) for wi, v in zip(wts, inst.V)) / t for e in range(inst.n)]
        if not interior(p, inst): continue
        tot += 1
        s0 = min(slack(p, H, inst) for H in X); K0s = [H for H in X if slack(p, H, inst) == s0]
        for K0 in K0s:
            for w in [v for v in inst.V if dist(v, K0) == 1]:
                for u in inst.V:
                    if u & w: continue
                    pairs += 1
                    if not (true_good(p, w, inst) or true_good(p, u, inst)):
                        fail += 1; print('FAIL', X, K0, w, u, [str(x) for x in p], flush=True)
print(spec, 'points', tot, 'pairs checked', pairs, 'failures', fail, flush=True)
