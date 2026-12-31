"""Local exact checks of the pairing argument. Only the standard library."""
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def k4():
    # u,v = 4,5 and four shared labels 0,1,2,3. Force only the
    # contracted pairings and survival after contracting u and v.
    labels = range(4)
    triples = [frozenset(t) for t in combinations(range(6), 3)]
    known = {frozenset((4, 5, i)) for i in labels}
    absent = set()
    for u, pairs in [(4, [(0, 1), (2, 3)]), (5, [(0, 2), (1, 3)])]:
        for i, j in combinations(labels, 2):
            (absent if (i, j) in pairs else known).add(frozenset((u, i, j)))
    unknown = [t for t in triples if t not in known | absent]
    assert len(unknown) == 4

    def exchange(bases):
        for a, b in product(bases, repeat=2):
            for e in a-b:
                if not any((a-{e}) | {f} in bases for f in b-a):
                    return False
        return True

    extensions = []
    for bits in product((False, True), repeat=4):
        bs = known | {t for t, bit in zip(unknown, bits) if bit}
        if exchange(bs):
            extensions.append(bs)
    only, = extensions
    assert len(only) == 16

    edges = list(combinations(range(4), 2))

    def spans(t):
        vertices = {0}
        for _ in range(3):
            for i in t:
                a, b = edges[i]
                if a in vertices or b in vertices:
                    vertices.update((a, b))
        return len(vertices) == 4

    trees = {t for t in triples if spans(t)}
    isomorphisms = sum({frozenset(p[i] for i in t) for t in only} == trees
                       for p in permutations(range(6)))
    assert isomorphisms
    a = frozenset(edges.index(e) for e in ((0, 1), (1, 2), (2, 3)))
    b = frozenset(range(6))-a
    assert a in trees and b in trees
    for e in ((0, 1), (2, 3)):
        u = edges.index(e)
        assert [edges[v] for v in b if (a-{u}) | {v} in trees
                and (b-{v}) | {u} in trees] == [(0, 3)]
    print("minor patterns", 2**len(unknown), "matroids", len(extensions),
          "isomorphisms to M(K4)", isomorphisms)


def losses():
    count = 0
    for j in (1, 2, 3):
        part = {0, j}
        for d in (2, 3, 4):
            for h in range(-1, 5):
                for state in combinations(range(6), d):
                    z = set(state) & set(range(4))
                    a, b = int(4 in state), int(5 in state)
                    rank = int(bool(z & part))+int(bool(z-part))
                    loss = len(z)+a-min(h, rank+a)
                    if h <= 1:
                        assert loss == d-b-h
                    elif h == 2 and d == 4:
                        assert loss == d-b-2
                    else:
                        assert 2*loss <= len(z)
                        if h == 2 and d == 3:
                            assert loss == 1-b+int(b and not a and rank == 1)
                    count += 1
    print("pairing loss checks", count)


if __name__ == "__main__":
    k4()
    losses()
