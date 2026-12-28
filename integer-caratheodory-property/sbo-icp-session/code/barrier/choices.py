"""Enumerate KB cuts at every anchor and type on the new 45-element example."""
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

# Sites in the order u1,v1,v2,u2. P records local p bits, which are
# complements of selections at the hubs, hence selections at the sites.
P = [(36, 10, 22, 20), (20, 12, 32, 24), (32, 10, 34, 12)]
types = [(0, 2), (0, 3), (0, 1)]
gate = [(0, 1, 2, 3), (0, 3, 2, 1), (0, 1, 2, 3)]
b = {(i, site): 44-P[i][gate[i].index(site)] for i in range(3) for site in range(4)}
counts = [2, 1, 2, 1]
assert [sum(44-b[i, r] for i in range(3)) for r in range(4)] == [44*t for t in counts]


def sides(i, candidates):
    for j in candidates:
        x = {gate[i][l] for l in types[j]}
        for y in (x, set(range(4))-x):
            yield y, j, max(0, 44-sum(b[i, r] for r in y))


def cuts(a, h):
    # At a tie either convention is valid. Test both.
    for U, _, _ in sides(a, [h]):
        if sum(b[a, r] for r in U) > 44:
            continue
        L = [i for i in range(3) if i != a]
        data = []
        for x, y in product(*[[(set(), None, 0), (set(range(4)), None, 0)]
                               +list(sides(i, range(3))) for i in L]):
            inside = {a: U, L[0]: x[0], L[1]: y[0]}
            terms = [(i, j, t) for i, (_, j, t) in zip(L, (x, y)) if j is not None]
            separate = bool(terms) or x[0] != y[0]
            for o in product([0, 1], repeat=4):
                N = (len(x[0])+len(y[0]))//2+sum(p*q for p, q in zip(o, counts))
                E = sum(o[r] for i, r in b if r in inside[i])
                crosses = [44-b[i, r] if o[r] else b[i, r] for i, r in b
                           if o[r] != (r in inside[i])]
                unpaid = 1-E+N
                if 0 <= unpaid <= len(crosses):
                    # Only the cheapest paid set matters for each division.
                    price = sum(sorted(crosses)[:len(crosses)-unpaid])
                    data.append((price, terms, separate))
        yield sorted(U), data


def check(caps):
    for a, h in product(range(3), repeat=2):
        for U, data in cuts(a, h):
            def value(part):
                price, terms, _ = part
                return price+sum(t+caps[i][j] for i, j, t in terms)
            relaxed = [d for d in data if all(j != 2 for i, j, t in d[1])]
            m0 = min(map(value, relaxed))
            m1 = min(map(value, data))
            sep = min(value(d) for d in relaxed if d[2])
            z = min(caps[a][h], m0)
            other = max(caps[i][2] for i in range(3) if i != a)
            tests = [z <= m1, h != 2 or z == m0, z <= other or z == sep]
            print(a, h, U, m0, m1, sep, z, 'failed',
                  [i+1 for i, t in enumerate(tests) if not t])
            assert not all(tests)


for half in (0, Fraction(1, 2)):
    print('addition to omitted caps', half)
    check([(8, 7, 1+half), (12, 11, 1+half), (10, 3, 7+half)])
