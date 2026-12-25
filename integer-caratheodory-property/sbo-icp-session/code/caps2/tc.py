"""Type-configurations for abstract Lemma A''' (and B''').
A configuration (x, x', w, u) of M2-bases is determined up to prod Sym(S_j) by, in each block j, the counts of the
12 types  (X in {A,B,Bp,C}) x (V in {w,u,R}),  A = x&x', B = x-x', Bp = x'-x, C = E-(x|x'), R = E-(w|u).
By convexity (averaging over the stabiliser) p may be taken constant on each (block,type) class."""
import itertools
from fractions import Fraction as F
XT = ['A', 'B', 'Bp', 'C']; VT = ['w', 'u', 'R']
TYPES = [(a, b) for a in XT for b in VT]
IDX = {t: i for i, t in enumerate(TYPES)}

def block_types(s, c):
    """all 12-count vectors for one block (s,c) with |x|=|x'|=|w|=|u|=c, total s"""
    out = []
    # choose counts for x-part: A_w,A_u,A_R,B_w,B_u,B_R with sum c ; Bp_*, C_* ...
    def comps(total, k):
        if k == 1:
            yield (total,); return
        for i in range(total + 1):
            for rest in comps(total - i, k - 1): yield (i,) + rest
    for a in range(c + 1):
        b = c - a
        for Av in comps(a, 3):
            for Bv in comps(b, 3):
                for Bpv in comps(b, 3):
                    rest = s - a - 2 * b
                    if rest < 0: continue
                    for Cv in comps(rest, 3):
                        v = Av + Bv + Bpv + Cv
                        nw = v[0] + v[3] + v[6] + v[9]; nu = v[1] + v[4] + v[7] + v[10]
                        if nw == c and nu == c: out.append(v)
    return out

def g(v, x, y): return v[IDX[(x, y)]]

def configs_A(spec):
    """yield tuples of per-block count vectors, up to permutation of identical blocks"""
    per = [block_types(s, c) for s, c in spec]
    # canonical: for equal consecutive blocks, require nondecreasing index
    groups = {}
    for j, b in enumerate(spec): groups.setdefault(b, []).append(j)
    for combo in itertools.product(*[range(len(p)) for p in per]):
        ok = True
        for b, js in groups.items():
            ids = [combo[j] for j in js]
            if ids != sorted(ids): ok = False; break
        if not ok: continue
        cf = tuple(per[j][combo[j]] for j in range(len(spec)))
        delta = sum(g(v, 'B', t) for v in cf for t in VT)
        d = sum(g(v, 'Bp', 'w') + g(v, 'C', 'w') for v in cf)
        dp = sum(g(v, 'B', 'u') + g(v, 'C', 'u') for v in cf)
        if delta < 2 or d < 3 or dp < 3: continue
        if sum(g(v, 'B', 'w') + g(v, 'C', 'w') for v in cf) == 0: continue   # w = x'
        if sum(g(v, 'Bp', 'u') + g(v, 'C', 'u') for v in cf) == 0: continue  # u = x
        yield cf

def mult(spec, cf):
    """number of labelled configurations with x fixed represented by cf (for count comparison)"""
    from math import factorial, comb
    tot = 1
    for (s, c), v in zip(spec, cf):
        # x fixed: choose within x (size c) the A/B split and w/u/R labels; within complement (s-c) the Bp/C and labels
        inx = [g(v, a, t) for a in ('A', 'B') for t in VT]
        outx = [g(v, a, t) for a in ('Bp', 'C') for t in VT]
        m1 = factorial(c)
        for k in inx: m1 //= 1 if k == 0 else 1
        # multinomial
        def multin(lst):
            r = factorial(sum(lst))
            for k in lst: r //= factorial(k)
            return r
        tot *= multin(inx) * multin(outx)
    # identical blocks permutations: count distinct orderings
    from collections import Counter
    groups = {}
    for j, b in enumerate(spec): groups.setdefault(b, []).append(j)
    for b, js in groups.items():
        cnt = Counter(cf[j] for j in js)
        r = factorial(len(js))
        for k in cnt.values(): r //= factorial(k)
        tot *= r
    return tot

def configs_B(spec):
    """B''': types relative to (x, x0): A=x&x0, B=x-x0, Bp=x0-x, C=rest; w = x0-f+g, u&w=0,
    |x^x0|>=4, d_w=|w-x|>=3, d_u=|u-x|>=3, u != x0."""
    per = [block_types(s, c) for s, c in spec]
    groups = {}
    for j, b in enumerate(spec): groups.setdefault(b, []).append(j)
    for combo in itertools.product(*[range(len(p)) for p in per]):
        ok = True
        for b, js in groups.items():
            ids = [combo[j] for j in js]
            if ids != sorted(ids): ok = False; break
        if not ok: continue
        cf = tuple(per[j][combo[j]] for j in range(len(spec)))
        delta = sum(g(v, 'B', t) for v in cf for t in VT)
        if delta < 2: continue
        if sum(g(v, 'B', 'w') + g(v, 'C', 'w') for v in cf) != 1: continue   # |w - x0| = 1
        dw = sum(g(v, 'Bp', 'w') + g(v, 'C', 'w') for v in cf)
        du = sum(g(v, 'Bp', 'u') + g(v, 'C', 'u') for v in cf)
        if dw < 3 or du < 3: continue
        if sum(g(v, 'B', 'u') + g(v, 'C', 'u') for v in cf) == 0: continue  # u = x0
        yield cf
