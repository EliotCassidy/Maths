"""Exact integer checks. Run with the path to the compiled SBO verifier."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import sys

assert __debug__
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'seven'))
from check import bits, controls, rank, sbo


def atoms(b):
    while b:
        yield b & -b
        b &= b-1


def edges(A, B, family):
    # Union of ALL strong orderings. Partial xors are switches.
    out = set()
    for Y in permutations(atoms(B & ~A)):
        pairs = tuple(i | j for i, j in zip(atoms(A & ~B), Y))
        switches = [0]
        for pair in pairs:
            switches += [v ^ pair for v in switches]
        if all(A ^ d in family and B ^ d in family for d in switches):
            out.update(pairs)
    assert out or A == B
    return out


def components(n, edges):
    parts = {1 << i for i in range(n)}
    for e in edges:
        meet = {p for p in parts if p & e}
        parts.difference_update(meet)
        parts.add(sum(meet))
    return frozenset(parts)


def split(n, tight):
    parts = {2**n-1}
    for t in tight:
        parts = {q for p in parts for q in (p & t, p & ~t) if q}
    return frozenset(parts)


def certify(n, mats, degrees):
    V = sorted(mats[0] & mats[1])
    print('common bases', len(V))
    data = []
    for M in mats:
        sbo(n, sorted(M), 1)
        # Tightness at a mean is equivalent to tightness on every row.
        tight = {b: 0 for b in V}
        for t in range(1, 1 << n):
            cap = max((b & t).bit_count() for b in M)
            for b in V:
                if (b & t).bit_count() == cap:
                    tight[b] |= 1 << t
        graphs = {(a, b): edges(a, b, M)
                  for a, b in combinations_with_replacement(V, 2)}
        data.append((tight, graphs))
    for k in degrees:
        # Base k+1 avoids carries, so equality is exact in every coordinate.
        key = {a: sum((k+1)**i for i in range(n) if a >> i & 1) for a in V}
        fibres = defaultdict(list)
        for A in combinations_with_replacement(V, k):
            fibres[sum(key[a] for a in A)].append(A)
        cache = {}
        def blocks(mask):
            if mask not in cache:
                cache[mask] = split(n, (b.bit_length()-1 for b in atoms(mask)))
            return cache[mask]
        count = weak = bad = 0
        for fibre in fibres.values():
            expected = []
            for tight, graph in data:
                eq = tight[fibre[0][0]]
                for a in fibre[0]:
                    eq &= tight[a]
                expected.append(blocks(eq))
                union = set()
                for A in fibre:
                    for p in combinations(A, 2):
                        union.update(graph[p])
                assert components(n, union) == expected[-1]
            success = 0
            for A in fibre:
                count += 1
                if all(components(n, set().union(*(g[p] for p in combinations(A, 2)))) == e
                       for (_, g), e in zip(data, expected)):
                    success += 1
                else:
                    weak += 1
            if not success:
                bad += 1
                if bad == 1:
                    print('first fibre with no single witness', fibre, expected)
        print('degree', k, 'targets', len(fibres), 'decompositions', count,
              'single failures', weak, 'no single witness', bad)


def trans(s):
    return sum(1 << (2*i+int(c)) for i, c in enumerate(s))


def example():
    triples = {b for b in range(64) if b.bit_count() == 3}
    m = triples - set(map(trans, ['000','011','101']))
    l = {trans(''.join(s)) for s in product('01',repeat=3)}
    certify(6, (m,l), range(2, 9))
    V = sorted(m & l)
    assert len(V) == 5
    a, b = map(trans, ('001','110'))
    assert rank([(1,)+bits(v,6) for v in V]) == 4
    for k in (2, 3, 5, 12, 31):
        w = [i*(k-1)+j for i,j in zip(bits(a,6), bits(b,6))]
        decomps = [A for A in combinations_with_replacement(V, k)
                   if list(map(sum,zip(*(bits(t,6) for t in A)))) == w]
        assert decomps == [tuple(sorted([a]*(k-1)+[b]))]
        for t in range(1,63):
            assert sum(x for i,x in enumerate(w) if t >> i & 1) < k*max(
                (v & t).bit_count() for v in m)
        print('three pairs, degree', k, 'unique decomposition, face dimension 3')


def two_witnesses():
    m = {b for b in range(64) if b.bit_count() == 3} - {35,21,14}
    l = {b for b in range(64) if all((b & t).bit_count() == 1 for t in (5,18,40))}
    sbo(6, sorted(m), 1)
    sbo(6, sorted(l), 1)
    assert m & l == {11,52,25,38,49,28}
    pairs = {(11,52): {17,34,12}, (25,38): {33,10,20},
             (11,25): {18}, (11,38): {33,12}}
    def mask(s):
        return sum(1 << (int(i)-1) for i in s)
    assert {mask(t) for t in ('126','135','234')} == {35,21,14}
    assert [mask(t) for t in ('124','356','145','236','156','345')] == [11,52,25,38,49,28]
    # Audit both columns of the table independently of the integer masks.
    for (a,b), (blocked,allowed) in zip(pairs, [
            ('46 16 13', '15 26 34'), ('13 34 46', '16 24 35'),
            ('', '25'), ('13 46', '16 34')], strict=True):
        barred = {u|v for u in atoms(a & ~b) for v in atoms(b & ~a)
                  if a ^ u ^ v not in m or b ^ u ^ v not in m}
        assert barred == set(map(mask,blocked.split()))
        assert edges(a,b,m) == pairs[a,b] == set(map(mask,allowed.split()))
    assert components(6, pairs[11,52] | pairs[25,38]) == {63}
    assert components(6, pairs[11,52]) == {17,34,12}
    assert components(6, pairs[25,38] | pairs[11,25] | pairs[11,38]) == {33,30}
    assert rank([(1,)+bits(t,6) for t in m & l]) == 4
    for k in (2,3,6,12,31):
        # A count vector on the six common vertices, with no row ordering.
        V = [11,52,25,38,49,28]
        w = tuple((k-1)*i+j for i,j in zip(bits(11,6), bits(52,6)))
        for t in range(1,63):
            assert sum(x for i,x in enumerate(w) if t >> i & 1) < k*max(
                (v & t).bit_count() for v in m)
        coords = [tuple(i for i,v in enumerate(V) if v>>j&1) for j in range(6)]
        sols = set()
        for bars in combinations(range(k+5), 5):
            c = tuple(b-a-1 for a,b in zip((-1,)+bars,bars+(k+5,)))
            if all(sum(c[i] for i in I) == x for I,x in zip(coords,w)):
                sols.add(c)
        assert sols == {(k-1,1,0,0,0,0),(k-2,0,1,1,0,0)}
        print('degree', k, 'two decompositions, neither recovers the first lattice alone')


def nine():
    flags = (root/'nine/small.txt').read_text().split()[7]
    assert len(flags) == 126 and set(flags) == {'0', '1'}
    m = {b for b,f in zip((b for b in range(512) if b.bit_count()==4),flags) if f=='1'}
    l = {sum(1 << int(j) for i,j in enumerate('013458267') if x >> i & 1) for x in m}
    certify(9, (m,l), [2,3])


if __name__ == '__main__':
    controls()
    example()
    two_witnesses()
    nine()
