"""Local, exact rank-test check for the six-symbol slice."""
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "whole"))
from middle import four_ranks

assert __debug__
C, A, B = 15, 16, 32
D = C | A | B
triples = [x for x in range(64) if x.bit_count() == 3]


def classify(cr, h, r, w, state, delta):
    if delta[state] <= 1:
        return 'unit or zero'
    if delta[state] != 2:
        return None
    e = state & C
    f = C ^ e
    if e.bit_count() == 2:
        if (w == f and cr[e] == cr[f] == 1 and cr[C] == 2 and h >= 2
                and all(cr[1 << j] == 1 for j in range(4))):
            assert all(delta[x] > 0 for x in triples
                       if (x & e).bit_count() > (x & f).bit_count())
            return 'paired'
        if state & A:
            if w != f or r[w] != h-1 or not all(
                    r[w | (e & (1 << j))] == h for j in range(4) if e >> j & 1):
                return None
        elif w != 31 or h != 2 or r[e] or r[f] != 2:
            return None
    if all(delta[x] >= (x & state).bit_count()-1 for x in triples):
        return 'ordinary'
    return None


def dominates(p, q):
    return all(a >= b for a, b in zip(p, q))


def check():
    ranks = set(four_ranks())
    assert len(ranks) == 68
    counts = Counter()
    for cr in sorted(ranks):
        for h in range(6):
            r = [min(h, cr[m & C]+int(bool(m & A))) for m in range(32)]
            for state in triples:
                # After subtracting lambda at state, write b' as a sum of
                # residual triples. Compare coefficients of lambda and each
                # such triple in the required lower bound on q*r(S)-y(S).
                basic, other = [], []
                for w in range(32):
                    delta = {x:r[w]-r[x & 31]+(x & (31 ^ w)).bit_count()
                             for x in triples}
                    assert min(delta.values()) >= 0
                    kind = classify(cr, h, r, w, state, delta)
                    vec = ((state & 31).bit_count()-r[state & 31],) + tuple(
                        (x & w).bit_count()-r[w] for x in triples)
                    if kind:
                        basic.append(vec)
                        counts[kind] += 1
                    else:
                        other.append(vec)
                # The original private total gives a separate bound.
                floor = tuple(3-h-int(bool(x & B)) for x in [state]+triples)
                for vec in other:
                    if any(dominates(b, vec) for b in basic):
                        counts['rank dominated'] += 1
                    else:
                        assert dominates(floor, vec), (cr, h, state, vec)
                        counts['private dominated'] += 1
    assert sum(counts.values()) == 68*6*20*32
    print('rank inequalities', sum(counts.values()), dict(sorted(counts.items())))


if __name__ == '__main__':
    check()
