"""lines.py [MAXN]: checks for Theorem T3 on all simple rank-three matroids without M(K4)
restriction on up to MAXN points, one per isomorphism type, given by their long lines.
  points <= 7   the criterion of Theorem R3 must hold (the finite part of the proof);
  points >= 8   if two long lines leave at most one point outside their union, the criterion
                must hold (step 1 of the proof). The others are counted as 'weak'.
Control: without the M(K4) test the numbers of types are those of linear spaces, 2 4 9 23 68."""
import sys
from itertools import combinations
from rank3 import criterion

def refine(L, col, n):
    while True:
        sig = [(col[e], tuple(sorted(tuple(sorted(col[f] for f in l)) for l in L if e in l))) for e in range(n)]
        rank = {s: i for i, s in enumerate(sorted(set(sig)))}
        new = [rank[s] for s in sig]
        if len(rank) == len(set(col)): return new
        col = new

def canon(L, n):
    S = set(L); best = None
    def twins(a, b):
        sw = lambda l: frozenset(b if x == a else a if x == b else x for x in l)
        return all(sw(l) in S for l in L)
    def go(col):
        nonlocal best
        col = refine(L, col, n); cells = {}
        for e in range(n): cells.setdefault(col[e], []).append(e)
        big = [c for k, c in sorted(cells.items()) if len(c) > 1]
        if not big:
            im = tuple(sorted(tuple(sorted(col[e] for e in l)) for l in L))
            if best is None or im < best: best = im
            return
        c = big[0]; reps = []
        for e in c:
            if not any(twins(e, f) for f in reps): reps.append(e)
        for e in reps: go([2 * x + (0 if f == e else 1) for f, x in enumerate(col)])
    go([0] * n)
    return best

def k4(L):
    for q in combinations(L, 4):
        P = [a & b for a, b in combinations(q, 2)]
        if all(P) and len(frozenset().union(*P)) == 6: return True
    return False

def extend(L, n):
    """all single-point extensions: the new point is put on pairwise disjoint lines, long or not"""
    cover = {p for l in L for p in combinations(sorted(l), 2)}
    lines = list(L) + [frozenset(p) for p in combinations(range(n), 2) if p not in cover]
    def go(i, ch, used):
        if i == len(lines): yield ch; return
        yield from go(i + 1, ch, used)
        if not lines[i] & used: yield from go(i + 1, ch + [lines[i]], used | lines[i])
    for ch in go(0, [], frozenset()):
        yield [l for l in L if l not in ch] + [l | {n} for l in ch]

def close(L, n): return any(n - len(a | b) <= 1 for a, b in combinations(L, 2))

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    level = {(): []}; plain = {(): []}; n = 3
    while n < N:
        # the line with n+1 points has rank two but is needed to reach its extensions
        level = {canon(M, n + 1): M for L in level.values() for M in extend(L, n) if not k4(M)}
        if n < 8: plain = {canon(M, n + 1): M for L in plain.values() for M in extend(L, n)}
        n += 1; types = r3 = near = 0
        for L in level.values():
            if any(len(l) == n for l in L): continue
            B = {frozenset(b) for b in combinations(range(n), 3) if not any(set(b) <= l for l in L)}
            r = criterion(n, B)[0]; types += 1; r3 += r; near += close(L, n)
            assert r or (n >= 8 and not close(L, n))
        print('points', n, 'types', types, 'R3', r3, 'weak', types - r3, 'with a close pair', near,
              *(['linear spaces', len(plain)] if n <= 8 else []), flush=True)
