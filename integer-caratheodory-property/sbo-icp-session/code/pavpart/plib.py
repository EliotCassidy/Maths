"""pavpart library: M1 paving of rank r given by its relevant big hyperplanes (bitmasks), M2 = sum U(c_j,S_j).
Q = prod Delta(c_j,S_j) cap {y(E-H) >= 1 : H in X}.  Exact (Fractions / z3)."""
import itertools, random, subprocess, os
from fractions import Fraction as Fr
import z3
HERE = os.path.dirname(os.path.abspath(__file__))
pc = lambda x: bin(x).count('1')

class Inst:
    def __init__(self, spec, X, extra=()):
        self.spec = spec  # list of (s,c)
        self.blocks = []; n = 0
        for s, c in spec:
            self.blocks.append(sum(1 << i for i in range(n, n + s))); n += s
        self.n = n; self.r = sum(c for s, c in spec)
        self.X = list(X); self.extra = list(extra)   # extra: irrelevant big hyperplanes (matroid only)
        self.E = (1 << n) - 1
        self.M2B = [sum(sum(1 << i for i in comb) for comb in t) for t in itertools.product(
            *[itertools.combinations([i for i in range(self.n) if b >> i & 1], c) for b, (s, c) in zip(self.blocks, spec)])]
        self.V = [v for v in self.M2B if not any(v & h == v for h in self.X)]
    def fulldim(self):
        # affine rank of V vs dim of prod Delta = sum(s_j - 1) (for 0<c<s)
        import numpy as np
        if len(self.V) < 2: return False
        A = [[(v >> i & 1) - (self.V[0] >> i & 1) for i in range(self.n)] for v in self.V[1:]]
        rk = np.linalg.matrix_rank(np.array(A, dtype=float))
        return rk == sum(s - 1 for s, c in self.spec if 0 < c < s)
    def bases(self):
        hyps = self.X + self.extra
        out = []
        for S in itertools.combinations(range(self.n), self.r):
            s = sum(1 << i for i in S)
            if not any(s & h == s for h in hyps): out.append(s)
        return out
    def sbo(self):
        B = self.bases()
        inp = "%d %d\n" % (self.n, len(B)) + " ".join(map(str, B)) + "\n"
        return subprocess.run([os.path.join(HERE, 'sbo')], input=inp, capture_output=True, text=True).stdout.strip()

def compat(H, G, r): return pc(H & G) <= r - 2

def random_family(spec, rng, tries=40, maxextra=None, bias=None):
    """random relevant big hyperplanes: H = union T_j, c_j<=|T_j|<=s_j, |H|>=r, H != E; pairwise |H&G|<=r-2."""
    tmp = Inst(spec, [])
    r = tmp.r; X = []
    for _ in range(tries):
        H = 0
        for b, (s, c) in zip(tmp.blocks, spec):
            el = [i for i in range(tmp.n) if b >> i & 1]
            lo = c; hi = s
            if bias is None:
                k = rng.choice([lo] * 4 + [lo + 1] * 2 + list(range(lo, hi + 1)))
            else:
                k = bias(rng, s, c)
            k = min(max(k, lo), hi)
            H |= sum(1 << i for i in rng.sample(el, k))
        if pc(H) < r or H == tmp.E: continue
        if H in X: continue
        if all(compat(H, G, r) for G in X): X.append(H)
    return X

# ---------------- exact numerics ----------------
def slack(p, H, inst): return sum(p[e] for e in range(inst.n) if not H >> e & 1) - 1
def mv(p, v, inst):
    return min([p[e] for e in range(inst.n) if v >> e & 1] + [1 - p[e] for e in range(inst.n) if not v >> e & 1])
def dist(v, H): return pc(v & ~H)
def interior(p, inst):
    if not all(0 < x < 1 for x in p): return False
    for b, (s, c) in zip(inst.blocks, inst.spec):
        if sum(p[e] for e in range(inst.n) if b >> e & 1) != c: return False
    return all(slack(p, H, inst) > 0 for H in inst.X)
