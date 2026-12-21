"""All-degree reduction for strongly base orderable pairs on seven elements."""
from itertools import combinations, permutations

if not __debug__:
    raise RuntimeError("Enable assertions")

# Subsets of the ground set are seven-bit masks. Families of triples use 35 bits.
TRIPLES = tuple(i for i in range(128) if i.bit_count() == 3)
DISJOINT = {x: sum(1 << j for j, t in enumerate(TRIPLES) if not t & x)
            for x in range(128)}


def partitions(n):
    if not n:
        yield ()
        return
    b = 1 << (n-1)
    for p in partitions(n-1):
        for i in range(len(p)):
            yield p[:i] + (p[i] | b,) + p[i+1:]
        yield p + (b,)


def families(lines):
    yield ()
    for i, x in enumerate(lines):
        for f in families([y for y in lines[i+1:] if (y & x).bit_count() <= 1]):
            yield (x,) + f


def models():
    for classes in partitions(7):
        n = len(classes)
        if n < 4:
            continue
        # Work with lines on the simplification, then restore parallel copies.
        image = [sum(1 << i for i, C in enumerate(classes) if C & t) for t in TRIPLES]
        lines = [x for x in range(1 << n) if 3 <= x.bit_count() <= n-2]
        union = {x: sum(C for i, C in enumerate(classes) if x >> i & 1) for x in lines}
        transversal = sum(1 << i for i, t in enumerate(image) if t.bit_count() == 3)
        on_line = {x: sum(1 << i for i, t in enumerate(image) if t & x == t) for x in lines}
        for f in families(lines):
            bases = transversal
            for x in f:
                bases &= ~on_line[x]
            apex = bases
            for x in f:
                apex &= ~DISJOINT[union[x]]
            sparse = n == 7 and all(x.bit_count() == 3 for x in f)
            yield bases, (apex, sparse)


def strongly_orderable(bases):
    family = {x for i, x in enumerate(TRIPLES) if bases >> i & 1}
    for x, y in combinations(family, 2):
        J = [1 << i for i in range(7) if (x & ~y) >> i & 1]
        K = [1 << i for i in range(7) if (y & ~x) >> i & 1]
        # For triples, checking both directions of all single swaps suffices.
        if not any(all((x ^ a ^ b) in family and (y ^ a ^ b) in family
                       for a, b in zip(J, p)) for p in permutations(K)):
            return False
    return True


def main():
    data = {}
    for a, info in models():
        assert a and a not in data
        data[a] = info
    print("Labelled models", len(data))
    permutations_of_triples = [
        [1 << TRIPLES.index(sum(1 << p[j] for j in range(7) if t >> j & 1))
         for t in TRIPLES] for p in permutations(range(7))]
    seen, labelled, reps = set(), [], []
    for a in data:
        if a in seen:
            continue
        indices = [i for i in range(35) if a >> i & 1]
        orbit = {sum(p[i] for i in indices) for p in permutations_of_triples}
        assert orbit <= data.keys() and orbit.isdisjoint(seen)
        seen.update(orbit)
        if strongly_orderable(a):
            reps.append(a)
            labelled.extend(sorted(orbit))
    assert seen == data.keys()
    print("Strongly base orderable models and representatives", len(labelled), len(reps))
    small = apex = exceptional = 0
    unions = set()
    for a in reps:
        h, sparse_a = data[a]
        for b in labelled:
            g, sparse_b = data[b]
            if (a & b).bit_count() < 7:
                small += 1
            elif h & g:
                apex += 1
            else:
                assert sparse_a and sparse_b
                exceptional += 1
                unions.add(a & b)
    assert small + apex + exceptional == len(reps)*len(labelled)
    print("Pairs checked", len(reps)*len(labelled))
    print("Few common bases, common apex, sparse exceptions", small, apex, exceptional)
    print("Distinct labelled exceptional common-base families encountered", len(unions))


if __name__ == "__main__":
    main()
