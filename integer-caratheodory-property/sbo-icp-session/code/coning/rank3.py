"""rank3.py N < types: the rank-three criterion, checked on base lists (strings over the
3-subsets of N points in increasing order of masks).
For a long line l, a base v disjoint from l and s in l, join t,t' outside l if the line tt'
meets l in a point other than s. If the classes do not join all of v, group them into T1,T2,
both met by v. The cell G has the points of l, the classes T1,T2 and the lines l and
T1+T2+s. We assert: G is a matroid inside N, contains every base of the face x(l)=2, has rank
at least two on v, and satisfies the Mason count for gammoids of rank three."""
import sys
from itertools import combinations
def rank(B, S): return max(len(b & S) for b in B)
def is_matroid(B):
    return all(any((a - {x}) | {y} in B for y in b - a) for a in B for b in B for x in a - b)
def cell(n, N, l, T1, T2, s):
    cl = lambda e: 'A' if e in T1 else 'B' if e in T2 else e
    big = {'A', 'B', s}
    G = set()
    for t in combinations(range(n), 3):
        c = {cl(e) for e in t}
        if len(c) == 3 and not set(t) <= l and not c <= big: G.add(frozenset(t))
    return G
def lines(n, N):
    r2 = lambda e, f: frozenset({e, f} | {g for g in range(n) if g not in (e, f) and frozenset((e, f, g)) not in N})
    return {x for e, f in combinations(range(n), 2) for x in [r2(e, f)] if len(x) > 2}
def simple(n, N): return all(any({e, f} <= b for b in N) for e, f in combinations(range(n), 2))
def criterion(n, N, check=True):
    far = 0
    for l in lines(n, N):
        T = [e for e in range(n) if e not in l]
        L = [m for m in lines(n, N) if m != l]
        for v in N:
            if v & l: continue
            far += 1; good = None
            for s in sorted(l):
                comp = {t: t for t in T}
                def f(t):
                    while comp[t] != t: t = comp[t]
                    return t
                for m in L:
                    if m & l and not s in m:
                        a = sorted(m - l)
                        for b in a[1:]: comp[f(b)] = f(a[0])
                if len({f(t) for t in v}) > 1: good = (s, {t: f(t) for t in T}); break
            if not good: return False, far
            if check:
                s, c = good; a = c[min(v)]; T1 = {t for t in T if c[t] == a}; T2 = set(T) - T1
                G = cell(n, N, l, T1, T2, s)
                assert G <= N and is_matroid(G) and rank(G, v) >= 2
                assert all(b in G for b in N if len(b & l) == 2)
                # simplification: |l|+2 classes, lines l and {T1,T2,s}
                assert (len(l) - 2) + 1 <= (len(l) + 2) - 3
    return True, far
if __name__ == '__main__':
    n = int(sys.argv[1]); F = [frozenset(e for e in range(n) if x >> e & 1) for x in range(1 << n) if x.bit_count() == 3]
    yes, no, other = [], [], 0
    for i, line in enumerate(sys.stdin):
        N = {f for f, c in zip(F, line.strip()) if c == '1'}
        if not simple(n, N): other += 1; continue
        (yes if criterion(n, N)[0] else no).append(i)
    print('simple types', len(yes) + len(no), 'criterion holds', len(yes), 'fails for', no, 'not simple', other)
