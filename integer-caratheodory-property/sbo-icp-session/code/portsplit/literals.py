"""Exact comparisons on an even network and tests of the path gadget."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def add(seq):
    return tuple(map(sum, zip(*seq)))


def vertices(k, z):
    # Three hubs joined to each of four ordinary nodes. Extra ordinary
    # edges 01 and 23 complete the degrees. All counts are two.
    rows = [x for x in product(range(z, k-z+1), repeat=4) if sum(x) == 2*k]
    for a, b, c in product(rows, repeat=3):
        if a[0] != z:
            continue
        sums = add((a, b, c))
        tail = tuple(x-k for x in sums)
        if (min(tail) >= z and tail[0]+tail[1] == tail[2]+tail[3] == k):
            yield a+b+c+(tail[0], tail[2])


def d(y, k):
    return tuple(tuple(y[i]+y[i+j]-k for j in (1, 2, 3)) for i in (0, 4, 8))


def test():
    binary = [tuple(1-v for v in x) for x in vertices(1, 0)]
    assert all(x[0] == 1 for x in binary)
    witness = {}
    for types in product(range(3), repeat=3):
        witness[types] = next(x for x in binary if all(
            row[j] == 0 for row, j in zip(d(x, 1), types)))
    n = off = 0
    k, z = 6, 2
    for b in vertices(k, z):
        sizes = [min(min(b[i:i+4]), k-max(b[i:i+4])) for i in (0, 4, 8)]
        D = d(b, k)
        assert sizes[0] == z
        for a, j, l in product(range(3), repeat=3):
            # For each possible strict omission at A exhaust integer caps.
            for c in product(range(z+1), repeat=3):
                if not 0 < c[a] < z or sum(c) < 2*z:
                    continue
                mix = [i for i in range(3) for _ in range(z-c[i])]
                mix += [0]*(z-len(mix))
                for picks in (mix, [a]*z):
                    w = add(witness[i, j, l] for i in picks)
                    assert w[0] == z and all(0 <= y-x <= k-z for x, y in zip(w, b))
                    u, v, t = d(w, z)
                    assert v[j] == t[l] == 0
                    if picks is mix:
                        assert all(abs(q) <= cap for q, cap in zip(u, c))
                    else:
                        assert u[a] == 0
                n += 1
                off += int(D[1][j] != 0 and D[2][l] != 0)
    print('first-bit orientations', len(binary), 'pairings', len(witness),
          'tests', n, 'both imbalanced', off)


def path():
    count = 0
    for k in range(2, 11):
        for x, y in product(range(k+1), repeat=2):
            for high in (0, 1):
                if not high*k <= x+y <= (high+1)*k:
                    continue
                q = x+y-high*k
                assert 0 <= q <= k
                for a, b in product((0, 1), repeat=2):
                    if high <= a+b <= high+1:
                        assert a+b+(1-(a+b-high)) == high+1
                        assert (1-a <= b) if high else (a <= 1-b)
                count += 1
    print('allowed adjacent totals and branches', count)


if __name__ == '__main__':
    test()
    path()
