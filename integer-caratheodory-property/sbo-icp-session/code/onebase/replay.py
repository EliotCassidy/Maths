"""Exact examples for onebase_REPORT.md.  Standard library, integers and fractions only."""
from fractions import Fraction
from itertools import combinations

pc = lambda s: bin(s).count("1")


def transversal(sets):
    cur = {0}
    for s in sets:
        cur = {b | 1 << e for b in cur for e in s if not b >> e & 1}
    return cur


def ranks(n, B):
    """rank of every set, by rk(S) = max over bases of |B & S|, computed by adding one element at a time"""
    N = 1 << n
    ind = bytearray(N)
    for b in B: ind[b] = 1
    for s in range(N - 1, -1, -1):
        if not ind[s]: ind[s] = any(ind[s | 1 << e] for e in range(n) if not s >> e & 1)
    rk = [0] * N
    for s in range(1, N):
        rk[s] = pc(s) if ind[s] else max(rk[s & ~(1 << e)] for e in range(n) if s >> e & 1)
    return rk


def rank(M):
    M = [list(map(Fraction, r)) for r in M]
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            q = M[i][c] / M[r][c]
            if q: M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def example(name, h, k, D, J, sets, given):
    """H={0..h-1}, D={h..h+3}, then J.  First partner: at most h elements of H and the first two of D."""
    n, w = h + 4 + len(J), [k - 3] * h + D + J
    r = h + 2
    assert sum(w) == r * k
    N, Hm, Dm, cap, z = 1 << n, (1 << h) - 1, 15 << h, (1 << h + 2) - 1, (1 << h) - 1 | 12 << h
    B1 = {b for b in (sum(1 << e for e in x) for x in combinations(range(n), r)) if pc(b & cap) <= h}
    B2 = transversal(sets)
    F = B1 & B2
    R = [ranks(n, B1), ranks(n, B2)]
    W = [sum(w[e] for e in range(n) if s >> e & 1) for s in range(N)]
    cone = lambda d, u: d >= 0 and all(d * q[s] >= u[s] for q in R for s in range(N))
    assert cone(k, W)
    assert [e for e in range(n) if min(w[e], k - w[e]) > 3] == list(range(h, h + 4))
    eq = set()
    for q in R:
        for s in range(1, N - 1):
            if k * q[s] - W[s] > 3: continue
            t, a = (s & Dm) >> h, q[s] - pc(s & Hm)
            if t == 0: assert a == 0
            elif t == 15: assert a == 2
            else:
                assert pc(t) == 2
                eq.add((t, a) if t & 1 else (15 ^ t, 2 - a))
    assert eq == {(3, 0)}
    # bases in the minimal face with all low rows zero
    low = [(i, s) for i, q in enumerate(R) for s in range(N) if k * q[s] - W[s] <= 3]
    ann = [b for b in F if b & ~Dm == Hm and all(pc(b & s) == R[i][s] for i, s in low)]
    assert ann == [z]
    mult = max(j for j in range(k + 1) if cone(k - j, [x - j * pc(z & s) for s, x in enumerate(W)]))
    extra = []
    for T in ((5, 10), (9, 6)):
        G = [s for s in range(N) if R[1][s] < pc(s) and (s & Dm) >> h not in T]
        extra.append(next(b for b in sorted(B1 - B2) if all(pc(b & s) <= R[1][s] for s in G)))
    assert len(given) == k and set(given) <= F and z in given
    assert [sum(b >> e & 1 for b in given) for e in range(n)] == w
    S = sorted(set(given))
    assert rank([[1] + [b >> e & 1 for e in range(n)] for b in S]) == len(S)
    print(name, "n", n, "rank", r, "degree", k, "common bases", len(F), "restriction u1+u2, one annihilated base", z,
          "of multiplicity at most", mult)
    print("  nonbases admitted without split 13|24, 14|23:", *extra, " independent support", len(S))


if __name__ == "__main__":
    from data import EXAMPLES
    for x in EXAMPLES: example(*x)
