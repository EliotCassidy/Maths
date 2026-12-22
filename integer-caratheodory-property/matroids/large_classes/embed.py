"""embed.py seconds seed [tri]: random concrete pairs and targets, with 13 to 16 elements in R and classes of 2 to 5.

The matroids have rank three, no M(K4), and pairwise non-parallel special elements. With "tri", one side often has most
of R in two classes, which with a special element span the plane, and targets are concentrated on such triangles.

For each target:
* split off every flat attaining its bound, as in the reduction, after checking that it is an equality on every
  common base; if one is not, test the relaxation with the normalization conditions switched off;
* check the lemma on critical lines;
* on a side with at most two critical lines, compute the regions, the canonical labels and the blocked weights
  directly from the matroids, fix them in the relaxation without the failure condition, and check satisfiability;
* on a side with three critical lines, fix the weights of the coarse groups, check satisfiability, and check for each
  element of R and each named element that a base blocked in the matroid is blocked in the relaxation, and the same
  for the pair (e0, e1).
"""
import sys, random, itertools as I, time
from z3 import *
from relax import build
from fractions import Fraction as Q

secs, seed = float(sys.argv[1]), int(sys.argv[2]); TRI = 'tri' in sys.argv[3:]; rnd = random.Random(seed); t0 = time.time()

def k4(lines, new):
    for b, c, d in I.combinations([l for l in lines if l != new], 3):
        quad = (new, b, c, d); pts = [u & v for u, v in I.combinations(quad, 2)]
        if all(len(p) == 1 for p in pts) and len(frozenset().union(*pts)) == 6: return True
    return False

def side(q, p, tri=False):
    """rank-three matroid on R = 0..q-1 and specials q..q+p-1: classes and lines (sets of classes) with at least 3 classes;
    tri: most of R in two classes, which with the first special element span the plane"""
    if tri:
        cl = [None] * (q + p)
        for z in range(p): cl[q + z] = z
        nxt = p + 2
        for u in range(q):
            x = rnd.random()
            if x < 0.85: cl[u] = p + (u % 2 if rnd.random() < 0.5 else rnd.randrange(2))
            else: cl[u] = nxt if rnd.random() < 0.6 else rnd.randrange(p + 2, nxt + 1); nxt = max(nxt, cl[u] + 1)
        cl[0], cl[1] = p, p + 1
        used = sorted(set(cl)); cl = [used.index(c) for c in cl]; m = len(used)
        X, Y = used.index(p), used.index(p + 1)
        L = []
        for _ in range(rnd.choice((3, 10, 30))):
            l = frozenset(rnd.sample(range(m), min(m - 1, rnd.choice((3, 3, 4, 5)))))
            if {0, X, Y} <= l or any(len(l & u) > 1 for u in L) or k4(L + [l], l): continue
            L.append(l)
        return cl, L
    ncl = rnd.randint(p + 3, q + p) if rnd.random() < 0.5 else p + rnd.randint(3, 5); cl = [None] * (q + p)
    for z in range(p): cl[q + z] = z
    order = rnd.sample(range(q), q)
    for i, r in enumerate(order): cl[r] = p + i if p + i < ncl else rnd.randrange(ncl)
    used = sorted(set(cl)); cl = [used.index(c) for c in cl]; m = len(used)
    L = []
    for _ in range(rnd.choice((3, 10, 30, 80))):
        l = frozenset(rnd.sample(range(m), min(m - 1, rnd.choice((3, 3, 4, 5, 6)))))
        if any(len(l & u) > 1 for u in L) or k4(L + [l], l): continue
        L.append(l)
    return cl, L

