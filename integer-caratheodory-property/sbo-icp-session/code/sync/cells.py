"""Generate rounded blocks by maximizing rank violations on both matroids."""
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

E = 511
masks = range(512)
pc = int.bit_count
permutation = tuple(map(int, "013458267"))
M = [v for v, s in zip([m for m in masks if pc(m)==4],
                       Path('../nine/small.txt').read_text().split()[7]) if s=='1']
L = [sum(1 << j for i, j in enumerate(permutation) if v >> i & 1) for v in M]


def tables(B):
    r = [max(pc(m & v) for v in B) for m in masks]
    cyclic = [m for m in masks if all(r[m ^ (1 << i)] == r[m]+1-(m >> i & 1)
                                      for i in range(9))]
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


def emit(A, B):
    r, F = check(A)
    h, G = check(B)
    total = 0
    for s, t in product(F, G):
        ports = sorted(set(parts(s)+parts(t)))
        if len(ports) > 3 or E not in ports:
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
        # Every integer value belongs to some closed unit interval.
        slabs = set()
        for v in V:
            slabs.update(product(*(range(max(0,pc(v&a)-1),min(pc(a),pc(v&a)+1))
                                   for a in ports)))
        for slab in sorted(slabs):
            rows = dict(H)
            for a,k in zip(ports,slab):
                rows[a] = min(rows.get(a,k+1), k+1)
                rows[-a] = min(rows.get(-a,-k), -k)
            for i in range(9):
                for a,b in [(1<<i,1), (-(1<<i),0)]:
                    rows[a] = min(rows.get(a,b),b)
            W = [v for v in V if all(k<=pc(v&a)<=k+1 for a,k in zip(ports,slab))]
            assert W
            print(total, s,t,len(rows),len(W))
            for a,b in sorted(rows.items()):
                print(a,b)
            print(*W)
            total += 1
    print('cells',total,file=sys.stderr)


if __name__ == '__main__':
    emit(M,L)
