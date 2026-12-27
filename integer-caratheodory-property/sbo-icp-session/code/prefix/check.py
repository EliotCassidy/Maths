"""Finite checks for the prefix obstruction. Only integer arithmetic."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ngam'))
from mlib import ag23, principal, product_sep, saturated

if not __debug__:
    raise RuntimeError("Enable assertions")

P = ag23()
lines = (7, 56)
simplex = (11, 100, 400, 13, 14, 19, 25, 35, 131)


def attached(H):
    n, B = 9, P
    for line in H:
        n, B = principal(n+1, [b | (1 << n) for b in B], (1 << n) | line)
    return B


def check_cuts():
    assert len(P) == 72 and all(line not in P for line in lines)
    assert sum(simplex[:3]) == 511 and simplex[0] | simplex[1] | simplex[2] == 511
    assert set(simplex) <= set(P) and saturated(simplex, 9) == (True, 1)
    for k in range(3):
        for H in product(lines, repeat=k):
            n, B = 9+2*k, attached(H)
            cuts = [s for s in range(1 << n) if (s & 511).bit_count() <= 4
                    and s.bit_count() >= 2 and product_sep(n, B, s)]
            expected = [3 << (9+2*i) for i in range(k)]
            if k == 2 and H[0] == H[1]:
                expected.append(15 << 9)
            assert cuts == expected
            print('lines', H, 'bases', len(B), 'cuts', cuts)


def tree(d):
    p = 2*d-2
    edges = [(0, 0), (0, p), (p, 0)]
    for i in range(1, p):
        j = 0 if i <= d-2 else p
        edges.extend([(i, j), (j, i)])
    return edges


def symbol(t, bit):
    return 1 << (2*t + bit)


def word(p, i, j):
    return sum(symbol(t, t < i) + symbol(p+t, t >= j) for t in range(p))


def transversal(d):
    """Match the compulsory tokens and selected symbols to all right slots."""
    p = 2*d-2
    edges = tree(d)
    m = 4*p
    neighbors = [[] for _ in range(3*p+1)]
    for t in range(p):
        for bit in (0, 1):
            node = t+1-bit
            neighbors[node].append(2*t+bit)
            neighbors[p+1+2*t+bit] += [2*p+2*t+bit, m+node]
    for i, j in edges:
        neighbors[i].append(m+j)
    S = {0}
    for slot in sorted(neighbors, key=len):
        S = {b | (1 << e) for b in S for e in slot if not (b >> e & 1)}
    tokens = ((1 << (p+1))-1) << m
    return sorted(b ^ tokens for b in S if b & tokens == tokens)


def pair_bases(b):
    return [sum(symbol(t, bit) for t, bit in enumerate(bits))
            for bits in product(range(2), repeat=b)]


def check_tree(d, B):
    p = 2*d-2
    Q = sorted(set(B).intersection(pair_bases(2*p)))
    assert Q == sorted(word(p, i, j) for i, j in tree(d))
    assert saturated(Q, 4*p) == (True, 1)
    w = [sum(b >> t & 1 for b in Q) for t in range(4*p)]
    assert min(min(v, len(Q)-v) for v in w) == d
    print('tree', d, 'T bases', len(B), 'simplex', len(Q), 'counts', w)


def cuts(d):
    """For each deleted edge, form the difference of the endpoint totals."""
    p = 2*d-2
    E = tree(d)
    for edge in E:
        L, R = {edge[0]}, set()
        for _ in E:
            for i, j in E:
                if (i, j) != edge:
                    if i in L:
                        R.add(j)
                    if j in R:
                        L.add(i)
        assert edge[1] not in R
        yield [(0 in L)-(0 in R)] + [
            (t in L)-(t-1 in L) for t in range(1, p+1)
        ] + [(t-1 in R)-(t in R) for t in range(1, p+1)]


def check_interior(B):
    A = attached([7]*4+[56]*4)
    spanning = set(B)
    for _ in range(3):
        spanning.update(b | (1 << t) for b in list(spanning) for t in range(16))
    Q = {v for v in A if (v >> 9) in spanning and
         any((v & 511) & ~a == 0 for a in P)}
    Z = [word(4, i, j) for i, j in tree(3)]
    assert len(A) == 67584 and len(Q) == 15151
    assert {v for v in Q if (v >> 9).bit_count() == 8} == {
        (z << 9) | a for z in Z for a in P}
    print('first bases', len(A), 'common', len(Q), 'product face', len(Z)*len(P))
    support = [(z << 9) | simplex[i//3] for i, z in enumerate(Z)]
    support += [(Z[0] << 9) | a for a in simplex[1:]]
    support += [((Z[0] | (3 << (2*t))) << 9) | (9 if t < 4 else 3) for t in range(8)]
    weights = [80]*9+[1]*16
    assert set(support) <= Q and len(support) == 25
    assert saturated(support, 25) == (True, 1)
    k = sum(weights)
    w = [sum(a*(v >> t & 1) for a, v in zip(weights, support)) for t in range(25)]
    least = min(min(v, k-v) for v in w)
    print('index 1, degree', k, 'minimum', least, 'w', w)

    def form(f, mass, coords):
        extra = sum(coords)-8*mass
        return f[0]*mass + sum(c*coords[2*t+int(t < 4)]
                               for t, c in enumerate(f[1:])) + 3*extra

    F = list(cuts(3))
    caps = [form(f, k, w[9:]) for f in F]
    assert max(caps) == 118 and least == 240 and k == 736
    for v in Q:
        a = v >> 9
        values = [form(f, 1, [(a >> t) & 1 for t in range(16)]) for f in F]
        assert min(values) >= 0
        if a.bit_count() == 8:
            assert values == [int(a == z) for z in Z]
        else:
            assert a.bit_count() > 8
    print('valid row totals', caps, 'off-face mass at most', sum(w[9:])-8*k)
    assert 2*max(max(caps), sum(w[9:])-8*k) < least


if __name__ == '__main__':
    B = transversal(3)
    if sys.argv[1:] == ['--bases']:
        for n, L in [(9, P), (16, B), (16, pair_bases(8))]:
            print(n, len(L), *L)
    else:
        assert len(sys.argv) == 1
        check_cuts()
        check_tree(3, B)
        check_interior(B)
