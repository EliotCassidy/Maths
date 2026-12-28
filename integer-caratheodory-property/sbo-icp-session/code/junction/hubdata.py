"""Generate and cross-check a four-gate example for the JT cone checker."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lanes'))
from inputs import A, B, column, emit, facets


def groups():
    # Gates 0,3 outgoing, 7,8 incoming.
    pairs = [(0, 0), (9, 384), (1, 128), (8, 256), (1, 256), (8, 128)]
    result = []
    for a, b in pairs:
        g = [w for w in range(512) if not w & (a | b)
             and w | a in A and w | b in B]
        assert set(g) == {x & y for x in A for y in B if x & ~y == a and y & ~x == b}
        assert all(w.bit_count() == 4-a.bit_count() for w in g)
        result.append(g)
    return result


if __name__ == '__main__':
    order, = sys.argv[1:]
    assert order in ('normal', 'reverse')
    G = groups()
    V = [column(w, i) for i, g in enumerate(G) for w in g]
    if order == 'reverse':
        V.reverse()
    H = facets(V)
    counts = Counter()
    for r in H:
        if not any(r[:8]):
            assert min(r) == 0 and sum(r) == 1
            continue
        sums = [r[j]+r[j+1] for j in (8, 10, 12)]
        slope = tuple(a-min(sums) for a in sums)
        assert slope in [(0, 0, 0), (1, 1, 0), (0, 1, 1), (1, 0, 1)]
        counts[slope] += 1
    print('tag sizes', *map(len, G), 'facets', len(H), file=sys.stderr)
    print('slopes', sorted(counts.items()), file=sys.stderr)
    emit(V, H)
