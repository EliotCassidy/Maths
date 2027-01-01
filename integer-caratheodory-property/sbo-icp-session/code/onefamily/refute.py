"""Exact refutation of Conjecture 2 of rounding_REPORT.md at x=(3/7)^7. Two routes sharing no code:
route A: this file, own matroid, SBO, hull and tree code. route B: ../rounding/check.py and limits.py."""
import os, sys
from fractions import Fraction as F
from itertools import combinations, permutations
from math import floor, ceil
n, r, x = 7, 3, [F(3, 7)] * 7
N1 = [21, 42, 67, 76, 112]
N2 = [19, 22, 26, 35, 37, 41, 49, 50, 70, 73, 82, 84, 97, 104]
W = {7: 1, 13: 1, 25: 1, 52: 1, 88: 1, 98: 2}                 # mean of common bases, weights over 7
R = [s for s in range(1 << n) if bin(s).count("1") == r]
def matroid(B): return all(any((a ^ 1 << p) | 1 << q in B for q in range(n) if (b & ~a) >> q & 1) for a in B for b in B for p in range(n) if (a & ~b) >> p & 1)
def strong(B):
    for a, b in combinations(sorted(B), 2):
        P = [i for i in range(n) if (a & ~b) >> i & 1]; Z = [i for i in range(n) if (b & ~a) >> i & 1]
        if not any(all(a ^ sum(1 << P[i] | 1 << q[i] for i in range(len(P)) if t >> i & 1) in B for t in range(1 << len(P))) for q in permutations(Z)): return False
    return True
def trees(L):
    if len(L) == 1: yield [1 << L[0]]; return
    f, rest = L[0], L[1:]
    for k in range(len(rest)):
        for c in combinations(rest, k):
            z = tuple(e for e in rest if e not in c)
            for s in trees((f,) + c):
                for t in trees(z): yield s + t + [sum(1 << e for e in L)]
def route_a(M1, M2):
    bad = [b for b in R if b not in M1 or b not in M2]; full = (1 << len(bad)) - 1
    def kill(S):
        v = sum(x[i] for i in range(n) if S >> i & 1)
        return sum(1 << i for i, b in enumerate(bad) if not floor(v) <= bin(b & S).count("1") <= ceil(v))
    K = [kill(S) for S in range(1 << n)]; single = 0
    for e in range(n): single |= K[1 << e]
    masks = set(); count = 0
    for t in trees(tuple(range(n - 1))):                        # complements give the same condition
        m = single; count += 1
        for S in t: m |= K[S]
        masks.add(m)
    mx = []
    for m in sorted(masks, key=lambda q: -bin(q).count("1")):
        if not any(m & ~g == 0 for g in mx): mx.append(m)
    return count, min(bin(full & ~(a | b)).count("1") for a in mx for b in mx)
if __name__ == "__main__":
    M = [set(R) - set(N) for N in (N1, N2)]; assert all(map(matroid, M)) and all(map(strong, M))
    C = M[0] & M[1]; assert set(W) <= C and [sum(w for b, w in W.items() if b >> e & 1) for e in range(n)] == [3] * 7 and sum(W.values()) == 7
    count, left = route_a(*M); assert count == 945 and left == 1
    print("route A: matroids and SBO checked,", len(C), "common bases,", count, "trees, every pair leaves a bad rounding; fewest:", left)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rounding")); sys.dont_write_bytecode = True
    from check import strong as st, saturated
    from limits import best
    assert all(st(sorted(m), n) for m in M); z = best(M, x, n, r); assert z[0] is False
    print("route B: jointly roundable", z)
    assert saturated([[b >> e & 1 for e in range(n)] + [1] for b in W]); print("x lies in a saturated simplex of", len(W), "common bases")
