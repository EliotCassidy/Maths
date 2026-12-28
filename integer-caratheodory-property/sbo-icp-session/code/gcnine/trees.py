"""Connected matroids of rank R on N points obtained from the nodes by series and parallel
extensions, up to isomorphism.  Output lines: 'node aut string' with the string in increasing
order of the R-element masks.  Node 0 stands for series-parallel networks (start U_{1,2})."""
import sys
from itertools import combinations
from math import factorial
pc = int.bit_count
m = lambda s: sum(1 << int(c) for c in s)

def nodes():
    miss = lambda n, r, non: frozenset(x for x in range(1 << n) if pc(x) == r and x not in set(map(m, non)))
    p7 = miss(7, 3, ['014', '025', '135', '126', '346'])
    yield 0, 2, frozenset({1, 2})
    yield 1, 7, p7
    yield 2, 7, frozenset(127 ^ b for b in p7)
    yield 3, 8, miss(8, 4, ['0125', '0136', '0246', '2356', '1247', '0347', '1357', '4567'])
    yield 4, 8, miss(8, 3, ['015', '026', '136', '456', '127', '047', '357'])
    yield 5, 8, miss(8, 3, ['014', '025', '135', '126', '346', '037', '247', '567'])
    yield 6, 8, miss(8, 4, ['0126', '0346', '1356', '0137', '1247', '2357', '0567'])
    yield 7, 8, miss(8, 4, ['0126', '0346', '1356', '0237', '1347', '1257', '2467', '0567'])
    yield 8, 8, miss(8, 4, ['0126', '0346', '1356', '0237', '1457', '2467', '0567'])
    yield 9, 8, miss(8, 4, ['0125', '0136', '0236', '1246', '0346', '0356', '0147', '1357', '2457', '0367'])
    yield 10, 8, miss(8, 4, ['0125', '0136', '0246', '3456', '0237', '1247', '3457', '3467', '3567', '4567'])

def parallel(B, n, e): return B | {b ^ (1 << e) | 1 << n for b in B if b >> e & 1}
def series(B, n, e): return frozenset(b | 1 << n for b in B) | {b | 1 << e for b in B if not b >> e & 1}

def data(B, n):
    P = [[sum(1 for b in B if b >> e & 1 and b >> f & 1) for f in range(n)] for e in range(n)]
    I = [(P[e][e], tuple(sorted(P[e][f] for f in range(n) if f != e))) for e in range(n)]
    return P, I, (len(B), tuple(sorted(I)))

def maps(B, C, n, DB, DC, first):
    """isomorphisms B -> C, all or just one"""
    P, I, _ = DB; Q, J, _ = DC; count = 0; S = set(C)
    def rec(p):
        nonlocal count
        k = len(p)
        if k == n:
            if all(sum(1 << p[e] for e in range(n) if b >> e & 1) in S for b in B): count += 1
            return first and count > 0
        for y in range(n):
            if y not in p and J[y] == I[k] and all(Q[y][p[j]] == P[k][j] for j in range(k)):
                if rec(p + [y]): return True
        return False
    rec([]); return count

def main(N, R):
    total = {}
    for name, n0, B0 in nodes():
        level = [(B0, data(B0, n0))]
        for n in range(n0, N):
            new = {}
            for B, _ in level:
                for e in range(n):
                    for C in (parallel(B, n, e), series(B, n, e)):
                        k = pc(next(iter(C)))
                        if k > R or n + 1 - k > N - R: continue
                        D = data(C, n + 1); L = new.setdefault(D[2], [])
                        if not any(maps(C, X, n + 1, D, E, True) for X, E in L): L.append((C, D))
            level = [x for L in new.values() for x in L]
        F = [x for x in range(1 << N) if pc(x) == R]
        for B, D in sorted(level, key=lambda x: (len(x[0]), sorted(x[0]))):
            if len(F) and pc(next(iter(B))) != R: continue
            a = maps(B, B, N, D, D, False)
            t = total.setdefault(name, [0, 0]); t[0] += 1; t[1] += factorial(N) // a
            print(name, a, ''.join('1' if x in B else '0' for x in F))
    print({k: tuple(v) for k, v in total.items()}, file=sys.stderr)

if __name__ == '__main__': main(int(sys.argv[1]), int(sys.argv[2]))
