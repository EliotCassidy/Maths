"""Generate all rank-chain templates for four shared elements."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "overlap"))
from criterion import matroids

if not __debug__:
    raise RuntimeError("Enable assertions")

R = [r for bases, r in matroids(4)]
assert len(R) == 68


def elementary(a, b):
    # Contraction of one more independent private element.
    return (0 <= a[15]-b[15] <= 1 and
            all(a[x | 1<<j]-a[x] >= b[x | 1<<j]-b[x]
                for x,j in product(range(16),range(4))))


successors = [[j for j,b in enumerate(R) if elementary(a,b)] for a in R]


def normal(row, states):
    """Quotient by the mass and degrees 1 through 5, with integral recovery."""
    v = list(row)
    for j in range(1,6):
        x,y = next((x,y) for x,t in enumerate(states) for y,s in enumerate(states)
                   if t^s == 1 | (1<<j) and t>>j&1)
        slope = v[x]-v[y]
        v = [a-slope*(s>>j&1) for a,s in zip(v, states)]
    return tuple(x-v[0] for x in v)


def templates(states, right, keep):
    # keep is one two-element parallel class of the permitted double pairing.
    histories = [{frozenset()} for r in R]
    for h in range(9,0,-1):
        next_histories = [set() for r in R]
        for j,r in enumerate(R):
            omit = (r[15] == 2 and all(r[1<<i] for i in range(4)) and
                    any(r[x] == r[x^15] == 1 for x in (3,5,6)) and r[keep] != 1)
            row = normal([min(h,r[m & 15]+(m>>(4+right)&1))
                          for s in states for m in [63^s if right else s]], states)
            add = {row} if not omit and any(row) else set()
            new = {v | add for v in histories[j]}
            for k in successors[j]:
                next_histories[k].update(new)
        histories = next_histories
    all_sets = sorted(set.union(*histories), key=len, reverse=True)
    maximal = []
    for v in all_sets:
        if not any(v <= u for u in maximal):
            maximal.append(v)
    return maximal


def generate(d, different, out):
    states = [s for s in range(64) if s.bit_count() == d]
    # Choose representatives of the two orbits of ordered pairings.
    a,b = (5,3) if d == 2 else (6,5)
    L = templates(states, 0, a)
    R = templates(states, 1, b if different else a)
    coords = [normal([int(s == t) for t in states], states) for s in states]
    chart = [i for i in range(len(states)) if any(v[i] for v in coords)]
    assert len(chart) == len(states)-6
    rays = sorted(set().union(*L,*R))
    print(len(states),len(states)+len(rays),len(L),len(R),file=out)
    for v in coords+rays:
        print(*(v[i] for i in chart),file=out)
    for family in L,R:
        for row in sorted(tuple(sorted(len(states)+rays.index(v) for v in c)) for c in family):
            print(len(row),*row,file=out)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    for d,mode in product((2,3),("same","diff")):
        with (root/f"{d}{mode}.in").open("w") as out:
            generate(d, mode == "diff", out)
