"""Local verification of the six-symbol mixed-state tests."""
from collections import Counter
from check import partitions

assert __debug__


def four_ranks():
    # Up to two preserves the parallel classes, rank three can also
    # have a proper line of size three. Rank four is free.
    for p in partitions(5):
        n = max(p)
        proj = [0]
        for j in p[1:]:
            a = 0 if not j else 1 << (j-1)
            proj += [x | a for x in proj]
        if n == 0:
            yield (0,)*16
            continue
        for k in range(min(n, 2), n+1):
            lines = [7, 11, 13, 14] if n == 4 and k == 3 else []
            for line in [0]+lines:
                yield tuple(min(k, m.bit_count(), 2 if not m & ~line else 4)
                            for m in proj)


def tests():
    ranks = set(four_ranks())
    assert len(ranks) == 68
    target = Counter()
    # By symmetry the real pair is 01. alpha=16, beta=32.
    # Each tuple is a residual vector of mass p with b'(D)=3p.
    residuals = []
    for p in range(1, 4):
        def generate(prefix, left):
            if len(prefix) == 6:
                assert left == 0
                sums = [0]
                for a in prefix[:5]:
                    sums += [z+a for z in sums]
                yield (p, sums, prefix[5])
                return
            for b in range(max(0, left-(5-len(prefix))*p), min(p, left)+1):
                yield from generate(prefix+[b], left-b)
        residuals.extend(generate([], 3*p))
    for cr in sorted(ranks):
        pairing = (cr[15] == 2 and all(cr[1 << j] == 1 for j in range(4))
                   and all(sum(cr[1 << j | 1 << i] == 1 for j in range(4)) == 2
                           for i in range(4)))
        loops = sum(1 << j for j in range(4) if not cr[1 << j])
        for h in range(6):
            r = [min(h, cr[m & 15]+(m >> 4)) for m in range(32)]
            coeffs = [r[16 | i]+r[15 ^ i] for i in (1, 2, 4, 8)]
            assert max(coeffs)-min(coeffs) <= 1
            target['terminal rows'] += 1
            for marker in (0, 1):
                j = 3 | (16 if marker else 0)
                kind = 'ordinary'
                if pairing and cr[3] == cr[12] == 1:
                    kind = 'pairing'
                if marker and h == 1 and loops == 12:
                    kind = 'A'
                if not marker and h == 2 and loops == 3 and cr[12] == 2:
                    kind = 'B'
                delta = [r[w]-r[j]+(j & ~w).bit_count() for w in range(32)]
                if marker and h == 2 and cr[12] == 1 and not loops and cr[13] == cr[14] == 2:
                    kind = 'cap'
                exception = {'A': 12, 'B': 31, 'cap': 12}.get(kind)
                if exception is not None:
                    assert delta[exception] == 2
                for p, residual, beta in residuals:
                    # At removal mass one compare required q*r(S)-y(S).
                    # Apart from the original rank constraints, y(S) cannot
                    # exceed t*q+b_beta, giving the first lower bound.
                    q = p+1
                    floor = (3-h)*q-beta-(1-marker)
                    full = basic = floor
                    for w in range(32):
                        original = residual[w]+(j & w).bit_count()-q*r[w]
                        need = original+delta[w]
                        full = max(full, need)
                        basic = max(basic, original, need if delta[w] <= 1 else original)
                    target['profiles'] += 1
                    if full > basic:
                        assert kind != 'ordinary', (cr, h, marker, residual, beta)
                        target[kind] += 1
                        if exception is not None:
                            w = exception
                            assert full == residual[w]+(j & w).bit_count()-q*r[w]+delta[w]
    assert all(target[k] > 0 for k in ('A', 'B', 'cap', 'pairing'))
    print('four-label ranks', len(ranks), 'local tests', dict(sorted(target.items())))


if __name__ == '__main__':
    tests()
