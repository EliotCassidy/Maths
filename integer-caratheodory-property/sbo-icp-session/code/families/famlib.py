"""Driver for fam (C++): exact chart + exact complete facets from gpoly, then point tests of PY / SS / R2s / J."""
import subprocess, os, sys, random
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gpoly import Poly
FAM = os.path.join(HERE, 'fam')

class Inst:
    def __init__(self, V, args=('bad', '3000', 'faces', '5'), doJ=True, ineqs=None):
        self.V = [tuple(v) for v in V]; self.n = len(V[0])
        self.Q = Poly(self.V) if ineqs is None else FastPoly(self.V, ineqs); self.d = self.Q.d; self.Y = [list(y) for y in self.Q.Y]
        self.fac = list(self.Q.fac.items())  # (frozenset idx, (a,b))
        self.X = np.array(self.V, dtype=float); self.Yf = np.array(self.Y, dtype=float)
        lines = ['%d %d %d' % (self.n, self.d, len(self.V))]
        for v, y in zip(self.V, self.Y): lines.append(' '.join(map(str, v)) + ' ' + ' '.join(map(str, y)))
        lines.append(str(len(self.fac)))
        for F, (a, b) in self.fac: lines.append(' '.join(map(str, a)) + ' %d' % b)
        argv = [FAM] + list(args) + (['J'] if doJ else [])
        self.p = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        self.p.stdin.write('\n'.join(lines) + '\n'); self.p.stdin.flush()
        self.bad = []; self.faces = []; self.hdr = {}
        while True:
            L = self.p.stdout.readline()
            if not L: raise RuntimeError('fam died')
            L = L.strip()
            if L == '# READY': break
            if L.startswith('# BAD'):
                a, b, c = L[6:].split(':'); e, ix = map(int, a.split())
                self.bad.append((e, ix, list(map(int, b.split())), list(map(int, c.split()))))
            elif L.startswith('# FACE'):
                a, b = L[7:].split(':'); self.faces.append((int(a), list(map(int, b.split()))))
            elif L.startswith('# faces'): self.hdr['faces'] = int(L.split()[2])
            elif L.startswith('# splitjoins'):
                w = L.split()[2:]; self.hdr['sj'] = [tuple(map(int, t.split('/'))) for t in w]
            elif L.startswith('# indexhist'):
                self.hdr['hist'] = {int(t.split(':')[0]): int(t.split(':')[1]) for t in L.split()[2:]}
            elif L.startswith('#'):
                raise RuntimeError(L)
    def test(self, lam_list):
        """lam_list: list of weight vectors over V (numpy, sum 1). returns list of dicts"""
        return self.test_yx([(lam @ self.Yf, lam @ self.X) for lam in lam_list])
    def test_x(self, xs):
        """exact/float original-coordinate points (must lie in aff V)"""
        return self.test_yx([([float(t) for t in self.Q.ch.to_chart([Fr(a) for a in x])], [float(a) for a in x]) for x in xs])
    def test_yx(self, yx):
        if len(yx) > 200:   # avoid pipe deadlock: fam's output must not exceed the pipe buffer while we write
            out = []
            for i in range(0, len(yx), 200): out += self.test_yx(yx[i:i + 200])
            return out
        out = []; lam_list = yx
        if not yx: return out
        buf = [str(len(yx))]
        for y, x in yx:
            buf.append(' '.join('%.17g' % t for t in y) + ' ' + ' '.join('%.17g' % t for t in x))
        self.p.stdin.write('\n'.join(buf) + '\n'); self.p.stdin.flush()
        for _ in lam_list:
            L = self.p.stdout.readline().split()
            while L and L[0] == '#': L = self.p.stdout.readline().split()   # '# Jpairs'
            if L[2] == 'boundary': out.append(None); continue
            k, nfrac, nfail, SS, PY, R2a, R2l, J = map(int, L[1:9])
            out.append(dict(nfrac=nfrac, nfail=nfail, SS=SS, PY=PY, R2any=R2a, R2all=R2l, J=J, st=L[9] if len(L) > 9 else ''))
        return out
    def close(self):
        try: self.p.stdin.write('0\n'); self.p.stdin.close(); self.p.wait(timeout=10)
        except Exception: self.p.kill()

# ---------------- point generators (weights over vertices) ----------------
def bary(N): return np.ones(N) / N
def pull(lam, eps): N = len(lam); return (1 - eps) * lam + eps * bary(N)
def gen_points(I, rng, nr, kinds=('dir', 'nearfac', 'fcen', 'wk', 'inbad')):
    """returns list of (kind, lam)"""
    N = len(I.V); out = []; nprng = np.random.default_rng(rng.randrange(1 << 30))
    facl = [sorted(F) for F, _ in I.fac]
    for t in range(nr):
        kd = kinds[t % len(kinds)]
        if kd == 'dir':
            a = rng.choice([0.15, 0.3, 0.6, 1.0, 2.0]); lam = nprng.dirichlet([a] * N); lam = pull(lam, 0.01)
        elif kd == 'nearfac':
            F = rng.choice(facl); lam = np.zeros(N); w = nprng.dirichlet([rng.choice([0.3, 1.0])] * len(F)); lam[F] = w
            c = nprng.dirichlet([1.0] * N); eps = rng.choice([0.003, 0.01, 0.03, 0.08, 0.2]); lam = (1 - eps) * lam + eps * c
        elif kd == 'fcen':
            F = rng.choice(facl); lam = np.zeros(N); lam[F] = 1.0 / len(F); eps = rng.choice([0.01, 0.05, 0.2, 0.5])
            lam = (1 - eps) * lam + eps * bary(N)
        elif kd == 'wk':
            k = rng.randint(2, 7); lam = np.zeros(N)
            for _ in range(k): lam[rng.randrange(N)] += 1.0 / k
            # w/k is often on the boundary; fam reports those (they are face points)
        elif kd == 'inbad':
            if not I.bad: continue
            e, ix, G0, G1 = rng.choice(I.bad); lam = np.zeros(N)
            s = rng.uniform(0.05, 0.95)
            lam[G0] += (1 - s) * nprng.dirichlet([rng.choice([0.5, 1.0])] * len(G0)); lam[G1] += s * nprng.dirichlet([rng.choice([0.5, 1.0])] * len(G1))
            lam = pull(lam, rng.choice([0.0, 1e-4, 1e-3]))
        out.append((kd, lam))
    return out
