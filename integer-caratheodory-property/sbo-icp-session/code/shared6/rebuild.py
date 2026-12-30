"""Independently recover the chain families, writing full-dimensional rows.

No code from the enumerator or its rank tables is used. Input columns are
matched by testing equality modulo affine functions on the slice.
"""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def simple_extensions():
    # Simplify a four-element matroid. Its simple part is uniform, or
    # a triangle and a coloop. 0 denotes loops, 1..4 parallel classes.
    tables = set()
    for assignment in product(range(5), repeat=4):
        sets = [{assignment[j] for j in range(4) if x>>j&1}-{0} for x in range(16)]
        for k in range(5):
            tables.add(tuple(min(k,len(s)) for s in sets))
        if len(sets[-1]) == 4:
            tables.add(tuple(int(4 in s)+min(2,len(s-{4})) for s in sets))
    assert len(tables)==68
    return tables


tables = simple_extensions()
# The rank difference to an elementary quotient takes values zero and
# one, with the ones upward closed. Check all inclusions directly.
def predecessors(b):
    for a in tables:
        delta = [x-y for x,y in zip(a,b)]
        if set(delta) <= {0,1} and all(delta[i] <= delta[i|j]
                                      for i,j in product(range(16), repeat=2)):
            yield a


pred = {b:list(predecessors(b)) for b in tables}


def rebuild(root,d,diff):
    path = root/(str(d)+("diff" if diff else "same"))
    data = iter(path.with_suffix(".in").read_text().splitlines())
    p,N,nl,nr = map(int,next(data).split())
    states = sorted(sum(1<<j for j in c) for c in combinations(range(6),d))
    assert p==len(states)
    compressed = [tuple(map(int,next(data).split())) for _ in range(N)]
    assert {len(row) for row in compressed}=={p-6}
    units = [tuple(int(i==j) for i in range(p)) for j in range(p)]
    slots = [compressed.index(tuple(int(i==j) for i in range(p-6)))
             for j in range(p-6)]
    assert all(j<p for j in slots)
    # A proposed quotient coordinate vector lifts along unit columns.
    def lift(row):
        return tuple(row[slots.index(i)] if i in slots else 0 for i in range(p))
    def affine(row):
        # A sum of a constant and incidence prices has the same value
        # on each pair of states with given sum. Recover prices relative to 0.
        weight = [0]
        for j in range(1,6):
            changes = {row[i]-row[t] for i,x in enumerate(states) for t,y in enumerate(states)
                       if x & ~y == 1<<j and y & ~x == 1}
            if len(changes)!=1:
                return False
            weight.append(changes.pop())
        return len({a-sum(weight[i] for i in range(6) if x>>i&1)
                    for x,a in zip(states,row)})==1
    assert len(set(compressed))==N  # distinct among all rays for these inputs
    lifted = [lift(row) for row in compressed]
    for j in range(p):
        assert affine(tuple(a-b for a,b in zip(units[j],lifted[j])))
    raw = units+[None]*(N-p)

    @lru_cache(None)
    def identify(row):
        if affine(row):
            return frozenset()
        match = [j for j in range(p,N)
                 if affine(tuple(a-b for a,b in zip(row,lifted[j])))]
        assert len(match)==1
        raw[match[0]]=row
        return frozenset(match)

    def verify_side(side, length):
        pattern = (5,3)[side and diff] if d==2 else (6,5)[side and diff]
        forbidden = [r for r in tables if r[15]==2 and all(r[1<<i] for i in range(4))
                     and sum(r[m]==1 for m in (3,5,6,9,10,12))==2 and r[pattern]==2]
        assert len(forbidden)==2
        # Work backwards from cap one. Ten levels include one redundant
        # high level, testing stabilization of the nine-level construction.
        chains = {r:{frozenset()} for r in tables}
        for h in range(1,11):
            prev = {r:set() for r in tables}
            for r,F in chains.items():
                samples = [63-x if side else x for x in states]
                v = tuple(min(h,r[x%16]+int(bool(x & (32 if side else 16))))
                          for x in samples)
                add = identify(v) if r not in forbidden else frozenset()
                for a in pred[r]:
                    prev[a].update(t|add for t in F)
            chains=prev
        family = set.union(*chains.values())
        listed=set()
        for _ in range(length):
            k,*labels=map(int,next(data).split())
            assert k==len(set(labels))==len(labels) and all(p<=x<N for x in labels)
            listed.add(frozenset(labels))
        assert len(listed)==length and listed=={t for t in family if not any(t<u for u in family)}
        return listed
    left,right=verify_side(False,nl),verify_side(True,nr)
    assert not list(data) and None not in raw
    with path.with_suffix(".full").open("w") as out:
        print(p,N,nl,nr,file=out)
        for row in raw:
            print(*row,file=out)
        print(*([1]*p),file=out)
        for j in range(1,6):
            print(*[x>>j&1 for x in states],file=out)
        for flags in left,right:
            for t in sorted(tuple(sorted(t)) for t in flags):
                print(len(t),*t,file=out)


if __name__=="__main__":
    for d,diff in product((2,3),(False,True)):
        rebuild(Path(sys.argv[1]),d,diff)
