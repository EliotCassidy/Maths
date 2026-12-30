"""Direct lower hull enumeration, independent of the two-count reduction."""
from collections import Counter
from itertools import combinations, product
from math import factorial
from pathlib import Path
import sys
from criterion import matroids

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'growth'))
from replay import facet, layers

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(rows):
    # Choose independent coordinates by exact elimination. Unit determinant
    # after projection certifies a unit minor of the original columns.
    A = [r[:] for r in rows]
    keep = []
    for j in range(len(rows[0])):
        k = len(keep)
        pivot = next((i for i in range(k,len(A)) if A[i][j]),None)
        if pivot is None:
            continue
        A[k],A[pivot] = A[pivot],A[k]
        for i in range(k+1,len(A)):
            A[i] = [A[k][j]*x-A[i][j]*y for x,y in zip(A[i],A[k])]
        keep.append(j)
    return [[x[i] for i in keep] for x in rows]


def check(A,B,C,cols):
    n = len(A|B|C)
    pts = project([[1]+[int(i in f) for i in range(n)] for f in cols])
    d = len(pts[0])
    # Negative squared-count objective first, binary digits thereafter.
    # Only later digits must be bounded for radix domination.
    costs = [-len(f&B)**2-len(A-f)**2 for f in cols]
    groups = {}
    for i,f in enumerate(cols):
        key = (len(f&B), len(A-f), tuple(sorted(f&C)))
        groups.setdefault(key,set()).add(i)
    groups = [groups[s] for s in sorted(groups)]
    bases = [frozenset((f&B)|(A-f)) for f in cols]
    radix = 2*factorial(d+1)+1
    for yes in groups+list(layers(groups,bases,n)):
        costs = [v*radix+(i in yes) for i,v in enumerate(costs)]
    counts = Counter(facet(pts,costs,s) for s in combinations(range(len(cols)), d))
    assert counts[1] > 0 and set(counts) <= {-1,0,1}
    return counts


def main():
    types = list(matroids(4))
    A,B,C = {3},{4},{0,1,2}
    # Each input sees its private symbol as local bit 3.
    tests = Counter()
    for (_,L),(_,K),k in product(types,types,(2,3)):
        cols = []
        for f in combinations(range(5), k):
            z = sum(1<<j for j in f if j in C)
            l,h = z+8*(4 in f), (7^z)+8*(3 not in f)
            if L[l] == l.bit_count() and K[h] == h.bit_count():
                cols.append(frozenset(f))
        tests[tuple(cols)] += 1
    empty = tests.pop((),0)
    print("singleton private sets: instances",sum(tests.values())+empty,
          "empty",empty,"distinct nonempty configurations",len(tests))
    total = Counter()
    for cols in tests:
        total.update(check(A,B,C,cols))
    print("distinct configurations: subsets",sum(total.values()),"unit lower",total[1])
    # Two private elements each. Inputs have rank three on five points.
    # Each is the truncation of a direct sum of parallel classes.
    A,B,C = {3,4},{5,6},{0,1,2}
    for l,h in [([{0,5},{1,6}],[{0,3}]),([{0,5}],[{0,3},{1,4}])]:
        for k in (3,4):
            cols = []
            for f in map(frozenset, combinations(range(7), k)):
                if len(f-A) > 3 or len((A|C)-f) > 3:
                    continue
                if any(p <= f for p in l) or any(not p&f for p in h):
                    continue
                cols.append(f)
            assert any(len(x&B)==len(y&B) and x&C==y&C for x,y in combinations(cols,2))
            counts = check(A,B,C,cols)
            print("private pairs",len(l),len(h),"k",k,"columns",len(cols),
                  "subsets",sum(counts.values()),"unit lower",counts[1])


if __name__ == "__main__":
    main()
