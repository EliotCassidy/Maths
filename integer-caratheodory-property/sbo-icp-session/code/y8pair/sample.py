"""sample.py SEED SECONDS : exact test of the conclusion on real systems. N1 = Y8 + X8 (or X7, or Y8 alone),
N2 = random partition matroid. x is a combination of few common bases, mostly ones that miss a chosen circuit-hyperplane
or line. Counts targets and those where a facet of each node is critical, and stops if no common base is good."""
import random, sys, time
from itertools import combinations
R = random.Random(int(sys.argv[1])); end = time.time() + float(sys.argv[2])
CH = [frozenset(map(int, w)) for w in '0126 0346 1356 0237 1347 1257 2467 0567'.split()]
L = {'X7': '015 026 136 456 127 047 357', 'X8': '014 025 135 126 346 037 247 567'}
Y = [frozenset(c) for c in combinations(range(8), 4) if frozenset(c) not in CH]
seen = crit = both = 0; low = 1.0
while time.time() < end:
    kind = R.choice(['X7', 'X8', 'X8', None]); n = 16 if kind else 8; r = 7 if kind else 4
    lines = [frozenset(int(c) + 8 for c in w) for w in L[kind].split()] if kind else []
    second = [frozenset(c) for c in combinations(range(8, 16), 3) if frozenset(c) not in lines] if kind else [frozenset()]
    lab = [i % r for i in range(n)]; R.shuffle(lab)
    for _ in range(R.randrange(4)): lab[R.randrange(n)] = R.randrange(r)
    if len(set(lab)) < r: continue
    ok = lambda b: len({lab[e] for e in b}) == len(b)
    V = [a | b for a in filter(ok, Y) for b in second if ok(a | b)]
    if len(V) < 4: continue
    facets = [(K, 3) for K in CH] + [(l, 2) for l in lines]
    for _ in range(40):
        H, l = R.choice(CH), R.choice(lines) if lines else frozenset()
        miss = [v for v in V if len(v & H) <= 1 or (l and not v & l)]; tight = [v for v in V if len(v & H) >= 3 and (not l or len(v & l) >= 1)]
        pick = [R.choice(miss) for _ in range(R.randrange(1, 4)) if miss] + [R.choice(tight) for _ in range(R.randrange(2, 7)) if tight]
        if len(pick) < 3: continue
        w = [R.randrange(1, 6) for _ in pick]; T = sum(w); x = [sum(a for a, v in zip(w, pick) if e in v) for e in range(n)]
        if not all(0 < z < T for z in x): continue
        d = {F: k * T - sum(x[e] for e in F) for F, k in facets}
        if min(d.values()) <= 0: continue
        seen += 1; s = min(min(z, T - z) for z in x)
        c1 = any(d[K] < 2 * s or (d[K] < 3 * s and frozenset(range(8)) - K in Y) for K in CH); c2 = any(d[m] < 2 * s for m in lines)
        crit += c1 or c2; both += c1 and c2; good = 0
        for v in V:                                                 # first event of height one, by cross multiplication
            one = min([x[e] if e in v else T - x[e] for e in range(n)] + [d[F] for F, k in facets if k - len(v & F) == 1])
            good += all(d[F] >= one * (k - len(v & F)) for F, k in facets if k - len(v & F) >= 2)
        low = min(low, good / len(V)); assert good, (kind, lab, x, T)
print(f'targets {seen} critical {crit} both nodes critical {both}, a good base always exists, least fraction of good bases {low:.3f}')
