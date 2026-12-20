"""Finite row-space tests for degree eleven. Run with Python 3.10+."""
from ast import literal_eval
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from seven import block_vectors, dot, restrict

P = 1_000_000_007
if not __debug__:
    raise RuntimeError("Enable assertions")


def insert(L, row):
    """Update an RREF basis of (pivot index, row) pairs."""
    z = list(row)
    for j, r in L:
        if z[j]:
            z = [(x-z[j]*y) % P for x, y in zip(z, r, strict=True)]
    i = next((k for k, t in enumerate(z) if t), None)
    if i is None:
        return L
    inverse = pow(z[i], -1, P)
    z = tuple(x*inverse % P for x in z)
    B = [(j, r if not r[i] else tuple((x-r[i]*y) % P for x, y in zip(r, z)))
         for j, r in L]
    return tuple(sorted(B + [(i, z)]))


def rref(rows):
    L = ()
    for x in rows:
        L = insert(L, x)
    return L


@lru_cache(None)
def simplex(n, k):
    if n == 0:
        return [()]
    return [(i,) + t for i in range(k+1) for t in simplex(n-1, k-i)]


def solutions(L, m, last_degree=1):
    """The first vertex is spatially zero. The last can be a whole block."""
    n = len(L[0][1])
    pivots = dict(L)
    assert 0 not in pivots and (last_degree == 1 or n-1 not in pivots)
    free = [j for j in range(1, n) if j not in pivots]
    eq = [(j, dot(r[:len(m)], m) % P, restrict(r, free)) for j, r in L]
    k = sum(m)
    for z in simplex(len(free), k):
        a = [0]*n
        for j, t in zip(free, z):
            a[j] = t
        total = sum(z) + (last_degree-1)*a[-1]
        if total > k:
            continue
        for j, b, row in eq:
            a[j] = (b - sum(x*y for x, y in zip(row, z))) % P
            total += a[j]
            if total > k:
                break
        else:
            a[0] = k-total
            yield tuple(a)


def independent_use(X, m, h):
    """Can the target use the unsplit atom h on independent support?"""
    A = [(1,)*len(X[0]) + (h[0],)]
    A.extend(x + (v,) for x, v in zip(X, h[1:], strict=True))
    for a in solutions(rref(A[1:]), m, h[0]):
        if a[-1]:
            S = [j for j, t in enumerate(a) if t]
            if len(rref(restrict(x, S) for x in A)) == len(S):
                return True
    return False


def extensions(X, h):
    """All possible row spaces for a split with rank gain <= d-2."""
    d = h[0]
    assert d in (2, 3)
    b = len(rref(X))
    by_row = [[x+z for z in product((0, 1), repeat=d) if sum(z) == v]
              for x, v in zip(X, h[1:], strict=True)]
    rows = sum(by_row, [])
    seen = set()
    for J in combinations(range(len(X)), b):
        if len(rref(X[j] for j in J)) < b:
            continue
        for A in product(*(by_row[j] for j in J)):
            new = list(zip(*A))[-d:]
            if new != sorted(new):
                continue
            L = rref(A)
            if L not in seen:
                seen.add(L)
                yield L, rows
            if d == 3:
                for x in rows:
                    K = insert(L, x)
                    if len(K) > b and K not in seen:
                        seen.add(K)
                        yield K, rows


def possible(L, m, s, allowed, bound):
    """Every solution of size s has rank s-1 and an allowed relation."""
    n = len(L[0][1])
    A = [(1,)*n] + [r for _, r in L]
    for a in solutions(L, m):
        S = tuple(j for j, t in enumerate(a) if t)
        if len(S) < s:
            return False
        if len(S) > max(s, len(A)):
            continue
        B = rref(restrict(x, S) for x in A)
        if len(B) == len(S):
            return False
        if len(S) == s:
            if len(B) != s-1:
                return False
            k, = set(range(s)) - set(dict(B))
            for f in range(1, bound+1):
                pairs = [(f, a[S[k]])]
                pairs.extend((((-f*r[k]+bound) % P)-bound, a[S[j]]) for j, r in B)
                if tuple(sorted(pairs)) in allowed:
                    break
            else:
                return False
    return True


def pairs(X):
    """A sufficient search for integral degree-two atoms, allowing repetitions."""
    n = len(X[0])
    known = {tuple(x[i]+x[j] for x in X)
             for i, j in combinations_with_replacement(range(n), 2)}
    for q in (2, 3, 4, 5):
        for J in combinations_with_replacement(range(n), 2*q):
            v = []
            for x in X:
                t = sum(x[j] for j in J)
                if t % q:
                    break
                v.append(t//q)
            else:
                if tuple(v) not in known:
                    known.add(tuple(v))
                    yield (2, *v)


def eliminate(X, m, h, allowed, counts, depth=0):
    assert independent_use(X, m, h)
    for L, rows in extensions(X, h):
        counts[depth] += 1
        if not possible(L, m, 7, allowed, 6):
            continue
        counts[depth, "pass"] += 1
        if depth >= 2:
            return False
        Y = tuple(x for x in rows if insert(L, x) == L)
        Y = tuple(zip(*dict.fromkeys(zip(*Y))))
        if not any(independent_use(Y, m, g) and
                   eliminate(Y, m, g, allowed, counts, depth+1) for g in pairs(Y)):
            return False
    return True


def signs(c, m):
    return {tuple(sorted(zip((sign*t for t in c), m))) for sign in (-1, 1)}


def inputs():
    for line in (HERE.parent / "eleven.txt").read_text().splitlines():
        if line.startswith("(("):
            state, rows = line.split(" possible rows: ")
            yield (*literal_eval(state), tuple(tuple(map(int, x)) for x in rows.split()))


def main():
    states = list(inputs())
    assert len(states) == 10
    allowed = set().union(*(signs(c, m) for c, m, X in states))
    print("state, first block degree, (tested, passed) at successive depths")
    for i in (7, 8, 9, 5, 0, 1, 2, 3, 4, 6):
        c, m, X = states[i]
        assert len(rref(X)) == 5
        h = next(g for r in sorted(block_vectors(c), key=sum)
                 if 2 <= sum(r) <= 3 and min(r) < 0
                 and independent_use(X, m, g := (sum(r), *(dot(x, r) for x in X))))
        counts = Counter()
        assert eliminate(X, m, h, allowed, counts), i
        allowed -= signs(c, m)
        print(i, h[0], [(counts[j], counts[j, "pass"]) for j in range(3)], flush=True)
    assert not allowed
    print("No seven-column minimum support survives.")


if __name__ == "__main__":
    main()
