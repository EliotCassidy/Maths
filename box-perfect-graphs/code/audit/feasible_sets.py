"""Check coordinate facets, single-row releases and four-row reductions."""
from itertools import combinations, product
from pathlib import Path
from collections import Counter

def rank(rows):
    # Fraction-free row reduction, no pivot divisions.
    dim = 0
    while rows:
        pivot = rows.pop()
        if not any(pivot):
            continue
        dim += 1
        j = next(i for i,v in enumerate(pivot) if v)
        rows = [tuple(pivot[j]*a-r[j]*b for a,b in zip(r,pivot)) if r[j] else r for r in rows]
    return dim

def aff(P):
    return rank([(1,)+tuple(x) for x in P])-1

# Test the four-coordinate lemma without matrices.
for parity in [0,1]:
    C = [v for v in product([0,1],repeat=4) if sum(v)%2==parity]
    stats=Counter()
    for n in range(5,9):
        for P in combinations(C,n):
            if aff(P)!=4: continue
            zero=any(aff([v for v in P if v[i]==0])==3 for i in range(4))
            one=any(aff([v for v in P if v[i]==1])==3 for i in range(4))
            assert zero or one
            stats[zero,one]+=1
    assert sum(stats.values())==65
    print('parity, (zero facet, one facet)',parity,stats)

def feasible(rows,n):
    # For an odd cycle use a distance-two chord and its explicit perfect host.
    chord=0
    if n>=5 and all(x.bit_count()==2 for x in rows):
        a,b = [x^1 for x in rows if x&1]
        chord=a|b
    pts=[]
    for core in range(1<<n):
        if chord and chord&core==chord:continue
        if any((core&r).bit_count()>1 for r in rows):continue
        pts.append(tuple(int(not (r&core)) for r in rows))
    good=set()
    for mask in range(1,1<<n):
        zeros=[i for i in range(n) if not mask>>i&1]
        S=[v for v in pts if all(v[i]==0 for i in zeros)]
        if len(S)>mask.bit_count() and aff(S)==mask.bit_count():
            good.add(mask)
    sizes={r.bit_count() for r in good}
    assert min(sizes)>=3 and min(sizes)!=4
    assert sizes==set(range(min(sizes),n+1))
    for r in good:
        if not chord: assert all((r|(1<<i)) in good for i in range(n))
        if r.bit_count()==4: assert any((r^(1<<i)) in good for i in range(n) if (r>>i)&1)
    return len(good),sum(r.bit_count()==4 for r in good),min(sizes)

totals = Counter()
for n in range(3,9):
    lines=(Path(__file__).resolve().parents[2]/'data'/f'mntu_dlex_{n}.txt').read_text().splitlines()
    out=[feasible([int(x,2) for x in line.split()[1:]],n) for line in lines]
    totals.update(dict(arrays=len(out), positive=sum(x for x,y,z in out),
                       size_four=sum(y for x,y,z in out)))
    print('order, arrays, feasible, size-four, minima',n,len(out),
          sum(x for x,y,z in out),sum(y for x,y,z in out),Counter(z for x,y,z in out))
assert totals == dict(arrays=2606, positive=42335, size_four=5323)
