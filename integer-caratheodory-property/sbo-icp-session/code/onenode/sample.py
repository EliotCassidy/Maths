"""sample.py TYPES SEED SECONDS : exact test of the conclusion on real systems, using none of the exchange rules.
N1 = a listed matroid of rank four on 0..8, alone or with three blocks {9,10}, {11,12}, {13,14}. N2 = random partition
matroid. x is a combination of few common bases, mostly ones that miss chosen facets. Counts targets that are interior
on the nine-point node, those with a critical facet, and stops if no common base is good."""
import random, sys, time
from itertools import combinations
types = open(sys.argv[1]).read().split(); R = random.Random(int(sys.argv[2])); end = time.time() + float(sys.argv[3])
fours = sorted((frozenset(c) for c in combinations(range(9), 4)), key=lambda c: sum(1 << e for e in c)); E = frozenset(range(9))
def facets(B):
    rk = {}
    for k in range(10):
        for S in map(frozenset, combinations(range(9), k)): rk[S] = max(len(b & S) for b in B)
    def connected(S, base): return all(rk[T | base] + rk[(S - T) | base] > rk[S | base] + rk[base]
                                       for k in range(1, len(S) // 2 + 1) for T in map(frozenset, combinations(S, k)))
    return [(S, rk[S]) for S in rk if 1 < len(S) < 8 and rk[S] < 4 and connected(S, frozenset()) and connected(E - S, S)]
seen = crit = systems = used = 0; low = 1.0
while time.time() < end:
    B = [b for b, c in zip(fours, R.choice(types)) if c == '1']; F = facets(B); used += 1
    for _ in range(12):
        big = R.random() < .6; n, r = (15, 7) if big else (9, 4)
        lab = [i % r for i in range(n)]; R.shuffle(lab)
        for _ in range(R.randrange(4)): lab[R.randrange(n)] = R.randrange(r)
        if len(set(lab)) < r: continue
        ok = lambda b: len({lab[e] for e in b}) == len(b)
        rest = [frozenset((9 + a, 11 + b, 13 + c)) for a in (0, 1) for b in (0, 1) for c in (0, 1)] if big else [frozenset()]
        V = [a | b for a in filter(ok, B) for b in rest if ok(a | b)]
        if len(V) < 4: continue
        systems += 1
        for _ in range(30):
            K = R.sample(F, min(len(F), R.randrange(1, 3)))
            miss = [v for v in V if any(k - len(v & S) > 1 for S, k in K)]; tight = [v for v in V if all(k == len(v & S) for S, k in K)]
            pick = [R.choice(miss) for _ in range(R.randrange(1, 5)) if miss] + [R.choice(tight) for _ in range(R.randrange(1, 6)) if tight]
            if len(pick) < 3: continue
            w = [R.randrange(1, 6) for _ in pick]; T = sum(w); x = [sum(a for a, v in zip(w, pick) if e in v) for e in range(n)]
            if not all(0 < z < T for z in x): continue
            d = [k * T - sum(x[e] for e in S) for S, k in F]
            if min(d, default=1) <= 0: continue
            seen += 1; s = min(min(z, T - z) for z in x); good = bad = 0
            for v in V:                                             # is the first event of height one?
                h = [k - len(v & S) for S, k in F]; one = min([x[e] if e in v else T - x[e] for e in range(n)] + [a for a, b in zip(d, h) if b == 1])
                if all(a >= one * b for a, b in zip(d, h) if b > 1): good += 1
                else: bad += 1
            crit += bad > 0; low = min(low, good / len(V)); assert good, (B, lab, x, T)
print(f'matroids {used} systems {systems} targets {seen} with bad bases {crit}, a good base always exists, least fraction {low:.3f}')
