"""Exact example for adjacent_REPORT.md.  Standard library, integers and fractions only."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement

pc = lambda s: bin(s).count("1")
H, K, D, J = 5, 11, [6, 6, 5, 5], [2, 2]
FIRST = [[7, 8, 9, 10], [0, 2, 3, 4, 7, 8, 9, 10], [1, 2, 5, 7, 9], [0, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 4, 6, 7, 10], [0, 1, 2, 3, 4, 5, 6, 7, 9, 10]]
SECOND = [[0, 1, 2, 3, 5, 6, 8, 10], [0, 3, 5, 6, 8, 9, 10], [2, 3, 4, 8], [0, 1, 4, 7, 8], [0, 7, 8], [0, 1, 2, 3, 4, 7, 8]]
GIVEN = [159, 159, 243, 246, 287, 359, 366, 377, 828, 1241, 1551]


def transversal(sets):
    cur = {0}
    for s in sets: cur = {b | 1 << e for b in cur for e in s if not b >> e & 1}
    return cur


def rank(M):
    M, r = [list(map(Fraction, x)) for x in M], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            q = M[i][c] / M[r][c]
            if q: M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def main(given):
    n, w = H + 4 + len(J), [K - 3] * H + D + J
    r, N = H + 1, 1 << n
    assert sum(w) == r * K and len(FIRST) == len(SECOND) == r
    B = [transversal(FIRST), transversal(SECOND)]
    F = B[0] & B[1]
    R = [[max(pc(b & s) for b in X) for s in range(N)] for X in B]
    W = [sum(w[e] for e in range(n) if s >> e & 1) for s in range(N)]
    cone = lambda m: all((K - len(m)) * q[s] >= W[s] - sum(pc(b & s) for b in m) for q in R for s in range(N))
    assert cone([])
    Hm, Dm = (1 << H) - 1, 15 << H
    assert [e for e in range(n) if min(w[e], K - w[e]) > 3] == list(range(H, H + 4))
    eq = set()
    for q in R:
        for s in range(1, N - 1):
            if K * q[s] - W[s] > 3: continue
            t, a = (s & Dm) >> H, q[s] - pc(s & Hm)
            if t in (0, 15): assert a == (t == 15)
            else: eq.add((t, a) if t & 1 else (15 ^ t, 1 - a))
    assert eq == {(3, 0)}
    low = [(q, s) for q in R for s in range(N) if K * q[s] - W[s] <= 3]
    Z = sorted(b for b in F if b & ~Dm == Hm and all(pc(b & s) == q[s] for q, s in low))
    assert Z == [Hm | 1 << H + 2, Hm | 1 << H + 3]
    three = [m for m in combinations_with_replacement(Z, 3) if cone(m)]
    assert any(len(set(m)) == 2 for m in three)
    extra = []
    for T in ((5, 10), (9, 6)):
        G = [(q, s) for q in R for s in range(N) if q[s] < pc(s) and q[s] < r and (s & Dm) >> H not in T]
        extra.append(next(b for b in (sum(1 << e for e in x) for x in combinations(range(n), r))
                          if b not in F and all(pc(b & s) <= q[s] for q, s in G)))
    assert len(given) == K and set(Z) <= set(given) <= F
    assert [sum(b >> e & 1 for b in given) for e in range(n)] == w
    S = sorted(set(given))
    assert rank([[1] + [b >> e & 1 for e in range(n)] for b in S]) == len(S)
    print("n", n, "rank", r, "degree", K, "common bases", len(F), "restriction u1+u2, annihilated bases", *Z)
    print("  multisets of three copies that fit:", *three)
    print("  nonbases admitted without split 13|24, 14|23:", *extra)
    print("  independent support", len(S))


if __name__ == "__main__":
    main(GIVEN)