def normalize(cl, L, n, wt, bases):
    """Split off flats attaining their bound (weight 1 for a class, 2 for a line, with k = 1). Returns the new
    (cl, L), or None if such a flat is not an equality on every common base (bases: the triples on this side)."""
    while True:
        m = max(cl) + 1
        classes = [frozenset(e for e in range(n) if cl[e] == c) for c in range(m)]
        F = lines_of(cl, L, n); found = None
        for C in classes:
            if C and sum(wt[e] for e in C) == 1 and rank(cl, L, [e for e in range(n) if e not in C]) == 3: found = ('c', C); break
        if not found:
            for f in F:
                rest = [e for e in range(n) if e not in f]
                if sum(wt[e] for e in f) == 2 and len({cl[e] for e in rest}) > 1: found = ('l', f); break
        if not found: return cl, L
        kind, f = found
        if any(len(set(b) & f) != (1 if kind == 'c' else 2) for b in bases): return None
        if kind == 'c':     # N|C + N/C: elements on one line through C become parallel, the rest is one line
            c0 = cl[next(iter(f))]; new = {}; ncl = [None] * n
            for e in range(n):
                if e in f: ncl[e] = 0; continue
                g = next(g for g in F if e in g and f <= g)
                ncl[e] = new.setdefault(g, len(new) + 1)
            others = frozenset(range(1, len(new) + 1))
            cl, L = ncl, ([others] if len(others) >= 3 else [])
        else:               # N|L + N/L: everything off the line becomes one class
            inside = sorted({cl[e] for e in f}); ncl = [None] * n
            for e in range(n): ncl[e] = inside.index(cl[e]) if e in f else len(inside)
            cl, L = ncl, ([frozenset(range(len(inside)))] if len(inside) >= 3 else [])

def rank(cl, L, T):
    c = {cl[e] for e in T}
    if len(c) < 3: return len(c)
    return 2 if any(c <= l for l in L) else 3

def lines_of(cl, L, n):
    """all rank-two flats, as element sets"""
    m = max(cl) + 1; F = []
    for l in L: F.append(frozenset(e for e in range(n) if cl[e] in l))
    for u, v in I.combinations(range(m), 2):
        if not any(u in l and v in l for l in L): F.append(frozenset(e for e in range(n) if cl[e] in (u, v)))
    return F

