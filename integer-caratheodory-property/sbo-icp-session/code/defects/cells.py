"""Generate rounded blocks by maximizing rank violations on both matroids."""
from itertools import product
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

E = 1023
masks = range(1024)
pc = int.bit_count
lines = [19,37,42,70,88]
planes = [127,677,856,898]
permutation = tuple(map(int, "7823456019"))
M = [v for v in masks if pc(v)==4 and
     all(v&t!=t for t in lines) and all(v&t!=v for t in planes)]
L = [sum(1 << j for i, j in enumerate(permutation) if v >> i & 1) for v in M]


def tables(B):
    r = [max(pc(m & v) for v in B) for m in masks]
    cyclic = [m for m in masks if all(r[m ^ (1 << i)] == r[m]+1-(m >> i & 1)
                                      for i in range(10))]
    return r, cyclic


def parts(s):
    return [t for t in (s, E ^ s) if t]


def bounds(r, s):
    # S spanning in the restriction, complement independent in the contraction.
    for t in masks:
        if t & ~s == 0:
            yield -t, r[s ^ t] - r[s]
        if t & s == 0:
            yield t, r[s | t] - r[s]


def check(B):
    r, cyc = tables(B)
    for v in masks:
        assert max(pc(v&t)-r[t] for t in cyc) == pc(v)-r[v]
    print('bases', len(B), 'cyclic flats', cyc, file=sys.stderr)
    return r, cyc


def emit(A, B, paired):
    r, F = check(A)
    h, G = check(B)
    total = 0
    for s, t in product(F, G):
        ports = sorted(set(parts(s)+parts(t)))
        if not paired and E not in ports:
            continue
        H = {}
        for a,b in [*bounds(r,s), *bounds(h,t)]:
            if b < max(0, pc(a) if a>0 else 0):
                H[a] = min(H.get(a,b), b)
        V = [v for v in masks if all((pc(v&a) if a>0 else -pc(v&-a)) <= b
                                      for a,b in H.items())]
        for v in masks:
            assert (v in V) == (pc(v&s)-r[s] == pc(v)-r[v] and
                                pc(v&t)-h[t] == pc(v)-h[v])
        # In paired mode encode z(S intersection T) - z(outside both).
        if paired:
            pos, neg = s & t, E ^ (s | t)
            row = pos + (neg << 10)
            shift = 4-r[s]-h[t]
            cost = {v: pc(v&pos)-pc(v&neg)+shift for v in V}
            assert all(cost[v] == pc(v)-r[v]+4-h[v] for v in V)
            values = sorted({k for f in cost.values() for k in (f-1,f) if 0<=k<10})
            slots = [((k,), [v for v in V if k<=cost[v]<=k+1]) for k in values]
        else:
            slots = intervals(V,ports)
        for slab,W in slots:
            rows = dict(H)
            if paired:
                k, = slab
                if row:
                    rows[row] = min(rows.get(row,k+1-shift), k+1-shift)
                    rows[-row] = min(rows.get(-row,shift-k), shift-k)
            else:
                for a,k in zip(ports,slab):
                    rows[a] = min(rows.get(a,k+1), k+1)
                    rows[-a] = min(rows.get(-a,-k), -k)
            for i in range(10):
                for a,b in [(1<<i,1), (-(1<<i),0)]:
                    rows[a] = min(rows.get(a,b),b)
            assert W
            print(total, s,t,len(rows),len(W))
            for a,b in sorted(rows.items()):
                print(a,b)
            print(*W)
            total += 1
    print('paired' if paired else 'rounded','cells',total,file=sys.stderr)


def intervals(V,ports):
    # Every integer value belongs to some closed unit interval.
    slabs = set()
    for v in V:
        slabs.update(product(*(range(max(0,pc(v&a)-1),min(pc(a),pc(v&a)+1))
                               for a in ports)))
    for slab in sorted(slabs):
        W = [v for v in V if all(k<=pc(v&a)<=k+1 for a,k in zip(ports,slab))]
        yield slab,W


if __name__ == '__main__':
    assert sys.argv[1:] in (['paired'],['rounded'])
    emit(M,L,sys.argv[1]=='paired')