def captured_by(p, v, inst):
    m = mv(p, v, inst)
    return [H for H in inst.X if dist(v, H) >= 3 and slack(p, H, inst) < (dist(v, H) - 1) * m]
def true_good(p, v, inst):
    """first exit over full H-description: good iff the min ratio is attained by some lattice-distance-1 facet"""
    best = None; dset = set()
    def upd(ratio, D):
        nonlocal best, dset
        if best is None or ratio < best: best = ratio; dset = {D}
        elif ratio == best: dset.add(D)
    for e in range(inst.n):
        if v >> e & 1: upd(p[e], 1)
        else: upd(1 - p[e], 1)
    for H in inst.X:
        D = dist(v, H) - 1
        if D >= 1: upd(slack(p, H, inst) / D, D)
    return 1 in dset

def rand_p(inst, rng, mode='u'):
    """random interior-ish point: random weights per block scaled to capacity (may fail interior check)"""
    p = [None] * inst.n
    for b, (s, c) in zip(inst.blocks, inst.spec):
        el = [i for i in range(inst.n) if b >> i & 1]
        # random point of hypersimplex: convex combination of random M2 bases restricted
        for _ in range(100):
            if mode == 'u': w = [Fr(rng.randint(1, 100)) for _ in el]
            else: w = [Fr(rng.choice([1, 2, 3, 50, 100, 200])) for _ in el]
            t = sum(w); q = [c * a / t for a in w]
            if all(x < 1 for x in q): break
        else:
            q = [Fr(c, s)] * s
        for e, x in zip(el, q): p[e] = x
    return p

def rand_interior(inst, rng, k=6):
    """random convex combination of vertices (strictly interior if positive weights on a spanning set)"""
    w = [Fr(rng.randint(1, 30)) for _ in inst.V]
    t = sum(w)
    return [sum(wi * (v >> e & 1) for wi, v in zip(w, inst.V)) / t for e in range(inst.n)]

# ---------------- z3 ----------------
def zvars(inst): return [z3.Real('p%d' % e) for e in range(inst.n)]
def zslack(P, H, inst): return z3.Sum([P[e] for e in range(inst.n) if not H >> e & 1]) - 1
def zinterior(P, inst):
    c = []
    for b, (s, cap) in zip(inst.blocks, inst.spec):
        el = [e for e in range(inst.n) if b >> e & 1]
        c.append(z3.Sum([P[e] for e in el]) == cap)
        c += [z3.And(P[e] > 0, P[e] < 1) for e in el]
    c += [zslack(P, H, inst) > 0 for H in inst.X]
    return c
def zterms(P, v, inst):
    return [P[e] for e in range(inst.n) if v >> e & 1] + [1 - P[e] for e in range(inst.n) if not v >> e & 1]
def zweakcapt(P, v, inst):
    T = zterms(P, v, inst); dis = []
    for H in inst.X:
        d = dist(v, H)
        if d >= 3: dis.append(z3.And([zslack(P, H, inst) < (d - 1) * t for t in T]))
    return z3.Or(dis) if dis else z3.BoolVal(False)
def zstrongbad(P, v, inst):
    """v is a bad apex: some far facet strictly before every distance-1 facet (incl. d=2 cuts)"""
    T = zterms(P, v, inst)
    near = [zslack(P, H, inst) for H in inst.X if dist(v, H) == 2]
    dis = []
    for H in inst.X:
        d = dist(v, H)
        if d >= 3:
            sH = zslack(P, H, inst)
            dis.append(z3.And([sH < (d - 1) * t for t in T + near]))
    return z3.Or(dis) if dis else z3.BoolVal(False)
def getp(md, P): return [Fr(str(md.eval(c, model_completion=True).as_fraction())) for c in P]
def py_query(inst, strong=False, timeout=None, extra=None):
    P = zvars(inst); s = z3.Solver()
    if timeout: s.set('timeout', timeout)
    s.add(zinterior(P, inst))
    for v in inst.V: s.add(zstrongbad(P, v, inst) if strong else zweakcapt(P, v, inst))
    if extra: s.add(extra(P))
    r = s.check()
    return str(r), (getp(s.model(), P) if r == z3.sat else None)