def climb(I, rng, lam, res, steps=25, width=8):
    """hill-climb on nfail/nfrac (number of failing coordinates) from a starting point"""
    nprng = np.random.default_rng(rng.randrange(1 << 30)); N = len(lam); best = (res['nfail'] - res['nfrac'], res['nfail']); bl = lam; br = res
    for s in range(steps):
        cands = []
        for _ in range(width):
            sc = rng.choice([0.002, 0.01, 0.05]); z = nprng.dirichlet([0.5] * N)
            cands.append((1 - sc) * bl + sc * z)
        rs = I.test(cands)
        for c, r in zip(cands, rs):
            if r is None: continue
            key = (r['nfail'] - r['nfrac'], r['nfail'])
            if key > best: best = key; bl = c; br = r
        if br['SS'] == 0: break
    return bl, br

# ---------------- exact complete facets from matroid rank inequalities (Edmonds) ----------------
from gpoly import Chart, rank as exrank
from math import gcd as _gcd
def rank_vectors(B, n):
    """r(S) for all S in 0..2^n-1 (numpy int array), from the bases"""
    S = np.arange(1 << n, dtype=np.int64); r = np.zeros(1 << n, dtype=np.int64)
    pc = np.array([bin(i).count('1') for i in range(1 << n)], dtype=np.int64)
    for b in B: r = np.maximum(r, pc[S & b])
    return r
def candidate_ineqs(B1, B2, n):
    """all inequalities x(S) <= r_i(S) (as (S bitmask, rhs)) plus -x_e <= 0 (as (-(1<<e), 0)), deduplicated"""
    out = {}
    for B in (B1, B2):
        r = rank_vectors(B, n)
        for S in range(1, 1 << n):
            key = S; v = int(r[S])
            if key not in out or v < out[key]: out[key] = v
    L = [(S, v) for S, v in out.items()] + [(-(1 << e), 0) for e in range(n)]
    return L
def facets_from_ineqs(V, ineqs, ch):
    """V: vertex list (0/1 tuples, length n); ineqs: candidates valid on V; ch: gpoly Chart of V.
    returns list of (frozenset tight idx, (a, b)) in chart coordinates, a primitive; exact & complete if ineqs contains
    an inequality description of conv V (Edmonds)."""
    n = len(V[0]); Vm = np.array(V, dtype=np.int64); N = len(V); d = ch.d
    pos = [(S, v) for S, v in ineqs if S > 0]; neg = [(S, v) for S, v in ineqs if S < 0]
    masks = np.array([[(S >> e) & 1 for e in range(n)] for S, v in pos], dtype=np.int64)
    vals = Vm @ masks.T                  # N x m
    rhs = np.array([v for S, v in pos], dtype=np.int64)
    assert (vals <= rhs).all(), 'candidate inequality violated'
    tight = (vals == rhs)
    groups = {}
    for j in range(len(pos)):
        T = frozenset(np.nonzero(tight[:, j])[0].tolist())
        if len(T) >= d and len(T) < N and T not in groups: groups[T] = ('S', pos[j][0], pos[j][1])
    for S, v in neg:
        e = (-S).bit_length() - 1; T = frozenset(i for i in range(N) if V[i][e] == 0)
        if len(T) >= d and len(T) < N and T not in groups: groups[T] = ('Z', e, 0)
    res = []
    Y = ch.Y
    for T, (typ, S, v) in groups.items():
        Tl = sorted(T); y0 = Y[Tl[0]]
        D = [[a - b for a, b in zip(Y[i], y0)] for i in Tl[1:]]
        if np.linalg.matrix_rank(np.array(D, dtype=float)) != d - 1: continue
        if exrank(D, d) != d - 1: continue
        # functional in original coords: c.x <= rhs
        if typ == 'S': c = [(S >> e) & 1 for e in range(n)]; rh = v
        else: c = [-(1 if e == S else 0) for e in range(n)]; rh = 0
        a = [sum(c[j] * ch.B[r][j] for j in range(n)) for r in range(d)]; b = rh - sum(c[j] * ch.v0[j] for j in range(n))
        g = 0
        for t in a: g = _gcd(g, abs(t))
        assert g > 0 and b % g == 0
        a = [t // g for t in a]; b //= g
        # exactness: tight set in chart equals T, all vertices valid
        vv = [sum(p * q for p, q in zip(a, y)) for y in Y]
        assert all(x <= b for x in vv) and frozenset(i for i, x in enumerate(vv) if x == b) == T
        res.append((T, (a, b)))
    return res
class FastPoly:
    """drop-in for gpoly.Poly with facets from the matroid inequalities"""
    def __init__(self, V, ineqs):
        self.ch = Chart(V); self.V = self.ch.V; self.Y = self.ch.Y; self.d = self.ch.d
        self.fac = dict(facets_from_ineqs(self.V, ineqs, self.ch))