stats = {'targets': 0, 'tested': 0, 'lines': {}}
while time.time() - t0 < secs:
    q = rnd.randint(13, 16); p = [rnd.randint(2, 5), rnd.randint(2, 5)]
    # side 0: N_1 on R + A_2 (elements q..q+p0-1), side 1: N_2 on R + A_1
    ts = rnd.randrange(3) if TRI else 2
    N = [side(q, p[0], ts == 0), side(q, p[1], ts == 1)]
    C = [(r, s, z, y) for r, s in I.combinations(range(q), 2) for z in range(p[0]) for y in range(p[1])
         if rank(*N[0], (r, s, q + z)) == 3 and rank(*N[1], (r, s, q + y)) == 3]
    if not C or len({e for c in C for e in c[:2]}) < q: continue
    for _ in range(10):
        # target: a few heavy common bases plus a light cover of R
        w = [Q(0)] * q; h = [[Q(0)] * p[0], [Q(0)] * p[1]]; k = Q(0); big = rnd.choice((1, 4, 20, 100))
        # heavy bases with two elements on each of a few chosen lines, to create critical lines
        sides_el = lambda c, sd: {c[0], c[1], q + c[2 + sd]}
        FL = [(sd, f) for sd in (0, 1) for f in lines_of(N[sd][0], N[sd][1], q + p[sd]) if len(f) >= 2]
        cand = C
        for _t in range(rnd.choice((0, 1, 2, 2, 3, 3))):
            sd_, f_ = rnd.choice(FL); c2 = [c for c in cand if len(sides_el(c, sd_) & f_) == 2]
            if c2: cand = c2
        if TRI and rnd.random() < 0.7:   # concentrate on a triangle of one side: three fixed classes
            sd_ = rnd.randrange(2); c0 = rnd.choice(C); cls = N[sd_][0]
            tri_cl = {cls[c0[0]], cls[c0[1]], cls[q + c0[2 + sd_]]}
            cand = [c for c in C if {cls[c[0]], cls[c[1]], cls[q + c[2 + sd_]]} == tri_cl] or cand
            B = [(c, rnd.randint(1, big)) for c in rnd.sample(cand, min(len(cand), rnd.randint(1, 8)))]
        else:
            B = [(c, rnd.randint(1, big)) for c in rnd.sample(cand, min(len(cand), rnd.randint(1, 3)))]
        miss = set(range(q)) - {e for c, _ in B for e in c[:2]}
        while miss:
            e = rnd.choice(sorted(miss)); cc = [c for c in cand if e in c[:2]] or [c for c in C if e in c[:2]]; c = rnd.choice(cc); B.append((c, 1)); miss -= set(c[:2])
        for sd_ in (0, 1):   # every special element gets positive weight, as at a failing target
            for z in range(p[sd_]):
                if not any(c[2 + sd_] == z for c, _ in B):
                    cc = [c for c in cand if c[2 + sd_] == z] or [c for c in C if c[2 + sd_] == z]
                    if cc: B.append((rnd.choice(cc), 1))
        if any(not any(c[2 + sd_] == z for c, _ in B) for sd_ in (0, 1) for z in range(p[sd_])): continue
        for (r, s, z, y), mult in B: w[r] += mult; w[s] += mult; h[0][z] += mult; h[1][y] += mult; k += mult
        wn = [x / k for x in w]; hn = [[x / k for x in hh] for hh in h]
        order = sorted(range(q), key=lambda e: wn[e]); e01 = order[:2]; a0, a1 = wn[e01[0]], wn[e01[1]]
        stats['targets'] += 1
        N0 = N; Nn = []
        for sd_ in (0, 1):
            Nn.append(normalize(N[sd_][0], N[sd_][1], q + p[sd_], wn + hn[sd_], [(c[0], c[1], q + c[2 + sd_]) for c in C]))
        if None in Nn:
            stats['tight flat not forced'] = stats.get('tight flat not forced', 0) + 1
            import relax; relax.NORMAL = False
        else:
            if Nn != list(N): stats['normalized'] = stats.get('normalized', 0) + 1
            N = Nn
            import relax; relax.NORMAL = True
        spec = []; data = []
        for sd in (0, 1):
            cl, L = N[sd]; n = q + p[sd]; wt = wn + hn[sd]
            F = lines_of(cl, L, n); Wf = lambda f: sum(wt[e] for e in f)
            crit = [f for f in F if Wf(f) > 2 - 2 * a1]
            stats['lines'][len(crit)] = stats['lines'].get(len(crit), 0) + 1
            assert len(crit) <= 3, ('more than three critical lines', crit)
            for f, g in I.combinations(crit, 2): assert len({cl[e] for e in f & g}) == 1, 'critical lines not meeting in a class'
            for f, g, u in I.combinations(crit, 3): assert not (f & g & u), 'three concurrent critical lines'
            inc = [tuple(j for j, f in enumerate(crit) if e01[e] in f) for e in (0, 1)]
            par = int(cl[e01[0]] == cl[e01[1]])
            spec.append((len(crit), inc[0], inc[1], par))
            # canonical labels through e: lines through e holding Z_J for collinear Z_J, ordered by special weight
            labels = []
            for e in (0, 1):
                ee = e01[e]; missj = [j for j in range(len(crit)) if j not in inc[e]]
                lines_e = {}
                for r_ in range(len(missj) + 1):
                    for J in I.combinations(missj, r_):
                        Z = [q + z for z in range(p[sd]) if all(q + z in crit[j] for j in J) and cl[q + z] != cl[ee]]
                        if not Z: continue
                        ls = {next(f for f in F if ee in f and zz in f) for zz in Z}
                        if len(ls) == 1: lines_e[ls.pop()] = None
                Ls = sorted(lines_e, key=lambda f: -sum(wt[zz] for zz in f if zz >= q))
                def lab(u, ee=ee, Ls=Ls):
                    if cl[u] == cl[ee]: return 'P'
                    f = next(f for f in F if ee in f and u in f)
                    return Ls.index(f) if f in Ls else 'O'
                labels.append(lab)
            reg = lambda u: (sum(1 << j for j, f in enumerate(crit) if u in f), labels[0](u), labels[1](u))
            X = {}; Yr = {}
            for u in range(q):
                if u not in e01: X[reg(u)] = X.get(reg(u), 0) + wt[u]
            for u in range(q, n): Yr[reg(u)] = Yr.get(reg(u), 0) + wt[u]
            # direct blocked computation: z special, {e,s,z} independent, every line heavier than 2-2a_e misses none of e,s,z
            def blocked(ee, s, sd=sd, cl=cl, L=L, F=F, wt=wt, n=n):
                th = 2 - 2 * wt[ee]
                for z in range(q, n):
                    if rank(cl, L, (ee, s, z)) < 3: continue
                    if all(Wf(f) <= th or f & {ee, s, z} for f in F): return False
                return True
            pat = [0] * 4
            for u in range(q):
                if u in e01: continue
                pat[int(blocked(e01[0], u)) + 2 * int(blocked(e01[1], u))] += wt[u]
            tri = None
            if len(crit) == 3:
                stats['tri'] = stats.get('tri', 0) + 1
                atv = lambda u: next((i for i in range(3) if all(u in crit[j] for j in range(3) if j != i)), None)
                at = [atv(e01[e]) for e in (0, 1)]
                parn = cl[e01[0]] == cl[e01[1]]
                def group(u):
                    if atv(u) is not None: return ('V', atv(u))
                    for e in (0, 1):
                        if cl[u] == cl[e01[e]]: return ('pe', 0 if parn else e)
                    on = [j for j in range(3) if u in crit[j]]
                    return ('L', on[0]) if on else ('O', None)
                G = {}; elem = []
                for u in range(q):
                    if u in e01: continue
                    G[('R',) + group(u)] = G.get(('R',) + group(u), 0) + wt[u]
                    elem.append((group(u), blocked(e01[0], u), blocked(e01[1], u)))
                for u in range(q, n): G[('S',) + group(u)] = G.get(('S',) + group(u), 0) + wt[u]
                tri = (G, elem)
            data.append((X, Yr, labels[0](e01[1]), labels[1](e01[0]), pat, blocked(e01[0], e01[1]), tri))
        stats['tested'] += 1
        S, a, out = build(spec, q, fail=False)
        S.add(a[0] == RealVal(str(a0)), a[1] == RealVal(str(a1)))
        for o, (X, Yr, l01, l10, pat, pb, tri) in zip(out, data):
            if tri is not None:
                G, elem = tri; T = o['tri']
                val = lambda key: RealVal(str(G.get(key, 0)))
                for i in range(3):
                    S.add(T['r'][i] == val(('R', 'V', i)), T['sw'][i] == val(('S', 'V', i)),
                          T['rR'][i] == val(('R', 'L', i)), T['rS'][i] == val(('S', 'L', i)))
                S.add(T['offR'] == val(('R', 'O', None)), T['offS'] == val(('S', 'O', None)))
                for e in (0, 1):
                    S.add(T['pe'][e] == val(('R', 'pe', e)), T['pz'][e] == val(('S', 'pe', e)))
                continue
            for kk, v in o['x'].items(): S.add(v == RealVal(str(X.get(kk, 0))))
            for kk, v in o['y'].items(): S.add(v == RealVal(str(Yr.get(kk, 0))))
            for kk in list(X) + list(Yr): assert kk in o['x'], ('region outside the model', kk)
            S.add(o['lab'][0][l01], o['lab'][1][l10])
            S.add(*[o['p'][m] == RealVal(str(pat[m])) for m in range(4)], o['pair'] == bool(pb))
        r = S.check()
        if r != sat:
            print('MODEL REJECTS', seed, spec, q, p, N, w, h, r, flush=True); sys.exit(1)
        m = S.model()
        for o, d in zip(out, data):
            if d[6] is None: continue
            gb = {name: (is_true(m.eval(b0, model_completion=True)), is_true(m.eval(b1, model_completion=True))) for name, w_, b0, b1 in o['tri']['groups']}
            for g, r0, r1 in d[6][1]:
                key = g if g[0] != 'pe' else ('pe', g[1])
                if (r0 and not gb[key][0]) or (r1 and not gb[key][1]):
                    print('TRI SIDE PASSES A BLOCKED BASE', seed, spec, g, r0, r1, gb[key], q, p, N, w, h, flush=True); sys.exit(1)
            if d[5] and not is_true(m.eval(o['pair'], model_completion=True)):
                print('TRI SIDE PASSES THE BLOCKED PAIR', seed, spec, q, p, N, w, h, flush=True); sys.exit(1)
            stats['tri checked'] = stats.get('tri checked', 0) + 1
        N = N0
print('seed', seed, stats, flush=True)
