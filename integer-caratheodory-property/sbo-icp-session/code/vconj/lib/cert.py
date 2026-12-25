"""Non-gammoid certification tools (EXACT, integer arithmetic).
- rank table via numpy
- Ingleton search: r(A)+r(B)+r(ABC)+r(ABD)+r(CD) <= r(AB)+r(AC)+r(AD)+r(BC)+r(BD) holds for every
  matroid representable over some field (Ingleton 1971), in particular for every gammoid (gammoids are
  representable over every infinite field: Mason 1972 / Lindstrom 1973). A violation certifies NON-gammoid.
  The inequality is stated for arbitrary subsets, so a violation inside any minor lifts (we search subsets of E,
  which covers restrictions; contractions are handled by adding the contracted set Z to all four sets:
  r_{M/Z}(X)=r(X+Z)-r(Z), and the r(Z) terms cancel (5 on each side)).
- Mason-Ingleton transversality test on cyclic flats (exact): M transversal iff for every nonempty family F of
  cyclic flats  r(cap F) <= sum_{0!=G<=F} (-1)^{|G|+1} r(cup G).  (Used only to *exhibit* gammoids.)"""
import itertools, numpy as np
def popc(x): return bin(x).count('1')
def rank_table(B, n):
    S = np.arange(1 << n, dtype=np.int64)
    R = np.zeros(1 << n, dtype=np.int8)
    pc = np.array([popc(i) for i in range(1 << n)], dtype=np.int8)
    for b in B:
        np.maximum(R, pc[S & b], out=R)
    return R
def ingleton(B, n, maxsize=2, R=None, contract=(0,), want_all=False):
    """search A,B,C,D among subsets of size<=maxsize (pairwise arbitrary), plus optional contraction sets Z
    (bitmasks). Returns first violation (Z,A,B,C,D,deficit) or None."""
    if R is None: R = rank_table(B, n)
    subs = [0] + [sum(1 << i for i in c) for k in range(1, maxsize + 1) for c in itertools.combinations(range(n), k)]
    subs = np.array(subs, dtype=np.int64)
    out = []
    for Z in contract:
        S = subs[(subs & Z) == 0] | Z
        Cg, Dg = np.meshgrid(S, S, indexing='ij'); Cg = Cg.ravel(); Dg = Dg.ravel()
        rCD = R[Cg | Dg].astype(np.int16)
        for i, A in enumerate(S):
            for Bb in S[i:]:
                lhs0 = int(R[A]) + int(R[Bb])
                rAB = int(R[A | Bb])
                l = lhs0 + R[A | Bb | Cg].astype(np.int16) + R[A | Bb | Dg] + rCD
                r_ = rAB + R[A | Cg].astype(np.int16) + R[A | Dg] + R[Bb | Cg] + R[Bb | Dg]
                bad = np.nonzero(l > r_)[0]
                if len(bad):
                    k = bad[0]; v = (int(Z), int(A), int(Bb), int(Cg[k]), int(Dg[k]), int(l[k] - r_[k]))
                    if not want_all: return v
                    out.append(v)
    return out or None
def cyclic_flats(B, n, R=None):
    if R is None: R = rank_table(B, n)
    full = (1 << n) - 1; out = []
    for S in range(1 << n):
        rs = R[S]
        if any(not S >> e & 1 and R[S | 1 << e] == rs for e in range(n)): continue      # not closed
        if any(S >> e & 1 and R[S & ~(1 << e)] < rs for e in range(n)): continue        # has coloop in restriction
        out.append(S)
    return out
def is_transversal(B, n, R=None, kmax=None):
    """Mason-Ingleton test over all families of cyclic flats (exact); kmax limits family size (then only a
    necessary condition is checked).  Returns (True,None) or (False, family)."""
    if R is None: R = rank_table(B, n)
    Z = cyclic_flats(B, n, R)
    full = (1 << n) - 1
    K = len(Z) if kmax is None else min(kmax, len(Z))
    for k in range(2, K + 1):
        for fam in itertools.combinations(Z, k):
            cap = full
            for F in fam: cap &= F
            s = 0
            for j in range(1, k + 1):
                for G in itertools.combinations(fam, j):
                    cup = 0
                    for F in G: cup |= F
                    s += (-1) ** (j + 1) * int(R[cup])
            if int(R[cap]) > s: return False, fam
    return True, None
def vamos():
    """V8 on 0..7, pairs P0={0,1},P1={2,3},P2={4,5},P3={6,7}; CHs = P_i u P_j for the 5 pairs (i,j) != (2,3)."""
    P = [0b11, 0b1100, 0b110000, 0b11000000]
    CH = [P[i] | P[j] for i, j in itertools.combinations(range(4), 2) if (i, j) != (2, 3)]
    Bs = [sum(1 << i for i in c) for c in itertools.combinations(range(8), 4)]
    return 8, sorted(b for b in Bs if b not in CH), CH
def sparse_paving(n, r, CH):
    CH = set(CH)
    return sorted(b for b in (sum(1 << i for i in c) for c in itertools.combinations(range(n), r)) if b not in CH)
def fmt(x, n): return '{' + ','.join(str(i) for i in range(n) if x >> i & 1) + '}'
if __name__ == '__main__':
    n, B, CH = vamos()
    print('V8 ingleton', ingleton(B, n))
    print('V8 transversal?', is_transversal(B, n, kmax=4)[0])
