"""Generate necessary conditions for a degree-eleven failure at support eight."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path

from splits import (HERE, block_vectors, dot, extensions, independent_use, insert, possible,
                    restrict, signs)
from seven import rank

BITS = [tuple((i >> j) & 1 for j in range(8)) for i in range(2, 256, 2)]


def coefficients(n=8, low=-14, target=0):
    if n == 1:
        if low <= target <= 14:
            yield (target,)
        return
    for v in range(max(low, target-14*(n-1)), min(14, target//n)+1):
        for suffix in coefficients(n-1, v, target-v):
            yield (v,) + suffix


def patterns():
    for c in coefficients():
        if c[-1] < 2 or c.count(0) > 2 or c > tuple(-i for i in reversed(c)) or gcd(*c) > 1:
            continue
        sums = [0]
        for v in c[1:]:
            sums += [a+v for a in sums]
        X = tuple(x for x, v in zip(BITS, sums[1:], strict=True) if not v)
        if rank(X) == 6:
            yield c, X


def profiles(c, extras=3):
    odd = {i for i, t in enumerate(c) if t % 2}
    for sel in combinations_with_replacement(range(8), extras):
        m = tuple(1+sel.count(i) for i in range(8))
        if any(c[i] == c[i+1] and m[i] > m[i+1] for i in range(7)):
            continue
        if 2*len(odd.intersection(sel)) < len(odd):
            continue
        if any(min(u+sign*v for u, v in zip(m, c)) == 0 for sign in (-1, 1)):
            continue
        yield m


def options(c, extras=3):
    """Enumerate a sufficient list of block combinations once per relation."""
    H = [r for r in block_vectors(c) if min(r) < 0 and sum(r) <= 5]

    def visit(start, budget, size, groups, used):
        if groups:
            for t in range(1+sum(u for r, u in groups)):
                cost = tuple(y+t*z for y, z in zip(used, c))
                if sum(max(0, x-1) for x in cost) <= extras and sum(x > 0 for x in cost) >= size:
                    yield cost, groups
        for j in range(start, len(H)):
            r = H[j]
            if size+sum(r) <= 8:
                for u in range(1, budget//sum(r)+1):
                    yield from visit(j+1, budget-u*sum(r), size+sum(r),
                                     groups+((r, u),), tuple(i+u*k for i, k in zip(used, r)))
    yield from visit(0, 8+extras, 0, (), (0,)*8)


def groups(left, blocks):
    retained = tuple((tuple(int(i == j) for j in range(8)), t)
                     for i, t in enumerate(left) if t)
    return retained + blocks


def moves(m, opts):
    ties = set()
    for cost, blocks in opts:
        left = tuple(u-v for u, v in zip(m, cost))
        if min(left) < 0:
            continue
        G = groups(left, blocks)
        size = sum(sum(r) for r, t in G)
        if size < 8 or (size == 8 and sum(sum(r) for r, t in G if t > 1) < 2):
            return None
        if size == 8:
            ties.add(G)
    return sorted(ties)


def compatible(exe, states, moves_for):
    lines = [str(len(states))]
    for (c, m), X in states.items():
        rows = [x for x in BITS if not dot(x, c)]
        mask = sum(1 << i for i, x in enumerate(rows) if x in X)
        assert mask.bit_count() == len(X)
        L = moves_for[c, m]
        lines.append(" ".join(map(str, c+m+(mask, len(L)))))
        for G in L:
            lines.append(str(len(G)))
            for r, t in G:
                lines.append(" ".join(map(str, (t,)+r)))
    result = run([exe], input="\n".join(lines)+"\n", text=True, capture_output=True, check=True)
    print("compatibility iterations (states, rows)", result.stderr.splitlines(), flush=True)
    keys = list(states)
    out = {}
    for line in result.stdout.splitlines():
        i, mask = map(int, line.split())
        c, m = keys[i]
        rows = [x for x in BITS if not dot(x, c)]
        Y = tuple(x for j, x in enumerate(rows) if (mask >> j) & 1)
        assert rank(Y) == 6 and set(Y) <= set(states[c, m])
        out[c, m] = Y
    return out


def maximizers(states):
    out, moves_for = {}, {}
    for (c, m), X in states.items():
        if max(m) != 2:
            continue
        doubles = tuple(i for i, t in enumerate(m) if t == 2)
        odd = tuple(t % 2 for t in c)
        ties = []
        if 2*sum(restrict(odd, doubles)) == sum(odd):
            X = tuple(x for x in X if sum(restrict(x, doubles)) in (1, 2)
                      or dot(x, odd) in (0, sum(odd)))
            # The parity replacement preserves maximality.
            r = tuple((a-b)//2 for a, b in zip(odd, c))
            ties.append(groups(tuple(a-b for a, b in zip(m, odd)), ((r, 2),)))
        if rank(X) == 6:
            out[c, m] = X
            moves_for[c, m] = ties
    return out, moves_for


def second_pair(X, m, allowed):
    """Use additional integral half-sums exposed by the first split."""
    Y = tuple(zip(*dict.fromkeys(zip(*X))))
    n = len(Y[0])
    known = {tuple(x[i]+x[j] for x in Y)
             for i, j in combinations_with_replacement(range(n), 2)}
    for J in combinations(range(n), 4):
        t = tuple(sum(x[i] for i in J) for x in Y)
        if any(a % 2 for a in t):
            continue
        h = (2, *(a//2 for a in t))
        if h[1:] in known or not independent_use(Y, m, h):
            continue
        if not any(possible(L, m, 8, allowed, 14) for L, rows in extensions(Y, h)):
            return False
    return True


def pair_filter(states, allowed):
    out = {}
    tested = 0
    for (c, m), X in states.items():
        for r in block_vectors(c):
            if sum(r) != 2 or min(r) >= 0:
                continue
            h = (2, *(dot(x, r) for x in X))
            if not independent_use(X, m, h):
                continue
            tested += 1
            keep = set()
            for L, rows in extensions(X, h):
                if possible(L, m, 8, allowed, 14):
                    Y = tuple(x for x in rows if insert(L, x) == L)
                    if second_pair(Y, m, allowed):
                        keep.update(x[:8] for x in Y)
            X = tuple(x for x in X if x in keep)
            if rank(X) < 6:
                break
        if rank(X) == 6:
            out[c, m] = X
    print("pair tests, remaining states", tested, len(out), flush=True)
    return out


def main():
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"compatibility"
        run(["c++", "-std=c++17", "-O3", HERE/"compatibility.cpp", "-o", exe], check=True)
        states, moves_for = {}, {}
        n = count = 0
        for c, X in patterns():
            n += 1
            opts = list(options(c))
            for m in profiles(c):
                count += 1
                L = moves(m, opts)
                if L is not None:
                    states[c, m] = X
                    moves_for[c, m] = L
        print("relations, profiles, after direct reductions", n, count, len(states), flush=True)
        states = compatible(exe, states, moves_for)
        allowed = set().union(*(signs(c, m) for c, m in states))
        states = pair_filter(states, allowed)
        states = compatible(exe, states, moves_for)
        allowed = set().union(*(signs(c, m) for c, m in states))
        best, ties = maximizers(states)
        print("maximizer candidates", len(best), flush=True)
        best = compatible(exe, best, ties)
        best = pair_filter(best, allowed)
        best = compatible(exe, best, ties)
        print("remaining necessary patterns", len(best))
        for (c, m), X in best.items():
            print((c, m), "possible rows:", " ".join("".join(map(str, x)) for x in X))


if __name__ == "__main__":
    main()
