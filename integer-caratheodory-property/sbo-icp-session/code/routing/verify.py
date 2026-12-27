"""Nonbase conflicts, rank-three minors, cuts and a four-block replay."""
from collections import Counter
from itertools import combinations, product
from math import prod
from seed import A, B, H, J, contract, retain, perm, records, star
from mlib import affdim, components, rank_table, relabel, uniform

if not __debug__:
    raise RuntimeError("Enable assertions")


def rigid(F, rows):
    ranks = rank_table(9, sorted(F))
    assert components(9, sorted(F)) == 1
    assert {(s, ranks[s]) for s in range(1, 511)
            if all(ranks[s ^ (1 << j)] == ranks[s] + 1 - (s >> j & 1)
                   for j in range(9))} == set(map(tuple, rows))
    for i, j in combinations(range(9), 2):
        assert len({(v >> i & 1, v >> j & 1) for v in F}) == 4
    for s in range(1, 256):
        if not 2 <= s.bit_count() <= 7:
            continue
        levels = {}
        for v in F:
            levels.setdefault((s & v).bit_count(), []).append(v)
        def rectangular(k):
            V = levels[k]
            return len(V) == len({v & s for v in V}) * len({v & ~s for v in V})
        assert not all(rectangular(k) for k in levels)
        assert not any(rectangular(k) for k in levels if min(levels) < k < max(levels))


def minor(F, forbidden, c, keep):
    assert not c & keep
    pts = [1 << i for i in range(keep.bit_length()) if keep >> i & 1]
    triples = {sum(t) for t in combinations(pts, 3)}
    bases = {t for t in triples if (c | t) in F}
    assert bases and all((c | t) in forbidden for t in triples-bases)
    lines = set()
    for a, b in combinations(pts, 2):
        assert any((a | b) & t == (a | b) for t in bases)
        lines.add(sum(x for x in pts if (a | b | x) not in bases))
    excess = sum(s.bit_count()-2 for s in lines)
    assert excess > len(pts)-3
    print('minor', c, keep, 'long lines', sorted(s for s in lines if s.bit_count() > 2),
          'excess', excess, 'limit', len(pts)-3)


def conflicts(name, n, r, X, Y, minors):
    Q = X & Y
    assert affdim(sorted(Q), n) == n-1
    missing = set(uniform(r, n))-Q
    # A conflict has a common base containing the intersection and
    # another common base contained in the union.
    down = {v ^ (1 << i) for v in Q for i in range(n) if v >> i & 1}
    up = {v | (1 << i) for v in Q for i in range(n) if not v >> i & 1}
    adj = {v: set() for v in missing}
    for v, w in combinations(missing, 2):
        if (v & w) in down and (v | w) in up:
            adj[v].add(w)
            adj[w].add(v)
    unseen, pieces = set(missing), []
    while unseen:
        vertices = [unseen.pop()]
        for v in vertices:
            for w in adj[v] & unseen:
                vertices.append(w)
                unseen.remove(w)
        pieces.append(set(vertices))
    main = max(pieces, key=len)
    assert len(main) == (36 if n == 9 else 492)
    assert not (main - (X ^ Y))
    assert all((v in X) != (w in X) for v in main for w in adj[v])
    print(name, 'common', len(Q), 'missing', len(missing), 'largest', len(main),
          'edges there', sum(len(adj[v]) for v in main)//2,
          'colour sizes', len(main-X), len(main-Y))
    for mat, (c, keep) in zip((X, Y), minors):
        assert c.bit_count() == r-3
        minor(Q | (mat & main), main-mat, c, keep)


def block(i, y, z, tree):
    """Enumerate local outputs by the two actual block modifications."""
    loss = i < 4 and i in y
    gain = i > 1 and i-1 in y
    first = {(a & ~1 if loss else a) | (2 if gain else 0)
             for a in A if (not loss or a & 1) and (not gain or not a & 2)}
    incident = sorted(e for e in tree if i in e)
    second = set(B)
    for j, e in enumerate(incident):
        if e not in z:
            continue
        mark = 4 << j
        if e[0] == i:
            second = {v ^ mark for v in second if v & mark}
        else:
            second = {v | mark for v in second if not v & mark}
    return first & second


def four():
    tree = [(2, 4), (1, 4), (1, 3)]
    def subsets(seq):
        return [set(s) for j in range(len(seq)+1) for s in combinations(seq, j)]
    def change(L, i):
        return sum((v == i)-(u == i) for u, v in L)
    # Independent route counts by the matching graphs in the two cover jobs.
    stars = [star(i) for i in (0, 1)]
    for high, (_, (M, N), _) in enumerate(stars):
        tags = Counter(a >> 9 for a in M & N)
        assert tags == {0: 90, 1: 25, 2: 27 if high else 25, 4: 25 if high else 22}
        print('high' if high else 'low', 'turn counts', [tags[j] for j in (0, 1, 2, 4)])
    count, directions = 0, set()
    for z, y in product(subsets(tree), subsets([1, 2, 3])):
        if any(change(z, i) != change([(a, a+1) for a in y], i) for i in range(1, 5)):
            continue
        assert len(z) <= 1
        sizes = []
        for i in range(1, 5):
            high = i >= 3
            inc = sorted(e for e in tree if i in e)
            E, (M, N), _ = stars[high]
            tag = 0
            if i-1 in y and i in y:
                tag = 1 << 9
            for j, e in enumerate(inc):
                if e in z:
                    assert not tag
                    tag = 1 << (10+j)
            out = set()
            for a in M & N:
                if a & ~511 != tag:
                    continue
                value = a & 511
                if tag == 512:
                    value |= 2
                elif tag and high:
                    value |= 2 | (1 << E[tag.bit_length()-1][0])
                out.add(value)
            assert out == block(i, y, z, tree) and out
            sizes.append(len(out))
        count += prod(sizes)
        if z:
            directions.update(z)
        print('transfer', sorted(z), 'local sizes', sizes)
    assert directions == set(tree) and count == 68906250
    print('four blocks, common', count)


if __name__ == "__main__":
    rigid(A, H)
    rigid(B, J)
    conflicts("seed", 9, 4, A, B, [(contract, retain), [relabel([s], perm)[0] for s in (contract, retain)]])
    conflicts("G", 13, 6, records["G"][0][0], records["G"][1][0],
              [(162, 4893), (6400, 1786)])
    four()
