"""Exact (Fractions only, no floating point) re-check of PY / SS / R2s / J at a rational point, independent of fam.cpp:
faces from gpoly's face lattice, indices from saturated tangent-lattice bases (gpoly.tangent) via det, containment by
exact linear solve + exact facet checks."""
import sys
from fractions import Fraction as Fr
from gpoly import Poly, det_int, solve_coords, rref
def exact_point(Q, lam, den=10**6):
    """rationalise a float weight vector to an exact point of Q (chart coords) and its original coords"""
    L = [Fr(x).limit_denominator(den) for x in lam]; s = sum(L); L = [x / s for x in L]
    if any(x < 0 for x in L): L = [max(x, Fr(0)) for x in L]; s = sum(L); L = [x / s for x in L]
    y = [sum(L[i] * Q.Y[i][j] for i in range(len(L))) for j in range(Q.d)]
    x = [sum(L[i] * Q.V[i][j] for i in range(len(L))) for j in range(len(Q.V[0]))]
    return y, x
def slacks(Q, y): return {F: b - sum(a[j] * y[j] for j in range(Q.d)) for F, (a, b) in Q.fac.items()}
def contains(Q, T, G0, G1, y):
    """y in conv(G0 u G1) for a full-dim join; T: dict face->saturated tangent basis.  exact."""
    a0 = Q.Y[min(G0)]; a1 = Q.Y[min(G1)]
    cols = T[G0] + T[G1] + [[u - v for u, v in zip(a1, a0)]]
    c = solve_coords(cols, [Fr(u) - v for u, v in zip(y, a0)])
    if c is None: return False
    s = c[-1]
    if s < 0 or s > 1: return False
    k0 = len(T[G0])
    # (1-s) q0 = (1-s) a0 + sum c_i T0_i ; q1 * s = s a1 + sum c T1
    for (a, b) in Q.fac.values():
        v0 = (1 - s) * (sum(a[j] * a0[j] for j in range(Q.d)) - b) + sum(c[i] * sum(a[j] * T[G0][i][j] for j in range(Q.d)) for i in range(k0))
        if v0 > 0: return False
        v1 = s * (sum(a[j] * a1[j] for j in range(Q.d)) - b) + sum(c[k0 + i] * sum(a[j] * T[G1][i][j] for j in range(Q.d)) for i in range(len(T[G1])))
        if v1 > 0: return False
    return True
class Exact:
    def __init__(self, V):
        self.Q = Poly(V); self.fl = self.Q.face_lattice(); full = frozenset(range(len(V)))
        self.T = {F: self.Q.tangent(F) for F in self.fl if F != full}
        self.full = full; self.n = len(V[0])
    def index(self, G0, G1):
        a0 = self.Q.Y[min(G0)]; a1 = self.Q.Y[min(G1)]
        return abs(det_int(self.T[G0] + self.T[G1] + [[u - v for u, v in zip(a1, a0)]]))
    def split_pairs(self, e):
        V = self.Q.V; d = self.Q.d; L0 = {}; L1 = {}
        for F, k in self.fl.items():
            if F == self.full: continue
            vals = {V[i][e] for i in F}
            if vals == {0}: L0.setdefault(k, []).append(F)
            elif vals == {1}: L1.setdefault(k, []).append(F)
        for k0, A in L0.items():
            for G0 in A:
                for G1 in L1.get(d - 1 - k0, []): yield G0, G1
    def status(self, y, x):
        """per e: 'G' good split join contains y, 'B' only bad, '0' none, '-' integral.  Also R2s (any/all tied facets)."""
        Q = self.Q; sl = slacks(Q, y); mn = min(sl.values()); assert mn > 0, 'not interior'
        tied = [F for F, s in sl.items() if s == mn]; r2 = {F: False for F in tied}; st = {}
        for e in range(self.n):
            if not (0 < x[e] < 1): st[e] = '-'; continue
            s = '0'
            for G0, G1 in self.split_pairs(e):
                ix = self.index(G0, G1)
                if ix == 0: continue
                if s == 'G' and all(r2.values()): break
                if s == 'G' and not any((G0 <= F or G1 <= F) and not r2[F] for F in tied): continue
                if ix > 1 and s != '0': continue
                if contains(Q, self.T, G0, G1, y):
                    if ix == 1:
                        s = 'G'
                        for F in tied:
                            if G0 <= F or G1 <= F: r2[F] = True
                    elif s == '0': s = 'B'
            st[e] = s
        return st, r2
    def py(self, y):
        Q = self.Q; ok = []
        for i, v in enumerate(Q.Y):
            u = [a - b for a, b in zip(y, v)]; best = None; arg = []
            for F, (a, b) in Q.fac.items():
                au = sum(p * q for p, q in zip(a, u))
                if au <= 0: continue
                r = Fr(b - sum(p * q for p, q in zip(a, v))) / au
                if best is None or r < best: best = r; arg = [F]
                elif r == best: arg.append(F)
            if any(Q.fac[F][1] - sum(p * q for p, q in zip(Q.fac[F][0], v)) == 1 for F in arg): ok.append(i)
        return ok
    def J(self, y, stop=True):
        """saturated full-dim joins (any pair of faces) containing y"""
        d = self.Q.d; byd = {}
        for F, k in self.fl.items():
            if F != self.full: byd.setdefault(k, []).append(F)
        found = []
        for k0 in range(d):
            k1 = d - 1 - k0
            if k1 < k0: break
            for G0 in byd.get(k0, []):
                for G1 in byd.get(k1, []):
                    if G0 & G1 or (k0 == k1 and min(G0) > min(G1)): continue
                    if not contains(self.Q, self.T, G0, G1, y): continue
                    ix = self.index(G0, G1)
                    if ix == 1:
                        found.append((G0, G1))
                        if stop: return found
        return found
