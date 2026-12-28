"""Small local checks for JY-P and a two-sided obstruction for abstract caps."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def capped_tables():
    checks = 0
    for k in range(1, 10):
        for b in product(range(k+1), repeat=4):
            if sum(b) != 2*k:
                continue
            s = min(min(b), k-max(b))
            e = [max(0, b[0]+b[j]-k) for j in (1, 2, 3)]
            f = [max(0, k-b[0]-b[j]) for j in (1, 2, 3)]
            for c in product(range(s+1), repeat=3):
                if sum(c) < 2*s:
                    continue
                # 01 and 23 form the first type. Edges 0,1 are parallel.
                for g in (1, 2):
                    t = [0]*3
                    t[g] = c[g]
                    t[3-g] = s-c[g]
                    assert all(x <= y for x, y in zip(t, c))
                    a = [x+y for x, y in zip(t, e)]
                    d = [x+y for x, y in zip(t, f)]
                    assert sum(a)+sum(d) == k and sum(a) == b[0]
                    assert all(a[i]+sum(d)-d[i] == b[i+1] for i in range(3))
                    # Joint masses on terminals 2,3 in order 00,10,01,11.
                    m = [a[0], a[1]+d[2], a[2]+d[1], d[0]]
                    p = max(0, b[2]+b[3]-k)
                    assert m == [k-b[2]-b[3]+p, b[2]-p, b[3]-p, p]
                    checks += 1
    print('parallel reductions through mass nine', checks)


def obstruction():
    # k=42, z=12. The two remaining hubs have the same margins and caps.
    # Given the group equation, rank requires a bound on each side.
    states = []
    for a, b in product(range(13), repeat=2):
        w = (a, 18-a, b, 6-b)
        if min(w) != 0 or max(w) != 12:
            continue
        r = [y-x for x, y in zip(w, [24, 24, 18, 18])]
        p = min(min(w), 12-max(w))
        q = min(min(r), 30-max(r))
        m = [abs(w[0]+w[j]-12) for j in (2, 3)]
        assert sorted(m) == [0, 6] and p == 0 and q == 12
        assert max(m)+p+q > 17
        states.append(w)
    assert len(states) == 4
    print('boundary patterns', states)


if __name__ == '__main__':
    capped_tables()
    obstruction()
