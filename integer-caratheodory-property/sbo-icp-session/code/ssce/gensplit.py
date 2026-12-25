"""Generalised (Minkowski) splits S_t(r) = {(b0,b1) in R x R : (1-t) b0 + t b1 = r} of a full-dim 0/1 polytope R.
Vertices <-> pairs of faces (B0,B1), T0 ∩ T1 = 0, r in (1-t) relint B0 + t relint B1.  Good iff L0+L1 saturated.
If S_t(r') has only bad vertices then in R x R' every coordinate e of the R-factor with r_e = t fails
(D_Q(p) = D^R_e(r) x S^{R'}_t(r'))."""
import numpy as np, itertools
from gx import Poly, Face, delta, rank, hnf_rows
class GS:
    def __init__(self, V):
        self.V = V; P = Poly(V); self.P = P; d = self.d = P.k; n = P.n
        assert d == n, 'use full-dim chart coordinates'
        F = [Face(P, m) for m in P.faces()]
        self.faces = F
        fac = {}
        for f in F:
            fac[f.mask] = Poly(f.pts).facets if len(f.pts) > 1 else []
        self.pairs = []   # (f0, f1, index, Minv, facets0, facets1)
        for f0 in F:
            for f1 in F:
                if f0.r + f1.r != d: continue
                rows = f0.H + f1.H
                if rows and rank(rows, n) != d: continue
                idx = delta(rows) // (f0.delta * f1.delta) if rows else 1
                M = np.array(rows, float) if rows else np.zeros((0, n))
                self.pairs.append((f0, f1, idx, np.linalg.inv(M) if d else None, fac[f0.mask], fac[f1.mask]))
    def status(self, r, t, eps=1e-9):
        """'G' if some good cell contains r, 'B' if only bad, '0' none"""
        st = '0'; r = np.asarray(r, float)
        for f0, f1, idx, Minv, fa0, fa1 in self.pairs:
            g0 = np.array(f0.g, float); g1 = np.array(f1.g, float)
            c = (r - (1 - t) * g0 - t * g1) @ Minv
            r0 = f0.r
            al = c[:r0] / (1 - t); be = c[r0:] / t
            b0 = g0 + (al @ np.array(f0.H, float) if r0 else 0)
            b1 = g1 + (be @ np.array(f1.H, float) if f1.r else 0)
            if any(np.dot(a, b0) > b - eps for a, b, _ in fa0): continue
            if any(np.dot(a, b1) > b - eps for a, b, _ in fa1): continue
            if idx == 1: return 'G'
            st = 'B'
        return st
