"""Exact checks for diamond_REPORT.md.  Standard library, integers and fractions only."""
import random
import sys
from fractions import Fraction
from itertools import combinations
from math import gcd

pc = lambda s: bin(s).count("1")

# ---- Lemma 3: allocation between two fixed-degree collections
FORMS = ((1, 0), (0, 1), (1, 1), (1, -1))


def allocation(R):
    n, bad = 0, []
    def inside(p, D):
        for f in FORMS:
            t = f[0] * D[0] + f[1] * D[1]
            if not min(0, t) <= f[0] * p[0] + f[1] * p[1] <= max(0, t):
                return False
        return True
    for a in ((1, 0), (0, 1), (1, 1), (1, -1)):
        for p in range(-R, R + 1):
            for q in range(-R, R + 1):
                if gcd(p, q) != 1 or (p - a[0]) % 2 or (q - a[1]) % 2 or p * a[1] == q * a[0]:
                    continue
                for s in (1, -1):
                    n += 1
                    ok = False
                    for t in ((p, q), (p - s * a[0], q - s * a[1])):
                        for x in range(min(0, p), max(0, p) + 1):
                            for y in range(min(0, q), max(0, q) + 1):
                                d = (t[0] - 3 * x, t[1] - 3 * y)
                                if inside((x, y), (p, q)) and inside((x + d[0], y + d[1]), (p, q)) \
                                        and (d[0] % 2, d[1] % 2) not in ((0, 0), (a[0] % 2, a[1] % 2)):
                                    ok = True
                                    break
                            if ok: break
                        if ok: break
                    if not ok:
                        bad.append((a, (p, q)))
    assert all(a[0] * a[1] and abs(p) == abs(q) == 1 and p * q == -a[0] * a[1] for a, (p, q) in bad)
    print("allocation", n, "cases, exceptions", sorted(set(bad)))


# ---- examples
def transversal(n, sets):
    cur = {0}
    for s in sets:
        cur = {b | 1 << e for b in cur for e in s if not b >> e & 1}
    return cur


def ranks(n, B):
    N = 1 << n
    ind = bytearray(N)
    for b in B: ind[b] = 1
    for s in range(N - 1, -1, -1):
        if not ind[s]:
            ind[s] = any(ind[s | 1 << e] for e in range(n) if not s >> e & 1)
    rk = [0] * N
    for s in range(1, N):
        rk[s] = pc(s) if ind[s] else max(rk[s & ~(1 << e)] for e in range(n) if s >> e & 1)
    return rk


def rank(rows):
    M = [list(map(Fraction, r)) for r in rows]
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c]:
                q = M[i][c] / M[r][c]
                M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def example(name, h, k, D, J, sets, given=None, search=False):
    """H={0..h-1}, four exceptions, then J.  First partner: H+first two exceptions capped at h-1."""
    n = h + 4 + len(J)
    w = [k - 3] * h + D + J
    assert sum(w) % k == 0
    r = sum(w) // k
    N, Hm, Dm = 1 << n, (1 << h) - 1, 15 << h
    U = [sum(1 << e for e in x) for x in combinations(range(n), r)]
    cap = Hm | 3 << h
    B1 = {b for b in U if pc(b & cap) <= h - 1}
    B2 = transversal(n, sets)
    assert all(pc(b) == r for b in B2)
    W = [0] * N
    for s in range(1, N):
        e = (s & -s).bit_length() - 1
        W[s] = W[s & (s - 1)] + w[e]
    R = [ranks(n, B1), ranks(n, B2)]
    assert all(k * q[s] >= W[s] for q in R for s in range(N))
    exc = [e for e in range(n) if min(w[e], k - w[e]) > 3]
    assert exc == list(range(h, h + 4))
    assert all(w[e] <= 3 for e in range(h + 4, n))
    # restrictions of all slacks of value at most three to K0
    eq = set()
    for q in R:
        for s in range(1, N - 1):
            if k * q[s] - W[s] > 3: continue
            t, a = s & Dm, q[s] - pc(s & Hm)
            if t == 0: assert a == 0
            elif t == Dm: assert a == r - h
            else:
                assert pc(t) == 2
                eq.add((t >> h, a) if t >> h & 1 else (15 ^ t >> h, r - h - a))
    assert eq == {(3, -1)}
    F = B1 & B2
    assert not any(b & ~Dm == Hm and pc(b & 3 << h) == -1 for b in F)
    assert all(pc(Hm & ~b) >= 1 for b in F)
    # both further pair splits are needed: dropping all their rank tests admits a nonbase
    extra = []
    for T in ((5, 10), (9, 6)):
        G = [s for s in range(N) if R[1][s] < pc(s) and (s & Dm) >> h not in T]
        x = next((b for b in sorted(B1 - B2) if all(pc(b & s) <= R[1][s] for s in G)), None)
        if x is None: return None
        extra.append(x)
    if given is None:
        rnd, L = random.Random(1), sorted(F)
        for _ in range(200):
            cur, d, m = W[:], k, []
            while d:
                rnd.shuffle(L)
                for b in L:
                    if all((d - 1) * q[s] >= cur[s] - pc(b & s) for q in R for s in range(N)):
                        break
                m.append(b); d -= 1
                cur = [c - pc(b & s) for s, c in enumerate(cur)]
            S = sorted(set(m))
            if rank([[1] + [b >> e & 1 for e in range(n)] for b in S]) == len(S):
                given = sorted(m)
                break
        if search: return given, extra
    assert len(given) == k and set(given) <= F
    assert [sum(b >> e & 1 for b in given) for e in range(n)] == w
    S = sorted(set(given))
    assert rank([[1] + [b >> e & 1 for e in range(n)] for b in S]) == len(S)
    print(name, "n", n, "rank", r, "degree", k, "common bases", len(F), "restriction u1+u2+d, no annihilated base")
    print("  nonbases admitted without split 13|24, 14|23:", *extra, " independent support", len(S))


if __name__ == "__main__":
    allocation(20)
    from data import EXAMPLES
    for e in EXAMPLES:
        example(*e)
