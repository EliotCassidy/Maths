"""Stand-alone exact re-enumeration of the four-element calculation.

Run with Python 3.10+ and assertions. No input files or project imports.
"""
from functools import lru_cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def bits(n):
    while n:
        b = n & -n
        yield b.bit_length()-1
        n -= b


def ranks():
    # Build normalized rank tables in mask order. Cover increments 0/1
    # and every two-dimensional square suffice for the matroid axioms.
    rows = [(0,)]
    for s in range(1, 16):
        parents = [s ^ (1 << i) for i in bits(s)]
        nxt = []
        for r in rows:
            lo = max(r[p] for p in parents)
            hi = min(r[p]+1 for p in parents)
            for x, y in combinations(parents, 2):
                hi = min(hi, r[x]+r[y]-r[x & y])
            for v in range(lo, hi+1):
                nxt.append(r+(v,))
        rows = nxt
    assert len(rows) == 68
    return rows


matroids = ranks()
# One extra contraction drops rank by 0 or 1. Its drop set is an upset.
go = {}
for r in matroids:
    go[r] = []
    for t in matroids:
        if all(r[x]-t[x] in (0, 1) and
               (r[x] == t[x] or all(r[x | y] > t[x | y] for y in range(16)))
               for x in range(16)):
            go[r].append(t)


def inverse(rows):
    # Only needed for the initial basis. Use unit pivots on the six
    # degree/mass equations and coordinates. Row additions are integral.
    p = len(rows)
    a = [list(row)+[int(i == j) for j in range(p)] for i, row in enumerate(rows)]
    for j in range(p):
        k = next(i for i in range(j, p) if abs(a[i][j]) == 1)
        a[j], a[k] = a[k], a[j]
        a[j] = [v*a[j][j] for v in a[j]]
        for i in range(p):
            if i != j:
                a[i] = [v-a[i][j]*w for v, w in zip(a[i], a[j])]
    assert all(v == int(i == j) for i, row in enumerate(a)
               for j, v in enumerate(row[:p]))
    return tuple(tuple(row[p:]) for row in a)


