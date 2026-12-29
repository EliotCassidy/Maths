"""sample.py SEED SECONDS : exact test of the conclusion on real systems with two copies of Y8. It uses none of the rules.
Opposite sides: Y8 and a relabelled Y8 on 0..7. Same side: two copies on 0..7 and 8..15 against a random partition matroid
of rank eight. x is a combination of few common bases, mostly ones that miss chosen facets. Counts targets that are interior
on both copies, those where some base is bad, those with a critical facet (slack < 2s) on both copies, and stops if no base is good."""
import random, sys, time
from itertools import combinations
R = random.Random(int(sys.argv[1])); end = time.time() + float(sys.argv[2])
CH = [frozenset(e for e in range(8) if m >> e & 1) for m in (71, 89, 106, 141, 154, 166, 212, 225)]
Y = [b for b in map(frozenset, combinations(range(8), 4)) if b not in CH]
seen = [0, 0]; crit = [0, 0]; both = [0, 0]; systems = [0, 0]; low = 1.0
while time.time() < end:
    side = R.randrange(2)
    if side == 0:
        p = list(range(8)); R.shuffle(p)
        if R.random() < .5:                                     # near relabelling: few transpositions of an automorphism-free start
            p = list(range(8))
            for _ in range(R.randrange(1, 4)): i, j = R.sample(range(8), 2); p[i], p[j] = p[j], p[i]
        F = CH + [frozenset(p[e] for e in S) for S in CH]; other = {frozenset(p[e] for e in b) for b in Y}; V = [b for b in Y if b in other]; n = 8
    else:
        n = 16; lab = [i % 8 for i in range(16)]; R.shuffle(lab)
        for _ in range(R.randrange(4)): lab[R.randrange(16)] = R.randrange(8)
        if len(set(lab)) < 8: continue
        ok = lambda b: len({lab[e] for e in b}) == len(b)
        A = [b for b in Y if ok(b)]; B = [frozenset(8 + e for e in b) for b in Y]; V = [a | b for a in A for b in B if ok(b) and ok(a | b)]; F = CH + [frozenset(8 + e for e in S) for S in CH]
    if len(V) < 4: continue
    systems[side] += 1; H = {v: [3 - len(v & S) for S in F] for v in V}
    for _ in range(30):
        K = [R.randrange(8), 8 + R.randrange(8)][:R.choice((1, 2, 2))]
        miss = [v for v in V if any(H[v][k] > 1 for k in K)]; tight = [v for v in V if all(H[v][k] == 0 for k in K)]
        pick = [R.choice(miss) for _ in range(R.randrange(1, 5)) if miss] + [R.choice(tight) for _ in range(R.randrange(1, 6)) if tight]
        if len(pick) < 3: continue
        w = [R.randrange(1, 6) for _ in pick]; T = sum(w); x = [sum(a for a, v in zip(w, pick) if e in v) for e in range(n)]
        if not all(0 < z < T for z in x): continue
        d = [3 * T - sum(x[e] for e in S) for S in F]
        if min(d) <= 0: continue
        seen[side] += 1; s = min(min(z, T - z) for z in x); good = 0
        both[side] += min(d[:8]) < 2 * s and min(d[8:]) < 2 * s
        for v in V:                                             # is the first event of height one?
            one = min([x[e] if e in v else T - x[e] for e in range(n)] + [a for a, b in zip(d, H[v]) if b == 1])
            good += all(a >= one * b for a, b in zip(d, H[v]) if b > 1)
        crit[side] += good < len(V); low = min(low, good / len(V)); assert good, (F, V, x, T)
for i, z in enumerate(('opposite sides', 'same side')): print(f'{z}: systems {systems[i]} targets {seen[i]} with bad bases {crit[i]} critical on both copies {both[i]}')
print(f'a good base always exists, least fraction {low:.3f}')
