"""Exact necessary-condition screen on projected matroid pairs.
All sets of triples are encoded by bit sets with one bit per triple mask.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "whole"))
from check import rank_three

assert __debug__
C, A, B, D = 15, 16, 32, 63
V = [1, 2, 4, 8]
triples = [x for x in range(64) if x.bit_count() == 3]
edges = [x for x in range(16) if x.bit_count() == 2]
matchings = [(e, C ^ e) for e in edges if e & 1]


def bit(x):
    return 1 << x


def mask(it):
    return sum(map(bit, it))


def members(s):
    return [x for x in triples if s & bit(x)]


def local(x):
    # Complement the real edge, exchange singleton and triple,
    # keep the mixed type on changing sides.
    return (x & (A | B)) | (C ^ (x & C)) if x & C in edges else D ^ x


def flip(s):
    return mask(local(x) for x in members(s))


def covers(s):
    any_one, every = 0, D
    for x in members(s):
        any_one |= x
        every &= x
    return any_one == D and every == 0


mixed = mask(e | a for e in edges for a in (A, B))
unmixed = mask(triples) ^ mixed
ordinary = {x: mask(y for y in triples if (x & y).bit_count() == 1) for x in triples}
by_edge = {e: bit(A | e) | bit(B | e) for e in edges}
paired = {e: mask(y for y in triples if (y & e).bit_count() <= (y & (C ^ e)).bit_count())
          for e in edges}


def possible_projections():
    seen = set()
    for r, _ in rank_three():
        if any(not r[x] or r[D ^ x] != 3 for x in V+[A, B]):
            continue
        bs = mask(x for x in triples if r[x] == 3)
        assert bs not in seen
        seen.add(bs)
        # Circuit-hyperplanes. Required on the obstructing side opposite
        # any successful candidate for a type (i) obstruction.
        ch = mask(x for x in triples if r[x] == 2 and
                  all(r[x ^ z] == (2 if x & z else 3) for z in V+[A, B]))
        # Two necessary consequences of a free symbol in a face summand.
        both = any(ch & bit(C ^ i) and ch & bit(A | B | j) for i in V for j in V if i != j)
        if both and bs & mixed != mixed:
            continue
        # If both Q pairs span and neither extends with alpha, two
        # circuits through alpha either give a real parallel pair or
        # put all real elements in its rank-two summand.
        if (all(r[e] == 2 for e in edges) and any(bs & bit(A | e) for e in edges)
                and any(all(bs & bit(B | e) and not bs & bit(A | e) for e in m)
                        for m in matchings)):
            continue
        yield bs, ch
    assert len(seen) == 941


@lru_cache(None)
def options(s):
    # Base conditions before assigning the obstructing side.
    choices = []
    for x in members(s):
        e = x & C
        can1 = not s & bit(D ^ x) and covers(s & ordinary[x])
        can2 = e in edges and covers(s & paired[e])
        if not can1 and not can2:
            return None
        choices.append((x, bool(can1), bool(can2)))
    return choices


def switch_possible(bs, s, e):
    allowed = s & paired[e]
    if allowed & unmixed:
        return True
    # If two other matchings are available we do not use the switch test.
    remaining = [m for m in matchings if e not in m]
    available = [m for m in remaining if any(s & by_edge[g] for g in m)]
    if len(available) == 2:
        return True
    if not available or not all(s & by_edge[g] for g in available[0]):
        return False
    missing, = [m for m in remaining if m not in available]
    return all(bs & by_edge[g] for g in missing)


def free_side(bs):
    return not bs & unmixed and all(bool(bs & bit(A | e)) == bool(bs & bit(B | e))
                                   for e in edges)


def survives(s, sides, choices):
    # Each side can have at most one pairing. The empty tuple
    # leaves the corresponding side without a pairing.
    inert = [free_side(bs) for bs, _ in sides]
    tests = []
    for x, can1, can2 in choices:
        e = x & C
        os, ps = [], []
        for i, (bs, ch) in enumerate(sides):
            if inert[i]:
                continue
            if can1 and ch & bit(D ^ x):
                if e in edges and not s & unmixed:
                    # Opposite state of the same type is present in
                    # the optimal split. Both crosses work on this side.
                    if not all(bs & bit((x & ~C) | g) for g in edges if g not in (e, C ^ e)):
                        continue
                os.append(i)
            if can2 and switch_possible(bs, s, e):
                ps.append(i)
        if not (os or ps):
            return False
        tests.append((x, e, os, ps))
    for pick in product([()]+matchings, repeat=2):
        def viable(x, e, os, ps):
            if any(e in pick[i] for i in ps):
                return True
            for i in os:
                # A P obstruction has all positive private elements
                # inside the indicated hyperplane, ruling out crossing
                # pairings on the same side.
                if e in edges and x & A and not s & unmixed and pick[i] and e not in pick[i]:
                    continue
                return True
            return False
        if all(viable(*test) for test in tests):
            return True
    return False


def main():
    first = list(possible_projections())
    second = [(flip(bs), flip(ch)) for bs, ch in first]
    count = Counter()
    for a, b in product(first, second):
        count['pairs'] += 1
        s = a[0] & b[0]
        if not covers(s):
            continue
        count['interior'] += 1
        choices = options(s)
        if choices is None:
            continue
        count['local'] += 1
        if survives(s, (a, b), choices):
            count['survive'] += 1
            if count['survive'] < 4:
                print('inspect', members(s), members(a[0]), members(b[0]))
    print('candidate projections per side', len(first), 'ordered pairs', dict(sorted(count.items())),
          'survivors', count['survive'])
    assert count['survive'] == 0


if __name__ == '__main__':
    main()
