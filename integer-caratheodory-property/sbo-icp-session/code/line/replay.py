"""Small-slack midpoint and support tests. Exact integers only."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys

assert __debug__
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'seven'))
from check import bits, controls, mod2_rank, rank, sbo


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]) if x)


def outside():
    # A row basis over F2 has n-1 rows, also independent over Q.
    for n in range(2, 5):
        cases = Counter()
        for d in range(n+1 if n < 4 else 1):
            m = [1]*(n-d)+[2]*d
            cost = lambda x: sum(a*b for a,b in zip(m,x))
            rows = [x for x in product((0,1), repeat=n) if 2 <= cost(x) <= 3]
            for B in combinations(rows, n-1):
                if not all(any(col) for col in zip(*B)):
                    continue
                c = [(-1)**i*det([x[:i]+x[i+1:] for x in B]) for i in range(n)]
                if not any(t % 2 for t in c):
                    continue
                assert all(sum(a*b for a,b in zip(c,x)) == 0 for x in B)
                # Seek a ray from current counts reaching a new triple
                # or a new double on a budget-two row.
                for sign, i in product((-1,1),range(n)):
                    step = sign*c[i]
                    if step <= 0:
                        continue
                    gain = any(cost(x) == 2 and x[i] and m[i] == 1 for x in B)
                    num = 1 if gain else 3-m[i]
                    if all(step*a + num*sign*b >= 0 for a,b in zip(m,c)):
                        cases['double' if gain else 'triple'] += 1
                        break
                else:
                    raise AssertionError((m,B,c))
        print('outside columns', n, 'bases checked', sum(cases.values()), sorted(cases.items()))


def closed():
    # Enumerate (number of doubles, number of singles) for three components.
    shapes = [(a,b) for a,b in product(range(1,7),repeat=2) if a+b <= 7]
    low = []
    for T in combinations_with_replacement(shapes,3):
        mass = sum(2*a+b for a,b in T)
        slots = sum(a+b-1 for a,b in T)
        if mass >= 11 and slots >= 5:
            continue
        low.append(T)
    assert low == [((1,1),(1,1),t) for t in [(1,1),(1,2),(2,1)]]
    roots = [(0,i,j) for i,j in [(1,0),(0,1),(1,-1),(-1,0),(0,-1),(-1,1)]]
    assert all(abs(det([a,b,(1,0,0)])) == 1 for a,b in combinations(roots,2)
               if rank([a,b]) == 2)
    print('small closed shapes', low)


def midpoint():
    # Repeatedly halve a same-color side of an affinely independent triple.
    # Projection onto the third coordinate gives two colors. In the box
    # every triangle must either have, or produce, a forbidden pair.
    def test(T):
        depth = 0
        while True:
            i,j = next((i,j) for i,j in combinations(range(3),2)
                       if (T[i][2]-T[j][2])%2 == 0)
            s = tuple(a+b for a,b in zip(T[i],T[j]))
            if any(t%2 for t in s):
                return depth
            T[i] = tuple(t//2 for t in s)
            depth += 1
            assert depth <= 8
    hist = Counter()
    for T in combinations(product(range(4),repeat=3),3):
        if rank([(1,)+x for x in T]) == 3:
            hist[test(list(T))] += 1
    print('midpoint triangle depths', sorted(hist.items()))


def joined():
    # Join the merger circuit to a unimodular simplex on four marked vertices.
    V = [15,71,8,16,32,112,73,18,36]
    O = [128+(t<<8) for t in (7,3,5,6)]
    cols = [(1,)+bits(t,11) for t in V+O]
    rows = list(zip(*cols))
    G = [rows[j] for j in (1,2,3,4,5,6,9,10,11)]
    assert rank(cols) == 12 and rank(G) == 9
    assert all(any(col) for col in zip(*G))
    assert abs(det([(1,)+bits(t>>8,3) for t in O])) == 1
    assert rank([g[9:] for g in G]) == 3
    target = (13,3,3,3,3,3,3,2,4,3,3,3)
    def total(indices):
        return tuple(sum(r[i] for i in indices) for r in rows)
    # The marker and final three counts force the four outside columns.
    assert total(range(9,13)) == (4,0,0,0,0,0,0,0,4,3,3,3)
    reps = [T for T in combinations_with_replacement(range(9),9)
            if total(T+(9,10,11,12)) == target]
    assert reps == [(0,0,1,2,3,3,4,4,5),(0,3,4,6,6,7,7,8,8)]
    ranks = [mod2_rank({V[i] for i in T}|set(O),11) for T in reps]
    assert ranks == [9,10]
    # All possible doubles on the six closed rows, via the two representations.
    x,y = total((0,3,4)),total((6,7,8))
    assert tuple(2*v-u for u,v in zip(x,y)) == total((1,2,5))
    assert all(total((i,))[8] == 0 for i in range(9))
    print('join degree 13, h=3, Z empty, outside nullity 1, all support ranks mod 2', ranks)


def pair_g():
    n,r,_,first,second = json.loads((root/'marked/seeds.json').read_text())['G']
    assert (n,r) == (13,6)
    families = []
    for size, limits, _, _ in (first,second):
        v = [x for x in range(1<<n) if x.bit_count() == r and
             all((x & s).bit_count() <= h for s,h in limits)]
        assert len(v) == size
        sbo(n, v, 1)
        families.append(v)
    V = sorted(set(families[0]) & set(families[1]))
    assert len(V) == 1086
    cols = [(1,)+bits(t,n) for t in V]
    assert rank(cols) == 13
    k = 22
    w = (11,4,3,19,7,19,3,19,3,3,19,3,19)
    low = [i for i,x in enumerate(w) if min(x,k-x) <= 3]
    assert set(low) == set(range(n))-{0,1,4}
    L = [[(v>>i&1)^int(w[i]>3) for v in V] for i in low]
    assert rank(L) == 10 and all(any(column) for column in zip(*L))
    small = []
    for S in range(1,(1<<n)-1):
        cap = min(max((v & S).bit_count() for v in J) for J in families)
        slack = cap*k-sum(i*j for i,j in zip(bits(S,n),w))
        assert slack >= 3
        if slack == 3:
            small.append(S)
    assert set(small) == {1<<i if w[i]>3 else 8191^(1<<i) for i in low}
    triples = [7840,5544,5352,5273,5177,4267]
    dec = triples*3 + [5292,1212,1197,1195]
    assert set(dec) <= set(V) and len(dec) == k
    assert tuple(map(sum,zip(*(bits(t,n) for t in dec)))) == w
    assert mod2_rank(set(dec),n) == len(set(dec)) == 10
    uncovered = [i for i,row in zip(low,L) if not any(row[V.index(t)] for t in triples)]
    assert uncovered == [2,12]
    print('G degree 22, common bases 1086, h=3, Z empty, binary rank 10')
    print('Rank masks of slack three', small, 'rows left after triples', uncovered)


if __name__ == '__main__':
    controls()
    midpoint()
    outside()
    closed()
    joined()
    pair_g()
