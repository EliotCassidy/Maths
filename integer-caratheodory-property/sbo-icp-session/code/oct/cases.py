"""Reconstruct the three MS-AG timeouts from their archived descriptions."""
from ast import literal_eval
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def rank(rows):
    pivots = {}
    for row in rows:
        a = list(map(Fraction, row))
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in pivots:
                pivots[i] = [x/a[i] for x in a]
                break
            a = [x-a[i]*y for x,y in zip(a,pivots[i])]
    return len(pivots)


def bases(e):
    def label(t):
        return frozenset(i-(i>e) for i in t if i!=e)
    for t in combinations(range(9), 3):
        if sum(i%3 for i in t)%3 or sum(i//3 for i in t)%3:
            yield label(t), e in t


logs = Path(__file__).resolve().parents[1] / 'onesided' / 'logs'
pending = {int(l.split()[1]) for l in (logs/'msA.log').read_text().splitlines()
           if l.startswith('pair ') and 'TIMEOUT' in l}
assert pending == {4,5,10}
for i in sorted(pending):
    line = (logs/'msA.txt').read_text().splitlines()[i]
    head, rest = line.split(' blocks ')
    idx, a, b, e, f, _, n, _, r = head.split()
    assert (int(idx),a,b,int(n),int(r)) == (i,'AG','AG',16,5)
    raw, fields = rest.split(' t ')
    blocks = literal_eval(raw)
    assert len(blocks)==5 and sorted(sum(blocks,[]))==list(range(16))
    t = sum(min(c)<8<=max(c) for c in blocks)
    L,R = list(bases(int(e))),list(bases(int(f)))
    pairs = {x | {j+8 for j in y} for (x,u),(y,v) in product(L,R) if u!=v}
    assert len(pairs)==2304
    common = [frozenset(c) for c in product(*blocks) if frozenset(c) in pairs]
    dim = rank([[1]+[int(j in c) for j in range(16)] for c in common])-1
    assert (t,sum(max(c)<8 for c in blocks),len(common),dim) == tuple(map(int,fields.split()[::2]))
    print('MS-AG',i,'crossing',t,'common',len(common),'dimension',dim)