def verify(d, different):
    states = [s for s in range(64) if s.bit_count() == d]
    p = len(states)
    coords = tuple(tuple(int(s == t) for t in states) for s in states)
    fixed = [(1,)*p]+[tuple(s >> i & 1 for s in states) for i in range(1, 6)]
    start = tuple(range(9)) if d == 2 else tuple(i for i in range(15) if i != 9)
    root = inverse(list(zip(*fixed, *(coords[i] for i in start))))[6:]

    # A full-coordinate representative plus an exact key modulo fixed forms.
    forms = list(coords)

    def key(v):
        return tuple(sum(x*y for x, y in zip(row, v)) for row in root)

    ids = {key(v): i for i, v in enumerate(coords)}
    assert len(ids) == p

    def chains(side):
        keep = ((5, 3) if d == 2 else (6, 5))[side and different]
        forbidden = {tuple(int(bool(z & s))+int(bool(z & (15-s))) for z in range(16))
                     for s in (3, 5, 6) if s != keep}

        @lru_cache(None)
        def step(r, cap):
            if not cap:
                return {0}
            v = []
            for state in states:
                x = 63-state if side else state
                v.append(min(cap, r[x & 15]+(x >> (4+side) & 1)))
            tag = key(v)
            add = 0
            if r not in forbidden and any(tag):
                if tag not in ids:
                    ids[tag] = len(forms)
                    forms.append(tuple(v))
                assert ids[tag] >= p
                add = 1 << ids[tag]
            return {add | tail for t in go[r] for tail in step(t, cap-1)}

        # Go well past the maximum number of strict high-level changes.
        full = set.union(*(step(r, 12) for r in matroids))
        assert full == set.union(*(step(r, 9) for r in matroids))
        return [s for s in full if all(s == t or s & ~t for t in full)]

    flags = [chains(side) for side in range(2)]
    units = (1 << p)-1

    @lru_cache(None)
    def extra(side, used):
        result = 0
        for template in flags[side]:
            if not used & ~template:
                result |= template
        return result

    @lru_cache(None)
    def colours(noncoords):
        ans = []
        for opt in product((0, 1), repeat=noncoords.bit_count()):
            a = sum(1 << i for i, pick in zip(bits(noncoords), opt) if pick)
            b = noncoords ^ a
            if extra(0, a) and extra(1, b):
                ans.append((a, b))
        assert ans
        return ans

    @lru_cache(None)
    def available(noncoords):
        ans = units
        for a, b in colours(noncoords):
            ans |= extra(0, a) | extra(1, b)
        return tuple(bits(ans))

    # Each row represents |det| times a row of the inverse. Python
    # tuple order is lexicographic on polynomial coefficients, constant first.
    @lru_cache(60000)
    def evaluations(row):
        return row+tuple(sum(a*b for a, b in zip(row, v)) for v in forms[p:])

    def change(basis, rows, det, out, enter):
        i = basis.index(out)
        v = rows[i]
        slope = evaluations(v)[enter]
        assert slope
        sign = 1 if slope > 0 else -1
        newrows = []
        for j, row in enumerate(rows):
            if i == j:
                newrows.append(tuple(sign*x for x in row))
            else:
                w = sign*evaluations(row)[enter]
                if not w and abs(slope) == det:
                    newrows.append(row)
                    continue
                nums = [abs(slope)*x-w*y for x, y in zip(row, v)]
                assert all(x % det == 0 for x in nums)
                newrows.append(tuple(x//det for x in nums))
        return (basis[:i]+(enter,)+basis[i+1:], tuple(newrows), abs(slope))

    # Independently try all releases. A depth-two release has to work
    # for every negative blocker, also when a form occurs on both sides.
    def succeeds(basis, rows, det, sides, depth):
        if det == 1:
            return True
        if not depth:
            return False
        for out, row in zip(basis, rows):
            a, b = (s & ~(1 << out) for s in sides)
            ev = evaluations(row)
            choices = (units, extra(0, a), extra(1, b))
            blockers = [(j, h) for j, mask in enumerate(choices)
                        for h in bits(mask) if ev[h] < 0]
            assert blockers  # nonzero row orthogonal to the mass form
            for j, h in blockers:
                if ev[h] == -1:
                    continue
                if depth == 1:
                    break
                new = (a | ((j == 1) << h), b | ((j == 2) << h))
                if not succeeds(*change(basis, rows, det, out, h), new, depth-1):
                    break
            else:
                return True
        return False

    count = [0, 0]
    nonunit = pivots = 0
    initial = sum(1 << i for i in start)
    seen = {initial}
    stack = [(initial, start, root, 1)]
    while stack:
        mask, basis, rows, det = stack.pop()
        assert all(r > (0,)*p for r in rows)
        noncoords = mask & ~units
        if det > 1:
            assert noncoords
            nonunit += 1
            for sides in colours(noncoords):
                if succeeds(basis, rows, det, sides, 1):
                    count[0] += 1
                else:
                    assert succeeds(basis, rows, det, sides, 2)
                    count[1] += 1
        vals = [evaluations(r) for r in rows]
        for h in available(noncoords):
            if mask >> h & 1:
                continue
            best = None
            for i, ev in enumerate(vals):
                if ev[h] <= 0:
                    continue
                if best is not None:
                    for x, y in zip(rows[i], rows[best]):
                        diff = x*vals[best][h]-y*ev[h]
                        if diff:
                            break
                    assert diff
                    if diff > 0:
                        continue
                best = i
            if best is None:
                continue
            pivots += 1
            out = basis[best]
            child = mask ^ (1 << out) ^ (1 << h)
            if child not in seen:
                seen.add(child)
                stack.append((child, *change(basis, rows, det, out, h)))
    print(d, 'different' if different else 'same', 'chains', *map(len, flags),
          'positive', len(seen), 'pivots', pivots, 'nonunit', nonunit,
          'depths', *count, flush=True)


if __name__ == '__main__':
    for size, mode in product((2, 3), (False, True)):
        verify(size, mode)
